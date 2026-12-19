using System.Text.Json;
using Marten;
using MassTransit;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.Caching.Distributed;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Npgsql;
using Weasel.Core;
using YGZ.Basket.Domain.ShoppingCart;
using YGZ.Basket.Domain.ShoppingCart.Entities;
using YGZ.Basket.Domain.ShoppingCart.ValueObjects;
using YGZ.Basket.Infrastructure.Persistence;
using YGZ.BuildingBlocks.Messaging.IntegrationEvents.BasketService;
using YGZ.BuildingBlocks.Shared.Enums;
using YGZ.Discount.Application.Coupons;
using YGZ.Discount.Domain.Coupons;
using YGZ.Discount.Domain.Coupons.ValueObjects;
using YGZ.Discount.Infrastructure.Persistence;
using YGZ.Ordering.Infrastructure.Persistence;

var cs=new NpgsqlConnectionStringBuilder { Host="127.0.0.1",Port=int.Parse(args[0]), Database="coupon_lab",
    Username="postgres",Password=Console.ReadLine()!, CommandTimeout=15,Timeout=5 };
var coupons = new DbContextOptionsBuilder<DiscountDbContext>().UseNpgsql(cs.ConnectionString).Options;
await using var dc=new NpgsqlConnection(cs.ConnectionString);
await dc.OpenAsync();
await Sql(dc,"CREATE DATABASE ordering_lab");
await Sql(dc,"CREATE DATABASE basket_lab");
cs.Database="ordering_lab";
var orders=new DbContextOptionsBuilder<OrderDbContext>().UseNpgsql(cs.ConnectionString).Options;
await using var oc=new NpgsqlConnection(cs.ConnectionString);
await oc.OpenAsync();
cs.Database="basket_lab";
using var store=DocumentStore.For(o=>{
    o.Connection(cs.ConnectionString);
    o.AutoCreateSchemaObjects=AutoCreate.CreateOrUpdate;
    o.Schema.For<ShoppingCart>().Identity(x=>x.UserEmail).UseOptimisticConcurrency(true);
    o.Schema.For<PendingCheckout>().UseOptimisticConcurrency(true);
});
await using (var db=new OrderDbContext(orders)) await db.Database.EnsureCreatedAsync();
await using (var db=new DiscountDbContext(coupons))
{
    await db.Database.EnsureCreatedAsync();
    await CouponClaims.Initialize(db);
}
await Sql(oc,"""
    CREATE TABLE rejected (id uuid PRIMARY KEY);
    CREATE FUNCTION reject_trial() RETURNS trigger LANGUAGE plpgsql AS $$
    BEGIN
        IF EXISTS (SELECT 1 FROM rejected WHERE id=NEW."Id") THEN
            RAISE EXCEPTION 'synthetic order rejection' USING ERRCODE='23514';
        END IF;
        RETURN NEW;
    END $$;
    CREATE TRIGGER reject_write BEFORE INSERT ON "Orders" FOR EACH ROW EXECUTE FUNCTION reject_trial();
    """);

static async Task Sql(NpgsqlConnection conn, string sql, Guid? id=null)
{
    await using var cmd=new NpgsqlCommand(sql,conn);
    if (id!=null) cmd.Parameters.AddWithValue("id",id.Value);
    await cmd.ExecuteNonQueryAsync();
}
static async Task WaitFor(Func<Task<bool>> condition, string label, int seconds=55)
{
    var end=DateTime.UtcNow.AddSeconds(seconds);
    while (!await condition())
    {
        if(DateTime.UtcNow>=end) throw new TimeoutException(label);
        await Task.Delay(200);
    }
}
static ShoppingCartItem Item(string sku, int count, bool selected=true) =>
    ShoppingCartItem.Create(selected,"m",sku,"Sample",Model.Create("iPhone 15"),Color.Create("Blue"),
        Storage.Create("128GB"),"image",100,count,"model",sku=="a" ? 1 : 2,20);
