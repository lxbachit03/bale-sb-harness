// In-process use-by-ID service with real EF/Npgsql storage in a disposable database.
using System.Reflection;
using System.Text.Json;
using Mapster;
using MediatR;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Logging.Abstractions;
using Npgsql;
using YGZ.BuildingBlocks.Shared.Abstractions.Result;
using YGZ.BuildingBlocks.Shared.Enums;
using YGZ.Discount.Application.Coupons.Commands.UpdateCouponQuantity;
using YGZ.Discount.Domain.Abstractions.Data;
using YGZ.Discount.Domain.Coupons;
using YGZ.Discount.Domain.Coupons.ValueObjects;
using YGZ.Discount.Grpc.GrpcServices;
using YGZ.Discount.Grpc.Mappings;
using YGZ.Discount.Grpc.Protos;
using YGZ.Discount.Infrastructure.Persistence;
using YGZ.Discount.Infrastructure.Persistence.Repositories;
using Coupon = YGZ.Discount.Domain.Coupons.Coupon;
using Code = YGZ.Discount.Domain.Coupons.ValueObjects.Code;

var settings = new NpgsqlConnectionStringBuilder {
    Host = "127.0.0.1", Port = int.Parse(args[0]), Database = "coupon_lab", Username = "postgres",
    Password = Console.ReadLine()!, ApplicationName = "coupon-actor", CommandTimeout = 15,
    Timeout = 5, Pooling = true
};
var conn = settings.ConnectionString;
settings.ApplicationName = "coupon-observer";
await using var monitor = new NpgsqlConnection(settings.ConnectionString);
await monitor.OpenAsync();
var services = new ServiceCollection();
services.AddLogging();
services.AddDbContext<DiscountDbContext>(options => options.UseNpgsql(conn));
services.AddScoped(typeof(IGenericRepository<,>), typeof(GenericRepository<,>));
services.AddScoped<IPromotionCouponRepository, PromotionCouponRepository>();
services.AddScoped<UseCouponHandler>();
await using var provider = services.BuildServiceProvider();
var maps = new TypeAdapterConfig();
new BooleanMapping().Register(maps);
new CouponMapping().Register(maps);
var mapper = new MapsterMapper.Mapper(maps);
var observations = new List<object>();

await using (var scope = provider.CreateAsyncScope())
{
    var db = scope.ServiceProvider.GetRequiredService<DiscountDbContext>();
    await db.Database.EnsureCreatedAsync();
}
await using (var faults = new NpgsqlCommand("""
    CREATE FUNCTION inject_write_outcome() RETURNS trigger LANGUAGE plpgsql AS $$
    BEGIN
        IF OLD."Code" = 'ZERO' THEN RETURN NULL; END IF;
        IF OLD."Code" = 'FAULT' THEN RAISE EXCEPTION 'synthetic write failure'; END IF;
        RETURN NEW;
    END $$;
    CREATE TRIGGER observe_write BEFORE UPDATE ON "Coupons"
        FOR EACH ROW EXECUTE FUNCTION inject_write_outcome();
    """, monitor))
    await faults.ExecuteNonQueryAsync();

async Task<Observation> Call(Guid key)
{
    await using var scope = provider.CreateAsyncScope();
    var dispatcher = DispatchProxy.Create<ISender, DirectSender>();
    var adapter = (DirectSender)(object)dispatcher;
    adapter.Handler = scope.ServiceProvider.GetRequiredService<UseCouponHandler>();
    var endpoint = new DiscountService(mapper, dispatcher, NullLogger<DiscountService>.Instance);
    try
    {
        var reply = await endpoint.UseCouponGrpc(new UseCouponRequest { CouponId = key.ToString() }, null!);
        return new Observation(reply.IsSuccess, adapter.Result?.IsSuccess == true && adapter.Result.Response,
                               adapter.Result?.IsFailure == true ? adapter.Result.Error.Code : null);
    }
    catch (Exception e)
    {
        return new Observation(false, adapter.Result?.Response == true, e.GetType().Name);
    }
}

