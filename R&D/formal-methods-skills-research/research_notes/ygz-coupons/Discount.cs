// Real server conversion, protobuf round trip, queries and two checkout calculation methods.
// The mediator, basket repository, identity and catalog supply synthetic in-memory inputs.
extern alias server;
extern alias basket;
using Google.Protobuf;
using Grpc.Core;
using MediatR;
using Microsoft.Extensions.Logging.Abstractions;
using System.Reflection;
using System.Runtime.CompilerServices;
using System.Text.Json;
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
using YGZ.BuildingBlocks.Shared.Contracts.Discounts;
using YGZ.BuildingBlocks.Shared.Enums;
using YGZ.Discount.Domain.Coupons;
using YGZ.Discount.Domain.Coupons.ValueObjects;
using Service = server::YGZ.Discount.Grpc.GrpcServices.DiscountService;
using Server = server::YGZ.Discount.Grpc.Protos;
using Client = basket::YGZ.Discount.Grpc.Protos;
using Catalog = basket::YGZ.Catalog.Api.Protos;

var observed = new List<object>();
var sender = DispatchProxy.Create<ISender, Source>();
var service = new Service(null!, sender, NullLogger<Service>.Instance);
var repo = DispatchProxy.Create<IBasketRepository, Source>();
var user = DispatchProxy.Create<IUserHttpContext, Source>();
var catalog = new CatalogClient();
var discount = new CouponClient();
var get = new GetBasketHandler(repo, user, discount, catalog, NullLogger<GetBasketHandler>.Instance);
var preview = new GetCheckoutBasketHandler(repo, user, discount, NullLogger<GetCheckoutBasketHandler>.Instance, catalog);
var id = CouponId.Of("00000000-0000-0000-0000-000000000001");
foreach (var kind in new[] { EDiscountType.PERCENTAGE, EDiscountType.FIXED_AMOUNT })
foreach (int units in new[] { 0, 1, 10, 99, 100, 101, 1000, 10000 })
foreach (int total in new[] { 200, 300 })
foreach (int? cap in new int?[] { null, 20 })
{
    var coupon = Coupon.Create(id, Code.Of("LAB"), "Lab", "", EProductClassification.IPHONE,
        EPromotionType.COUPON, EDiscountState.ACTIVE, kind, units / 100.0, stock: 1, maxDiscountAmount: cap);
    ((Source)(object)sender).Coupon = coupon.ToResponse();
    var reply = await service.GetCouponByCodeGrpc(new Server.GetCouponByCodeRequest { CouponCode = "LAB" }, null!);
    var message = Client.CouponModel.Parser.ParseFrom(reply.ToByteArray());
    discount.Coupon = message;
    ((Source)(object)repo).Price = total;
    var view = (await get.Handle(new GetBasketQuery("LAB"), default)).Response!;
    var checkout = (await preview.Handle(new GetCheckoutBasketQuery("LAB"), default)).Response!;
    var pay = Calculate(typeof(CheckoutBasketHandler), total, message);
    var alternative = Calculate(typeof(CheckoutBasketWithBlockchainHandler), total, message);
    observed.Add(new { kind = kind.Name, units, total, cap, wire = message.DiscountType.ToString(),
        decoded = view.DiscountType, normalized = view.DiscountValue,
        displayed = new[] { view.CouponApplied!.DiscountValue, checkout.CouponApplied!.DiscountValue },
        discounts = new[] { view.DiscountAmount, checkout.DiscountAmount, pay.DiscountAmount, alternative.DiscountAmount },
        totals = new[] { view.TotalAmount, checkout.TotalAmount, pay.TotalAmount, alternative.TotalAmount } });
}
Console.WriteLine(JsonSerializer.Serialize(new {
    operatorEqual = EDiscountType.FIXED_AMOUNT == EDiscountType.PERCENTAGE,
    methodEqual = EDiscountType.UNKNOWN.Equals(EDiscountType.PERCENTAGE),
    observed
}));

static ShoppingCart Calculate(Type handler, int total, Client.CouponModel model)
{
    // These instance helpers only depend on their two arguments. Never run payment or publish events.
    var method = handler.GetMethod("HandleFinalCart", BindingFlags.Instance | BindingFlags.NonPublic)!;
    return (ShoppingCart)method.Invoke(RuntimeHelpers.GetUninitializedObject(handler),
        new object[] { Source.Cart(total), model })!;
}

public class Source : DispatchProxy
{
    public CouponResponse Coupon = null!;
    public int Price;
    public static ShoppingCart Cart(int price) => ShoppingCart.Create("demo@example.invalid",
        new() { ShoppingCartItem.Create(true, "m", "s", "Item", Model.Create("iPhone 15"), Color.Create("Blue"),
            Storage.Create("128GB"), "image", price, 1, "model", 1, 5) });

    protected override object Invoke(MethodInfo? method, object?[]? args) => method!.Name switch
    {
        "Send" => Task.FromResult(Result<CouponResponse>.Success(Coupon)),
        "GetBasketAsync" => Task.FromResult(Result<ShoppingCart>.Success(Cart(Price))),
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