async Task Basket(Actor actor)
{
    await using var tx=store.LightweightSession();
    tx.Insert(ShoppingCart.Create(actor.Email,new(){Item("a",2),Item("b",1,false)}));
    await tx.SaveChangesAsync();
}
async Task<string> Cart(Actor actor)
{
    await using var read=store.QuerySession();
    var cart=(await read.LoadAsync<ShoppingCart>(actor.Email))!;
    return string.Join(",",cart.CartItems.OrderBy(x=>x.SkuId).Select(x=>$"{x.SkuId}:{x.Quantity}:{(x.IsSelected ? 1:0)}"));
}
async Task<PendingCheckout?> Job(Actor actor)
{
    await using var read=store.QuerySession();
    return await read.LoadAsync<PendingCheckout>(actor.Key);
}
async Task<Guid> SeedCoupon(string code)
{
    var id=Guid.NewGuid();
    await using var db=new DiscountDbContext(coupons);
    db.Coupons.Add(Coupon.Create(CouponId.Of(id), Code.Of(code), "Lab", "", EProductClassification.IPHONE,
        EPromotionType.COUPON, EDiscountState.ACTIVE, EDiscountType.FIXED_AMOUNT, 1,stock:1));
    await db.SaveChangesAsync();
    return id;
}
async Task<int> Left(Guid id)
{
    await using var cmd=new NpgsqlCommand("""SELECT "AvailableQuantity" FROM "Coupons" WHERE "Id"=@id""",dc);
    cmd.Parameters.AddWithValue("id",id);
    return (int)(await cmd.ExecuteScalarAsync())!;
}
async Task<string> Receipt(Actor actor)
{
    await using var cmd=new NpgsqlCommand("SELECT state FROM coupon_claims WHERE order_id=@id",dc);
    cmd.Parameters.AddWithValue("id",actor.Key);
    return (string?)await cmd.ExecuteScalarAsync() ?? "none";
}
async Task<decimal?> ReadTotal(Actor actor)
{
    await using var cmd=new NpgsqlCommand("""SELECT "TotalAmount" FROM "Orders" WHERE "Id"=@id""",oc);
    cmd.Parameters.AddWithValue("id",actor.Key);
    return (decimal?)await cmd.ExecuteScalarAsync();
}

