// In-process service calls and real separate EF contexts against disposable PostgreSQL.
extern alias server;
extern alias basket;
using System.Reflection;
using System.Runtime.CompilerServices;
using System.Text.Json;
using Google.Protobuf;
using Grpc.Core;
using MediatR;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.Logging.Abstractions;
using Npgsql;
using YGZ.Basket.Application.Abstractions.Data;
using YGZ.Basket.Application.ShoppingCarts.Queries.GetBasket;
using YGZ.Basket.Application.ShoppingCarts.Queries.GetCheckoutBasket;
using YGZ.Basket.Application.ShoppingCarts.Commands.CheckoutBasket;
using YGZ.Basket.Application.ShoppingCarts.Commands.CheckoutBasketWithBlockchain;
using YGZ.Basket.Domain.ShoppingCart;
using YGZ.Basket.Domain.ShoppingCart.Entities;
using YGZ.Basket.Domain.ShoppingCart.ValueObjects;
using YGZ.BuildingBlocks.Shared.Abstractions.HttpContext;
using YGZ.BuildingBlocks.Shared.Abstractions.Result;
using YGZ.BuildingBlocks.Shared.Contracts.Baskets;
using YGZ.BuildingBlocks.Shared.Contracts.Discounts;
using YGZ.BuildingBlocks.Shared.Enums;
using YGZ.BuildingBlocks.Shared.Utils;
using YGZ.Discount.Application.Coupons.Queries.GetByCouponCode;
using YGZ.Discount.Domain.Coupons;
using YGZ.Discount.Domain.Coupons.ValueObjects;
using YGZ.Discount.Infrastructure.Persistence;
using YGZ.Discount.Infrastructure.Persistence.Repositories;
using Service = server::YGZ.Discount.Grpc.GrpcServices.DiscountService;
using Server = server::YGZ.Discount.Grpc.Protos;
using Client = basket::YGZ.Discount.Grpc.Protos;
using Catalog = basket::YGZ.Catalog.Api.Protos;

var cs = new NpgsqlConnectionStringBuilder {
    Host = "127.0.0.1", Port = int.Parse(args[0]), Database = "coupon_lab",
    Username = "postgres", Password = Console.ReadLine()!, Timeout = 5, CommandTimeout = 15
}.ConnectionString;
var options = new DbContextOptionsBuilder<DiscountDbContext>().UseNpgsql(cs).Options;
await using var monitor = new NpgsqlConnection(cs);
await monitor.OpenAsync();
var sender = DispatchProxy.Create<ISender, Source>();
var dispatch = (Source)(object)sender;
var service = new Service(null!, sender, NullLogger<Service>.Instance);
var repo = DispatchProxy.Create<IBasketRepository, Source>();
var fixture = (Source)(object)repo;
var user = DispatchProxy.Create<IUserHttpContext, Source>();
var catalog = new CatalogClient();
var client = new CouponClient();
var get = new GetBasketHandler(repo, user, client, catalog, NullLogger<GetBasketHandler>.Instance);
var preview = new GetCheckoutBasketHandler(repo, user, client, NullLogger<GetCheckoutBasketHandler>.Instance, catalog);
var observations = new List<object>();

await using (var seed = new DiscountDbContext(options))
    await seed.Database.EnsureCreatedAsync();

