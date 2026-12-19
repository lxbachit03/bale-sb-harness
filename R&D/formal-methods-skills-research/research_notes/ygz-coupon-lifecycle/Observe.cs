using System.Text.Json;
using Microsoft.EntityFrameworkCore;
using Npgsql;
using YGZ.BuildingBlocks.Shared.Enums;
using YGZ.Discount.Domain.Coupons;
using YGZ.Discount.Domain.Coupons.ValueObjects;
using YGZ.Discount.Infrastructure.Persistence;
using YGZ.Ordering.Infrastructure.Persistence;
using Event = YGZ.BuildingBlocks.Messaging.IntegrationEvents.BasketService.BasketCheckoutIntegrationEvent;

var cs = new NpgsqlConnectionStringBuilder {
    Host = "127.0.0.1", Port = int.Parse(args[0]), Database = "coupon_lab", Username = "postgres",
    Password = Console.ReadLine()!, ApplicationName="lifecycle-observer", Timeout=5, CommandTimeout=20
};
await using var dc = new NpgsqlConnection(cs.ConnectionString);
await dc.OpenAsync();
await Sql(dc,"CREATE DATABASE ordering_lab");
cs.Database = "ordering_lab";
await using var oc = new NpgsqlConnection(cs.ConnectionString);
await oc.OpenAsync();
cs.ApplicationName = "lifecycle-action";
var orders = new DbContextOptionsBuilder<OrderDbContext>().UseNpgsql(cs.ConnectionString).Options;
cs.Database = "coupon_lab";
var coupons = new DbContextOptionsBuilder<DiscountDbContext>().UseNpgsql(cs.ConnectionString).Options;
await using (var db = new OrderDbContext(orders)) await db.Database.EnsureCreatedAsync();
await using (var db = new DiscountDbContext(coupons)) await db.Database.EnsureCreatedAsync();
#if COORDINATED
await using (var db = new DiscountDbContext(coupons)) await CouponClaims.Initialize(db);
#endif
await Sql(oc,"""
    CREATE FUNCTION fail_trial() RETURNS trigger LANGUAGE plpgsql AS $$
    BEGIN RAISE EXCEPTION 'rejected fixture'; END $$;
    """);
var rows = new List<object>();
var naive = Environment.GetEnvironmentVariable("YGZ_TRIAL_CONTROL") == "direct";
foreach (var name in new[] {
    "fixed", "percentage", "fraction", "capped", "blockchain", "redirect",
    "race1", "race2", "race3", "payment-failed", "order-failed", "retry", "retry-after", "conflict",
    "duplicate", "concurrent-duplicate", "lost-ack", "lost-reservation",
    "expired-preview", "expired-event", "lookup-down", "claim-down"
}) await Observe(name);
Console.WriteLine(JsonSerializer.Serialize(new { postgres=dc.PostgreSqlVersion.ToString(), rows }));

static async Task Sql(NpgsqlConnection connection, string command)
{
    await using var cmd = new NpgsqlCommand(command, connection);
    await cmd.ExecuteNonQueryAsync();
}