var host=new LocalHost(store,coupons,orders);
await using var root=host.Build();
var bus=root.GetRequiredService<IBusControl>();
await bus.StartAsync();
var cases=new List<object>();
var recovery=new Dictionary<string,object>();
var inputs=new List<(string label, Actor actor, Guid coupon, HttpReply pending,string parked)>();
try
{
    foreach(var label in new[]{"confirmed","blockchain","redirect","rejected","merge","raceA","raceB",
        "lost-before","lost-after","lost-rejected","expired","provider-failed","unknown","no-coupon","empty-after"})
    {
        var method=label switch { "blockchain"=>"SOLANA", "provider-failed" or "redirect"=>"VNPAY", _=>"COD" };
        var code=label=="raceB" ? inputs.Single(x=>x.label=="raceA").actor.Code : $"Y{inputs.Count:D7}";
        var actor=Actor.New(label=="no-coupon" ? "" : code,method);
        var id=label=="raceB" ? inputs.Single(x=>x.label=="raceA").coupon : await SeedCoupon(code);
        await Basket(actor);
        if(label is "rejected" or "merge" or "lost-rejected" or "empty-after")
            await Sql(oc,"INSERT INTO rejected VALUES (@id)",actor.Key);
        host.ProviderFails=label=="provider-failed";
        var pending=await host.Request(root,actor);
        var parked=await Cart(actor);
        inputs.Add((label,actor,id,pending,parked));
        if(label=="provider-failed") continue;
        if(pending.Http!=202 || pending.HasDetails || pending.HasPayment || !pending.HasLocation ||
            pending.State!="Pending" || parked!="b:1:0") throw new InvalidDataException($"pending {label} {pending} {parked}");
        var poll=await host.Request(root,actor,true);
        var replay=await host.Request(root,actor);
        var foreign=await host.Request(root,actor with { Customer=Guid.NewGuid() },true);
        if(poll!=pending || replay!=pending || foreign.Http!=404) throw new InvalidDataException($"lookup {label}");
        // Populate a stale view. Compensation must invalidate it after restoring the source cart.
        if (label=="rejected" || label=="merge")
        {
            await using var snap=store.QuerySession();
            var item=await snap.LoadAsync<ShoppingCart>(actor.Email);
            await root.GetRequiredService<IDistributedCache>().SetStringAsync(actor.Email,JsonSerializer.Serialize(item));
        }
        if(label=="empty-after")
        {
            await using var edit=store.LightweightSession();
            edit.Delete<ShoppingCart>(actor.Email);
            await edit.SaveChangesAsync();
        }
        if(label=="merge")
        {
            await using var edit=store.LightweightSession();
            var cart=(await edit.LoadAsync<ShoppingCart>(actor.Email))!;
            cart.CartItems.Add(Item("a",3));
            cart.CartItems.Add(Item("c",4));
            edit.Update(cart);
            await edit.SaveChangesAsync();
        }
        if(label=="expired")
            await Sql(dc,"""UPDATE "Coupons" SET "ExpiredDate"=now()-interval '1 day' WHERE "Id"=@id""",id);
    }
    // Interrupt the caller immediately after a durable hold or after an order commit.
    // Do not start Basket dispatch until the independent Discount scanner has settled these.
    foreach (var x in inputs.Where(x=>x.label.StartsWith("lost-") || x.label=="unknown"))
    {
        var message=(await Job(x.actor))!.Message;
        await using var db = new DiscountDbContext(coupons);
        async Task<bool> Interrupted()
        {
            if(x.label=="lost-after")
            {
                await using var unit=root.CreateAsyncScope();
                var client=unit.ServiceProvider.GetRequiredService<IRequestClient<OrderWork>>();
                var reply=await client.GetResponse<CheckoutOutcome>(
                    new OrderWork(x.actor.Key,x.coupon.ToString(),message,false));
                if(reply.Message.Status!="Confirmed") throw new InvalidOperationException("order fixture");
            }
            throw new IOException("synthetic client interruption");
        }
        try
        {
            await CouponClaims.Deliver(db,message,()=>DiscountClient.Use(db,x.coupon.ToString()),
                async ()=>await ReadTotal(x.actor)!=null,Interrupted);
            throw new InvalidOperationException("expected interruption");
        }
        catch(IOException) { }
        if(await Receipt(x.actor)!="held" || await Left(x.coupon)!=0)
            throw new InvalidOperationException("hold not committed");
        if(x.label=="lost-after")
            await Sql(dc,"UPDATE coupon_claims SET payload=NULL WHERE order_id=@id",x.actor.Key);
    }
    var unknown=inputs.Single(x=>x.label=="unknown");
    host.BlockOrder=unknown.actor.Key;
    var scanner=ActivatorUtilities.CreateInstance<HeldCouponReconciler>(root);
    await scanner.StartAsync(default);
    try
    {
        await WaitFor(async ()=>{
            foreach(var x in inputs.Where(x=>x.label.StartsWith("lost-")))
                if(await Receipt(x.actor)=="held") return false;
            return host.Interrupted>0;
        },"autonomous Held scan");
        foreach (var x in inputs.Where(x=>x.label.StartsWith("lost-") || x.label=="unknown"))
        {
            var status=await Receipt(x.actor);
            recovery[x.label]=new { status, remaining=await Left(x.coupon), due=await ReadTotal(x.actor),
                basket=(await Job(x.actor))!.Status, parked=await Cart(x.actor) };
        }
        if (await Receipt(unknown.actor)!="held" || await Left(unknown.coupon)!=0 ||
            (await Job(unknown.actor))!.Status!="Pending")
            throw new InvalidOperationException("ambiguous write was compensated");
        host.BlockOrder=null;
        await WaitFor(async ()=>await Receipt(unknown.actor)=="confirmed","automatic retry after outage");
    }
    finally { await scanner.StopAsync(default); }
    var dispatcher=ActivatorUtilities.CreateInstance<CheckoutDispatcher>(root);
    await dispatcher.StartAsync(default);
    try {
        await WaitFor(async ()=>{
            foreach(var input in inputs.Where(x=>x.label!="provider-failed"))
                if ((await Job(input.actor))?.Status=="Pending") return false;
            return true;
        },"dispatch");
    } finally { await dispatcher.StopAsync(default); }
    foreach(var x in inputs)
    {
        var actor=x.actor;
        var poll=await host.Request(root,actor,true);
        if(x.label!="provider-failed")
        {
            var repeat=await host.Request(root,actor);
            if (repeat!=poll) throw new InvalidDataException("terminal replay changed");
            var foreign=await host.Request(root,actor with { Customer=Guid.NewGuid() },true);
            if (foreign.Http!=404) throw new InvalidDataException("foreign status");
            // Terminal decisions must be idempotent, including a late contradictory response.
            await using var unit=root.CreateAsyncScope();
            var queue=unit.ServiceProvider.GetRequiredService<CheckoutStore>();
            foreach(var state in new[] {"Pending","Failed","Confirmed"})
                await queue.CompleteAsync(new CheckoutOutcome(actor.Key,state),default);
            if (await host.Request(root,actor,true)!=poll) throw new InvalidDataException("late response");
        }
        await using var check=store.LightweightSession();
        var repository=new YGZ.Basket.Infrastructure.Persistence.Repositories.CachedBasketRepository(
            Microsoft.Extensions.Logging.Abstractions.NullLogger<YGZ.Basket.Infrastructure.Persistence.Repositories.CachedBasketRepository>.Instance,
            new YGZ.Basket.Infrastructure.Persistence.Repositories.BasketRepository(check),
            root.GetRequiredService<IDistributedCache>());
        var cached=(await repository.GetBasketAsync(actor.Email,default)).Response!;
        var cachedState=string.Join(",",cached.CartItems.OrderBy(item=>item.SkuId)
            .Select(item=>$"{item.SkuId}:{item.Quantity}:{(item.IsSelected ? 1:0)}"));
        cases.Add(new { x.label, x.pending, x.parked, poll, cart=await Cart(actor), cachedState,
            remaining=await Left(x.coupon), receipt=await Receipt(actor), due=await ReadTotal(actor) });
    }
}
finally { await bus.StopAsync(); }
Console.WriteLine(JsonSerializer.Serialize(new {postgres=dc.PostgreSqlVersion.ToString(),cases,recovery,host.ProviderCalls,host.Schedules}));
