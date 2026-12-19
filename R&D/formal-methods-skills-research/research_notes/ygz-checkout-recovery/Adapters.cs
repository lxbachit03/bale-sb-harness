extern alias server;
extern alias basket;
using System.Reflection;
using System.Text.Json;
using Google.Protobuf;
using Grpc.Core;
using Mapster;
using MassTransit;
using MediatR;
using Microsoft.AspNetCore.Http;
using Microsoft.Extensions.Logging.Abstractions;
using Microsoft.EntityFrameworkCore;
using Quartz;
using YGZ.Basket.Application.Abstractions.Data;
using YGZ.Basket.Application.Abstractions.Providers.vnpay;
using YGZ.Basket.Application.ShoppingCarts.Queries.GetCheckoutBasket;
using YGZ.Basket.Application.ShoppingCarts.Commands.CheckoutBasket;
using YGZ.Basket.Application.ShoppingCarts.Commands.CheckoutBasketWithBlockchain;
using YGZ.Basket.Domain.ShoppingCart;
using YGZ.Basket.Domain.ShoppingCart.Entities;
using YGZ.Basket.Domain.ShoppingCart.ValueObjects;
using YGZ.BuildingBlocks.Shared.Abstractions.HttpContext;
using YGZ.BuildingBlocks.Shared.Abstractions.Result;
using YGZ.BuildingBlocks.Messaging.IntegrationEvents.BasketService;
using YGZ.Discount.Application.Coupons.Queries.GetByCouponCode;
using YGZ.Discount.Application.Coupons.Commands.UpdateCouponQuantity;
using YGZ.Discount.Domain.Coupons;
using YGZ.Discount.Domain.Coupons.ValueObjects;
using YGZ.Discount.Infrastructure.Persistence;
using YGZ.Ordering.Application.Orders;
using YGZ.Ordering.Application.Orders.Commands.CreateOrder;
using YGZ.Ordering.Application.Orders.Events.Integrations;
using YGZ.Ordering.Infrastructure.Persistence;
using YGZ.Ordering.Domain.Orders.ValueObjects;
using Service = server::YGZ.Discount.Grpc.GrpcServices.DiscountService;
using Server = server::YGZ.Discount.Grpc.Protos;
using Client = basket::YGZ.Discount.Grpc.Protos;
using Catalog = basket::YGZ.Catalog.Api.Protos;
using DiscountRepo = YGZ.Discount.Infrastructure.Persistence.Repositories.GenericRepository<YGZ.Discount.Domain.Coupons.Coupon,YGZ.Discount.Domain.Coupons.ValueObjects.CouponId>;

public class Calls : DispatchProxy
{
    Func<string,object?[],object?> handler = null!;
    public static T Route<T>(Func<string,object?[],object?> fn) where T: class
    {
        var proxy = Create<T,Calls>();
        ((Calls)(object)proxy).handler = fn;
        return proxy;
    }
    protected override object? Invoke(MethodInfo? method, object?[]? args) => handler(method!.Name, args!);
    public static AsyncUnaryCall<T> Rpc<T>(Task<T> value) => new(value, Task.FromResult(new Metadata()),
        () => Status.DefaultSuccess, () => new Metadata(), () => { });
}

public class Stock : Catalog.CatalogProtoService.CatalogProtoServiceClient
{
    public override AsyncUnaryCall<Catalog.SkuModel> GetSkuByIdGrpcAsync(Catalog.GetSkuByIdRequest r, CallOptions o)
        => Calls.Rpc(Task.FromResult(new Catalog.SkuModel { AvailableInStock = 10 }));
}

public class DiscountClient : Client.DiscountProtoService.DiscountProtoServiceClient
{
    public DbContextOptions<DiscountDbContext> Options = null!;
    public bool Timeout;
    static Service Endpoint(DiscountDbContext db)
    {
        var repo = new DiscountRepo(db, NullLogger<DiscountRepo>.Instance);
        var read = new GetCouponByCodeHandler(repo, NullLogger<GetCouponByCodeHandler>.Instance);
        var use = new UseCouponHandler(repo, NullLogger<UseCouponHandler>.Instance);
        var sender = Calls.Route<ISender>((method,args) => args[0] switch {
            GetCouponByCodeQuery q => read.Handle(q, default),
            UseCouponCommand c => use.Handle(c, default),
            _ => throw new NotSupportedException(method)
        });
        var config = new TypeAdapterConfig();
        new server::YGZ.Discount.Grpc.Mappings.BooleanMapping().Register(config);
        new server::YGZ.Discount.Grpc.Mappings.CouponMapping().Register(config);
        return new Service(new MapsterMapper.Mapper(config), sender, NullLogger<Service>.Instance);
    }
    async Task<Client.CouponModel> Read(Client.GetCouponByCodeRequest r)
    {
        if (Timeout) throw new RpcException(new Status(StatusCode.DeadlineExceeded, "synthetic deadline"));
        await using var db = new DiscountDbContext(Options);
        var response = await Endpoint(db).GetCouponByCodeGrpc(Server.GetCouponByCodeRequest.Parser.ParseFrom(r.ToByteArray()), null!);
        return Client.CouponModel.Parser.ParseFrom(response.ToByteArray());
    }
    public override AsyncUnaryCall<Client.CouponModel> GetCouponByCodeGrpcAsync(Client.GetCouponByCodeRequest r, CallOptions o)
        => Calls.Rpc(Read(r));

    public static async Task<bool> Use(DiscountDbContext db, string id)
    {
        var request = new Client.UseCouponRequest { CouponId = id };
        var reply = await Endpoint(db).UseCouponGrpc(Server.UseCouponRequest.Parser.ParseFrom(request.ToByteArray()), null!);
        return Client.BooleanResponse.Parser.ParseFrom(reply.ToByteArray()).IsSuccess;
    }
}