foreach (var kind in new[] { EDiscountType.PERCENTAGE, EDiscountType.FIXED_AMOUNT })
foreach (int units in new[] { 0, 1, 10, 99, 100, 101, 1000, 10000 })
foreach (int? cap in new int?[] { null, 20 })
{
    var code = $"C{observations.Count:D7}";
    await using (var seed = new DiscountDbContext(options))
    {
        seed.Coupons.Add(Coupon.Create(CouponId.Of(Guid.NewGuid()), Code.Of(code), "Lab", "",
            EProductClassification.IPHONE, EPromotionType.COUPON, EDiscountState.ACTIVE,
            kind, units / 100.0, stock: 3, maxDiscountAmount: cap));
        await seed.SaveChangesAsync();
    }
    await using var db = new DiscountDbContext(options);
    var repository = new GenericRepository<Coupon, CouponId>(db, NullLogger<GenericRepository<Coupon, CouponId>>.Instance);
    dispatch.Lookup = new GetCouponByCodeHandler(repository, NullLogger<GetCouponByCodeHandler>.Instance);
    var response = await service.GetCouponByCodeGrpc(new Server.GetCouponByCodeRequest { CouponCode = code }, null!);
    var read = dispatch.Response;
    var message = Client.CouponModel.Parser.ParseFrom(response.ToByteArray());
    client.Coupon = message;
    var decoded = ConvertGrpcEnumToNormalEnum.ConvertToEDiscountType(message.DiscountType.ToString()).Name;

    foreach (int total in new[] { 200, 300 })
    foreach (bool split in new[] { false, true })
    {
        fixture.Total = total;
        fixture.Split = split;
        var view = (await get.Handle(new GetBasketQuery(code), default)).Response!;
        var checkout = (await preview.Handle(new GetCheckoutBasketQuery(code), default)).Response!;
        var pay = Calculate(typeof(CheckoutBasketHandler), fixture.Cart(), message);
        var other = Calculate(typeof(CheckoutBasketWithBlockchainHandler), fixture.Cart(), message);
        var paths = new[] { view, checkout, pay, other };
        observations.Add(new {
            kind = kind.Name, units, cap, total, split,
            lookup = new { type = read.DiscountType, value = read.DiscountValue, cap = read.MaxDiscountAmount },
            wire = new { type = message.DiscountType.ToString(), value = message.DiscountValue, cap = message.MaxDiscountAmount },
            decoded,
            displayed = new[] { view.CouponApplied!, checkout.CouponApplied! }.Select(c =>
                new { type = c.DiscountType, value = c.DiscountValue, cap = c.MaxDiscountAmount }).ToArray(),
            paths = paths.Select(c => new {
                type = c.DiscountType, value = c.DiscountValue, subtotal = c.SubTotalAmount,
                off = c.DiscountAmount, due = c.TotalAmount,
                lines = c.CartItems.OrderBy(x => x.SkuId).Select(x => new decimal?[] {
                    x.UnitPrice, x.Quantity, x.DiscountAmount, x.TotalAmount
                }).ToArray()
            }).ToArray()
        });
    }
}
var convert = typeof(Service).GetMethod("ConvertToEDiscountTypeGrpc", BindingFlags.NonPublic | BindingFlags.Static)!;
Console.WriteLine(JsonSerializer.Serialize(new {
    postgres = monitor.PostgreSqlVersion.ToString(),
    legacyServer = convert.Invoke(null, new object[] { "FIXED" })!.ToString(),
    legacyClient = ConvertGrpcEnumToNormalEnum.ConvertToEDiscountType("DiscountTypeFixedAmount").Name,
    observations
}));

static GetBasketResponse Calculate(Type handler, ShoppingCart cart, Client.CouponModel coupon)
{
    // Only the calculation helper, never the side-effecting checkout command.
    var method = handler.GetMethod("HandleFinalCart", BindingFlags.Instance | BindingFlags.NonPublic)!;
    var result = (ShoppingCart)method.Invoke(RuntimeHelpers.GetUninitializedObject(handler), new object[] { cart, coupon })!;
    return result.ToResponse();
}

public class Source : DispatchProxy
{
    public GetCouponByCodeHandler Lookup = null!;
    public CouponResponse Response = null!;
    public int Total;
    public bool Split;
    static ShoppingCartItem Item(int number, int price, int count) =>
        ShoppingCartItem.Create(true, "m", "s"+number, "Item", Model.Create("iPhone 15"), Color.Create("Blue"),
            Storage.Create("128GB"), "image", price, count, "model", number, 5);

    public ShoppingCart Cart() => ShoppingCart.Create("demo@example.invalid", Split
        ? new() { Item(1, (Total - 150) / 2, 2), Item(2, 150, 1) }
        : new() { Item(1, Total, 1) });

    async Task<Result<CouponResponse>> Send(GetCouponByCodeQuery query)
    {
        var result = await Lookup.Handle(query, default);
        Response = result.Response!;
        return result;
    }
    protected override object Invoke(MethodInfo? method, object?[]? args) => method!.Name switch
    {
        "Send" => Send((GetCouponByCodeQuery)args![0]!),
        "GetBasketAsync" => Task.FromResult(Result<ShoppingCart>.Success(Cart())),
        "GetUserEmail" => "demo@example.invalid",
        _ => throw new NotSupportedException(method.Name)
    };
    public static AsyncUnaryCall<T> Call<T>(T data) => new(Task.FromResult(data),
        Task.FromResult(new Metadata()), () => Status.DefaultSuccess, () => new Metadata(), () => { });
}

public class CatalogClient : Catalog.CatalogProtoService.CatalogProtoServiceClient
{
    public override AsyncUnaryCall<Catalog.SkuModel> GetSkuByIdGrpcAsync(Catalog.GetSkuByIdRequest r, CallOptions o)
        => Source.Call(new Catalog.SkuModel { AvailableInStock = 5 });
}

public class CouponClient : Client.DiscountProtoService.DiscountProtoServiceClient
{
    public Client.CouponModel Coupon = null!;
    public override AsyncUnaryCall<Client.CouponModel> GetCouponByCodeGrpcAsync(Client.GetCouponByCodeRequest r, CallOptions o)
        => Source.Call(Coupon);
}
