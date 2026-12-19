// Console adapter for the real handler. Only persistence and scheduling are controlled.
using System.Reflection;
using System.Text.Json;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.Logging.Abstractions;
using YGZ.BuildingBlocks.Shared.Abstractions.Result;
using YGZ.BuildingBlocks.Shared.Enums;
using YGZ.Discount.Application.Coupons.Commands.UpdateCouponQuantity;
using YGZ.Discount.Domain.Core.Errors;
using YGZ.Discount.Domain.Coupons;
using YGZ.Discount.Domain.Coupons.ValueObjects;
using YGZ.Discount.Infrastructure.Persistence;
using YGZ.Discount.Infrastructure.Persistence.Repositories;
using Repo = YGZ.Discount.Domain.Abstractions.Data.IGenericRepository<
    YGZ.Discount.Domain.Coupons.Coupon, YGZ.Discount.Domain.Coupons.ValueObjects.CouponId>;

const string id = "00000000-0000-0000-0000-000000000001";
var command = new UseCouponCommand { CouponId = id };
var traces = new List<object>();
var eligibility = new List<object>();

Coupon Make(int n, int flags) => Coupon.Create(CouponId.Of(id), Code.Of("LAB"), "Lab", "",
    EProductClassification.IPHONE, EPromotionType.COUPON,
    (flags & 1) == 0 ? EDiscountState.ACTIVE : EDiscountState.INACTIVE,
    EDiscountType.PERCENTAGE, 0.10, stock: n,
    expiredDate: (flags & 2) == 0 ? null : DateTime.UnixEpoch, isDeleted: (flags & 4) != 0);

(Request, Task<Result<bool>>) Start(Coupon coupon)
{
    var proxy = DispatchProxy.Create<Repo, Request>();
    var request = (Request)(object)proxy;
    request.Snapshot = coupon;
    var handler = new UseCouponHandler(proxy, NullLogger<UseCouponHandler>.Instance);
    return (request, handler.Handle(command, CancellationToken.None));
}

foreach (var mode in new[] { "original", "snapshot", "atomic" })
foreach (var initial in Enumerable.Range(0, 4))
foreach (var order in new[] { "AaBb", "ABab", "ABba", "BbAa", "BAba", "BAab" })
{
    int balance = initial;
    var pending = new Dictionary<char, (Request, Task<Result<bool>>)>();
    var history = new List<object>();
    foreach (char action in order)
    {
        if (char.IsUpper(action))
        {
            pending[action] = Start(Make(balance, 0));
            continue;
        }
        var (request, completion) = pending[char.ToUpperInvariant(action)];
        int before = balance;
        if (request.Write is int submitted)
        {
            // Original stores exactly the handler's write. The other two are storage controls.
            var commit = mode != "atomic" || balance > 0;
            if (commit)
                balance = mode switch { "original" => submitted, "snapshot" => submitted - 1, _ => balance - 1 };
            request.Ack.SetResult(commit ? Result<bool>.Success(true) : Result<bool>.Failure(Errors.Coupon.OutOfStock));
        }
        var result = await completion;
        history.Add(new { action, read = request.Read, write = request.Write, before,
            after = balance, accepted = result.IsSuccess && result.Response, error = result.Error.Code });
    }
    traces.Add(new { mode, initial, order, history });
}
foreach (int n in new[] { 0, 1 })
foreach (int flags in Enumerable.Range(0, 8))
{
    var coupon = Make(n, flags);
    var (r, task) = Start(coupon);
    if (r.Write.HasValue) r.Ack.SetResult(Result<bool>.Success(true));
    var result = await task;
    eligibility.Add(new { n, active = (flags & 1) == 0, expired = (flags & 2) != 0,
        deleted = (flags & 4) != 0, valid = coupon.IsValid(), accepted = result.IsSuccess && result.Response });
}
var writes = new List<object>();
foreach (string outcome in new[] { "one", "zero", "exception" })
{
    // No connection string. EF tracks the real entity, but SaveChangesAsync is intercepted.
    var options = new DbContextOptionsBuilder<DiscountDbContext>().UseNpgsql().Options;
    using var context = new DiscountDbContext(options);
    var store = new CaptureRepository(context, Make(1, 0), outcome);
    var handler = new UseCouponHandler(store, NullLogger<UseCouponHandler>.Instance);
    var result = await handler.Handle(command, CancellationToken.None);
    writes.Add(new { outcome, store.SaveCalled, repoSuccess = store.Receipt.IsSuccess,
        repoValue = store.Receipt.Response, accepted = result.IsSuccess && result.Response });
}
Console.WriteLine(JsonSerializer.Serialize(new { traces, eligibility, writes }));

public class CaptureRepository(DiscountDbContext context, Coupon source, string outcome)
    : GenericRepository<Coupon, CouponId>(context, NullLogger<GenericRepository<Coupon, CouponId>>.Instance)
{
    public bool SaveCalled;
    public Result<bool> Receipt = null!;
    public override Task<Coupon> GetByIdAsync(CouponId id, CancellationToken ct) => Task.FromResult(source);
    public override async Task<Result<bool>> UpdateAsync(Coupon coupon, CancellationToken ct)
        => Receipt = await base.UpdateAsync(coupon, ct);
    public override Task<int> SaveChangesAsync()
    {
        SaveCalled = true;
        if (outcome == "exception") throw new InvalidOperationException("Synthetic write failure");
        return Task.FromResult(outcome == "one" ? 1 : 0);
    }
}

public class Request : DispatchProxy
{
    public Coupon Snapshot = null!;
    public int Read;
    public int? Write;
    public TaskCompletionSource<Result<bool>> Ack = new(TaskCreationOptions.RunContinuationsAsynchronously);
    protected override object Invoke(MethodInfo? method, object?[]? args)
    {
        switch (method!.Name)
        {
            case "GetByIdAsync":
                Read = Snapshot.AvailableQuantity;
                return Task.FromResult(Snapshot);
            case "UpdateAsync":
                Write = ((Coupon)args![0]!).AvailableQuantity;
                return Ack.Task;
            default: throw new NotSupportedException(method.Name);
        }
    }
}