async Task Observe(string name)
{
    var race = name.StartsWith("race");
    var pct = name is "percentage" or "fraction" or "capped";
    var units = name switch { "fraction" => 10, "capped" => 5000, _ => 100 };
    int? cap = name=="capped" ? 20 : null;
    var split = name != "percentage";
    var initial = name is "retry" or "retry-after" or "conflict" or "duplicate" or "concurrent-duplicate" or "lost-ack" or "lost-reservation" ? 2 : 1;
    var method = name switch { "blockchain" => "SOLANA", "payment-failed" or "redirect" => "VNPAY", _ => "COD" };
    var kind = pct ? EDiscountType.PERCENTAGE : EDiscountType.FIXED_AMOUNT;
    var code = $"L{rows.Count:D7}";
    var id = Guid.NewGuid();
    await using (var seed = new DiscountDbContext(coupons))
    {
        seed.Coupons.Add(Coupon.Create(CouponId.Of(id), Code.Of(code), "Lab", "", EProductClassification.IPHONE,
            EPromotionType.COUPON, EDiscountState.ACTIVE, kind, units/100.0, stock:initial, maxDiscountAmount:cap));
        await seed.SaveChangesAsync();
    }
    async Task<int> Available()
    {
        await using var cmd = new NpgsqlCommand("""SELECT "AvailableQuantity" FROM "Coupons" WHERE "Id"=@id""", dc);
        cmd.Parameters.AddWithValue("id",id);
        return (int)(await cmd.ExecuteScalarAsync())!;
    }
    async Task Expire()
    {
        await using var cmd = new NpgsqlCommand("""UPDATE "Coupons" SET "ExpiredDate"=now()-interval '1 day' WHERE "Id"=@id""",dc);
        cmd.Parameters.AddWithValue("id",id);
        await cmd.ExecuteNonQueryAsync();
    }
    var first = new CartSession(coupons,code,split);
    var preview = await first.Preview();
    var afterPreview = await Available();
    if (name=="expired-preview") await Expire();
    first.Discount.Timeout = name=="lookup-down";
    var key = Guid.NewGuid();
    var requests = new List<string> { await first.Checkout(key,method,name=="payment-failed") };
    var messages = first.Outbox.ToList();
    if (race || name=="retry")
    {
        var second = new CartSession(coupons,code,split,race);
        requests.Add(await second.Checkout(race ? Guid.NewGuid() : key,method,false));
        messages.AddRange(second.Outbox);
    }
    if (name=="expired-event") await Expire();
    if (name=="order-failed")
        await Sql(oc,"""CREATE TRIGGER reject_write BEFORE INSERT ON "Orders" FOR EACH ROW EXECUTE FUNCTION fail_trial()""");
    var host = new OrderHost(orders);
    var useCalls = 0;

    async Task<string> Deliver(byte[] payload, bool inject)
    {
        var e = JsonSerializer.Deserialize<Event>(payload)!;
        await using var db = new DiscountDbContext(coupons);
        async Task<bool> Use()
        {
            Interlocked.Increment(ref useCalls);
            if (name=="claim-down") throw new TimeoutException("claim unavailable");
            return await DiscountClient.Use(db,e.Cart.PromotionId!);
        }
        async Task<bool> Persist()
        {
            if (inject && name=="lost-reservation") throw new IOException("interrupted before order write");
            bool ok;
            try { ok = await host.Deliver(e); }
            catch (DbUpdateException ex) when (ex.InnerException is PostgresException { SqlState: "P0001" })
            { return false; } // deterministic trigger rejection, transaction rolled back
            if (inject && name=="lost-ack") throw new IOException("interrupted after commit");
            return ok;
        }
        try
        {
#if COORDINATED
            return await CouponClaims.Deliver(db,e,Use,()=>host.Exists(e.OrderId),Persist);
#else
            if (naive && !await Use()) return "unavailable";
            return await Persist() ? "committed" : "rejected";
#endif
        }
        catch (IOException) { return "unknown"; }
        catch (TimeoutException) { return "timeout"; }
        catch (DbUpdateException ex) when (ex.InnerException is PostgresException { SqlState: "23505" })
        { return "unique-conflict"; }
    }

    var replies = new List<string>();
    var waiting = 0;
    int? middle = null;
    if (race || name=="concurrent-duplicate")
    {
        // Observe both consumers blocked on database locks before allowing either write.
        if (name=="concurrent-duplicate" && messages.Count==1) messages.Add(messages[0]);
        await using var a = await dc.BeginTransactionAsync();
        await using var b = await oc.BeginTransactionAsync();
        await Sql(dc,"""LOCK TABLE "Coupons" IN SHARE MODE""");
        await Sql(oc,"""LOCK TABLE "Orders" IN SHARE MODE""");
        var active = messages.Select(m=>Deliver(m,false)).ToArray();
        await using var monitor = new NpgsqlConnection(cs.ConnectionString);
        await monitor.OpenAsync();
        for (var step=0;step<300;step++)
        {
            await using var q = new NpgsqlCommand("""
              SELECT count(*) FROM pg_stat_activity WHERE application_name='lifecycle-action'
                AND wait_event_type='Lock'
              """,monitor);
            waiting = Convert.ToInt32(await q.ExecuteScalarAsync());
            if (waiting>=2 || active.Any(t=>t.IsCompleted)) break;
            await Task.Delay(15);
        }
        await a.CommitAsync();
        await b.CommitAsync();
        replies.AddRange(await Task.WhenAll(active));
    }
    else
    {
        foreach (var m in messages) replies.Add(await Deliver(m,true));
        if (name=="retry-after")
        {
            middle = await Available();
            var again = new CartSession(coupons,code,split);
            requests.Add(await again.Checkout(key,method,false));
            messages.AddRange(again.Outbox);
            foreach (var m in again.Outbox) replies.Add(await Deliver(m,false));
        }
        if (name=="conflict" && messages.Count==1)
        {
            var altered = JsonSerializer.Deserialize<Event>(messages[0])! with {
                CustomerId="00000000-0000-0000-0000-000000000002", CustomerEmail="other@example.invalid"
            };
            replies.Add(await Deliver(JsonSerializer.SerializeToUtf8Bytes(altered),false));
        }
        if ((name is "duplicate" or "lost-ack" or "lost-reservation") && messages.Count==1)
        {
            middle = await Available();
            replies.Add(await Deliver(messages[0],false));
        }
    }
    if (name=="order-failed") await Sql(oc,"""DROP TRIGGER reject_write ON "Orders" """);
    var published = messages.Take(name=="concurrent-duplicate" ? 1 : messages.Count)
        .Select(m=>JsonSerializer.Deserialize<Event>(m)!).ToArray();
    var ids = published.Select(m=>m.OrderId).Distinct().ToArray();
    var sent = published.Select(m=>new { amount=m.Cart.DiscountAmount, due=m.Cart.TotalAmount,
        kind=m.Cart.DiscountType, coupon=m.Cart.PromotionId==id.ToString() }).ToArray();
    // Query both stores on independent connections after delivery has settled.
    var stored = new List<object>();
    await using (var q = new NpgsqlCommand("""
        SELECT o."DiscountAmount",o."TotalAmount",sum(i."DiscountAmount"),sum(i."TotalAmount"),
               count(*),o."DiscountType",o."PromotionId"
        FROM "Orders" o LEFT JOIN "OrderItems" i ON i."OrderId"=o."Id"
        WHERE o."Id"=ANY(@ids) GROUP BY o."Id" ORDER BY o."Id"
        """,oc))
    {
        q.Parameters.AddWithValue("ids",ids);
        await using var r = await q.ExecuteReaderAsync();
        while (await r.ReadAsync()) stored.Add(new { amount=r.GetDecimal(0), due=r.GetDecimal(1),
            lineAmount=r.GetDecimal(2), lineDue=r.GetDecimal(3), lines=r.GetInt64(4), kind=r.GetString(5),
            coupon=r.GetString(6)==id.ToString() });
    }
    var remaining = await Available();
    var receipts = new List<string>();
#if COORDINATED
    await using (var q = new NpgsqlCommand("SELECT state FROM coupon_claims WHERE coupon_id=@id ORDER BY state",dc))
    {
        q.Parameters.AddWithValue("id",id);
        await using var r = await q.ExecuteReaderAsync();
        while (await r.ReadAsync()) receipts.Add(r.GetString(0));
    }
#endif
    rows.Add(new { name, kind=kind.Name, units, total=200, cap, split, method, initial, preview, customers=published.Select(m=>m.CustomerId).Distinct().Count(),
        afterPreview, requests, sent, distinctIds=ids.Length, deletes=first.Deletes,
        providerAmount=first.ProviderAmount, waiting, replies, useCalls, middle, remaining, receipts,
        attempts=host.Attempts, scheduled=host.Scheduled, stored });
}