async Task<Balance> Read(Guid key)
{
    await using var sql = new NpgsqlCommand(
        """SELECT "AvailableQuantity", "Stock" FROM "Coupons" WHERE "Id" = @id""", monitor);
    sql.Parameters.AddWithValue("id", key);
    await using var row = await sql.ExecuteReaderAsync();
    return await row.ReadAsync() ? new Balance(row.GetInt32(0), row.GetInt32(1)) : new Balance(null, null);
}

async Task Observe(string label, int initial, int calls = 1, bool overlap = false, int flags = 0)
{
    var key = Guid.NewGuid();
    if (label != "missing")
    {
        await using var scope = provider.CreateAsyncScope();
        var db = scope.ServiceProvider.GetRequiredService<DiscountDbContext>();
        var coupon = Coupon.Create(CouponId.Of(key), Code.Of(label), "Pilot", "",
            EProductClassification.IPHONE, EPromotionType.COUPON,
            (flags & 1) == 0 ? EDiscountState.ACTIVE : EDiscountState.INACTIVE,
            EDiscountType.PERCENTAGE, 0.10, stock: initial, isDeleted: (flags & 4) != 0,
            expiredDate: (flags & 2) == 0 ? null : DateTime.UnixEpoch);
        db.Coupons.Add(coupon);
        await db.SaveChangesAsync();
    }
    var before = await Read(key);
    var results = new List<Observation>();
    var states = new List<Balance>();
    int waiting = 0;
    if (overlap)
    {
        // Readers proceed, but any UPDATE has to wait until the observer releases its lock.
        await using var gate = new NpgsqlConnection(settings.ConnectionString);
        await gate.OpenAsync();
        await using var tx = await gate.BeginTransactionAsync();
        await using (var cmd = new NpgsqlCommand("""LOCK TABLE "Coupons" IN SHARE MODE""", gate, tx))
            await cmd.ExecuteNonQueryAsync();
        var work = Enumerable.Range(0, calls).Select(_ => Call(key)).ToArray();
        var clock = System.Diagnostics.Stopwatch.StartNew();
        while (clock.Elapsed < TimeSpan.FromSeconds(4))
        {
            await using var sql = new NpgsqlCommand("""
                SELECT count(*) FROM pg_stat_activity WHERE datname = current_database()
                AND application_name = 'coupon-actor' AND wait_event_type = 'Lock'
                """, monitor);
            waiting = Convert.ToInt32(await sql.ExecuteScalarAsync());
            if (waiting + work.Count(t => t.IsCompleted) >= calls) break;
            await Task.Delay(15);
        }
        await tx.CommitAsync();
        results.AddRange(await Task.WhenAll(work));
        states.Add(await Read(key));
    }
    else
        for (int k = 0; k < calls; ++k) {
            results.Add(await Call(key));
            states.Add(await Read(key));
        }
    observations.Add(new { label, initial, calls, flags, overlap, waiting, before, results, states });
}

foreach (var n in new[] { 0, 1, 2, 3 }) await Observe($"serial-{n}", n, 4);
for (int flags = 1; flags < 8; flags++) await Observe($"eligibility-{flags}", 1, flags: flags);
await Observe("missing", 0);
await Observe("ZERO", 1);
await Observe("FAULT", 1);
foreach (int trial in Enumerable.Range(1, 3))
    foreach (var (n, k) in new[] { (1, 2), (1, 8), (3, 8), (8, 8) })
        await Observe($"race-{n}-{k}-{trial}", n, k, overlap: true);
Console.WriteLine(JsonSerializer.Serialize(new { postgres = monitor.PostgreSqlVersion.ToString(), observations }));

public record Observation(bool Reply, bool Accepted, string? Diagnostic);
public record Balance(int? Available, int? Stock);

public class DirectSender : DispatchProxy
{
    public UseCouponHandler Handler = null!;
    public Result<bool>? Result;
    private async Task<Result<bool>> Send(UseCouponCommand request)
        => Result = await Handler.Handle(request, CancellationToken.None);
    protected override object Invoke(MethodInfo? method, object?[]? args)
        => method!.Name == "Send" ? Send((UseCouponCommand)args![0]!) : throw new NotSupportedException();
}
