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
using Shipping = YGZ.Basket.Application.ShoppingCarts.Commands.CheckoutBasket.ShippingAddressCommand;
using Event = YGZ.BuildingBlocks.Messaging.IntegrationEvents.BasketService.BasketCheckoutIntegrationEvent;
using DiscountRepo = YGZ.Discount.Infrastructure.Persistence.Repositories.GenericRepository<YGZ.Discount.Domain.Coupons.Coupon,YGZ.Discount.Domain.Coupons.ValueObjects.CouponId>;
using OrderRepo = YGZ.Ordering.Infrastructure.Persistence.Repositories.GenericRepository<YGZ.Ordering.Application.Orders.Order,YGZ.Ordering.Domain.Orders.ValueObjects.OrderId>;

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

// Capture the actual outgoing message. Delivery is deliberately a separate operation.
public sealed class CartSession
{
    public readonly List<byte[]> Outbox = new();
    public readonly DiscountClient Discount;
    readonly IBasketRepository repository;
    readonly IUserHttpContext user;
    readonly ITenantHttpContext tenant;
    readonly IPublishEndpoint publish;
    readonly Stock catalog = new();
    readonly string code;
    public int Deletes;
    public decimal? ProviderAmount;
    public CartSession(DbContextOptions<DiscountDbContext> db, string key, bool split, bool rival=false)
    {
        code = key;
        Discount = new DiscountClient { Options = db };
        ShoppingCartItem Item(int i, int price, int count) => ShoppingCartItem.Create(true,
            "m", "s"+i, "Item", Model.Create("iPhone 15"), Color.Create("Blue"), Storage.Create("128GB"),
            "image", price, count, "model", i, 5);
        // Return the same immutable client input on resubmission, even after a simulated deletion.
        string email = rival ? "other@example.invalid" : "demo@example.invalid";
        ShoppingCart Cart() => ShoppingCart.Create(email,
            split ? new() { Item(1,25,2), Item(2,150,1) } : new() { Item(1,200,1) });
        repository = Calls.Route<IBasketRepository>((m,a) => m switch {
            "GetBasketAsync" => Task.FromResult(Result<ShoppingCart>.Success(Cart())),
            "DeleteSelectedItemsBasketAsync" => Task.FromResult(Result<bool>.Success(++Deletes > 0)),
            _ => throw new NotSupportedException(m)
        });
        user = Calls.Route<IUserHttpContext>((m,a) => m switch {
            "GetUserEmail" => email,
            "GetUserId" => rival ? "00000000-0000-0000-0000-000000000002" : "00000000-0000-0000-0000-000000000001",
            _ => throw new NotSupportedException(m)
        });
        tenant = Calls.Route<ITenantHttpContext>((m,a) => null);
        publish = Calls.Route<IPublishEndpoint>((m,a) => {
            if (m != "Publish" || a[0] is not Event e) throw new NotSupportedException(m);
            Outbox.Add(JsonSerializer.SerializeToUtf8Bytes(e));
            return Task.CompletedTask;
        });
    }
    public async Task<decimal> Preview()
    {
        var preview = new GetCheckoutBasketHandler(repository,user,Discount,NullLogger<GetCheckoutBasketHandler>.Instance,catalog);
        return (await preview.Handle(new GetCheckoutBasketQuery(code), default)).Response!.TotalAmount;
    }
    public async Task<string> Checkout(Guid key, string method, bool fail)
    {
        var address = new Shipping { ContactName="Lab", ContactPhoneNumber="0000000000", AddressLine="Lab",
            District="Test", Province="Test", Country="Test" };
        try
        {
            if (method == "SOLANA")
            {
                var handler = new CheckoutBasketWithBlockchainHandler(repository,publish,user,tenant,Discount,catalog,
                    NullLogger<CheckoutBasketWithBlockchainHandler>.Instance);
                var result = await handler.Handle(new CheckoutBasketWithBlockchainCommand {
                    CryptoUUID=key.ToString(), PaymentMethod=method, DiscountCode=code, ShippingAddress=address
                }, default);
                return result.IsSuccess ? "accepted" : "rejected";
            }
            var provider = Calls.Route<IVnpayProvider>((m,a) => {
                ProviderAmount = ((VnpayInformationModel)a[0]!).Amount;
                return fail ? "" : "https://payment.invalid/synthetic";
            });
            var standard = new CheckoutBasketHandler(repository,publish,user,tenant,Discount,provider,
                new HttpContextAccessor { HttpContext = new DefaultHttpContext() },null!,
                NullLogger<CheckoutBasketHandler>.Instance,catalog);
            var body = JsonSerializer.SerializeToUtf8Bytes(new {
                checkout_id=key, payment_method=method, discount_code=code,
                shipping_address = new { contact_name=address.ContactName,
                    contact_phone_number=address.ContactPhoneNumber, address_line=address.AddressLine,
                    district=address.District, province=address.Province, country=address.Country }
            });
            var request = JsonSerializer.Deserialize<YGZ.Basket.Api.Contracts.CheckoutBasketRequest>(body)!;
            var config = new TypeAdapterConfig();
            new YGZ.Basket.Api.Mappings.CheckoutBasketMapping().Register(config);
            var command = new MapsterMapper.Mapper(config).Map<CheckoutBasketCommand>(request);
            var reply = await standard.Handle(command, default);
            return reply.IsSuccess ? "accepted" : "rejected";
        }
        catch (RpcException ex) { return ex.StatusCode.ToString(); }
    }
}

public sealed class OrderHost(DbContextOptions<OrderDbContext> options)
{
    public int Scheduled;
    public int Attempts;
    public async Task<bool> Exists(Guid id)
    {
        await using var db = new OrderDbContext(options);
        var key = OrderId.Of(id);
        return await db.Orders.AsNoTracking().AnyAsync(o=>o.Id==key);
    }
    public async Task<bool> Deliver(Event message)
    {
        Interlocked.Increment(ref Attempts);
        await using var db = new OrderDbContext(options);
        var scheduler = Calls.Route<IScheduler>((m,a) => {
            if (m != "ScheduleJob") throw new NotSupportedException(m);
            Interlocked.Increment(ref Scheduled);
            return Task.FromResult(DateTimeOffset.UtcNow);
        });
        var factory = Calls.Route<ISchedulerFactory>((m,a) => Task.FromResult(scheduler));
        var handler = new CreateOrderHandler(new OrderRepo(db,NullLogger<OrderRepo>.Instance), factory,
            NullLogger<CreateOrderHandler>.Instance);
        Result<bool>? result = null;
        async Task<Result<bool>> Send(CreateOrderCommand c) => result = await handler.Handle(c, default);
        var sender = Calls.Route<ISender>((m,a) => Send((CreateOrderCommand)a[0]!));
        var consumer = new BasketCheckoutIntegrationEventHandler(sender, NullLogger<BasketCheckoutIntegrationEventHandler>.Instance);
        var context = Calls.Route<ConsumeContext<Event>>((m,a) => m=="get_Message" ? message : throw new NotSupportedException(m));
        await consumer.Consume(context);
        return result?.IsSuccess == true && result.Response;
    }
}
