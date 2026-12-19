using System.Text.Json;
using Mapster;
using Marten;
using MassTransit;
using MediatR;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.Caching.Distributed;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Logging.Abstractions;
using Quartz;
using YGZ.Basket.Api.Contracts;
using YGZ.Basket.Api.Controllers;
using YGZ.Basket.Api.Mappings;
using YGZ.Basket.Application.Abstractions.Data;
using YGZ.Basket.Application.Abstractions.Providers.vnpay;
using YGZ.Basket.Application.ShoppingCarts.Commands.CheckoutBasket;
using YGZ.Basket.Application.ShoppingCarts.Commands.CheckoutBasketWithBlockchain;
using YGZ.Basket.Infrastructure.Persistence;
using YGZ.Basket.Infrastructure.Persistence.Repositories;
using YGZ.BuildingBlocks.Shared.Abstractions.HttpContext;
using YGZ.BuildingBlocks.Shared.Contracts.Baskets;
using YGZ.Discount.Application.Coupons;
using YGZ.Discount.Application.Coupons.Commands.UpdateCouponQuantity;
using YGZ.Discount.Infrastructure.Persistence;
using YGZ.Ordering.Application.Orders;
using YGZ.Ordering.Application.Orders.Commands.CreateOrder;
using YGZ.Ordering.Application.Orders.Events.Integrations;
using YGZ.Ordering.Domain.Orders.ValueObjects;
using YGZ.Ordering.Infrastructure.Persistence;
using OrderRepo = YGZ.Ordering.Infrastructure.Persistence.Repositories.GenericRepository<YGZ.Ordering.Application.Orders.Order,YGZ.Ordering.Domain.Orders.ValueObjects.OrderId>;
using DiscountRepo = YGZ.Discount.Infrastructure.Persistence.Repositories.GenericRepository<YGZ.Discount.Domain.Coupons.Coupon,YGZ.Discount.Domain.Coupons.ValueObjects.CouponId>;

public sealed record Actor(Guid Key, string Code, string Method, Guid Customer, string Email)
{
    public static Actor New(string code, string method = "COD") =>
        new(Guid.NewGuid(), code, method, Guid.NewGuid(), Guid.NewGuid().ToString("N")+"@example.invalid");
}

public sealed record HttpReply(int Http, string? State, bool HasLocation, bool HasPayment, bool HasDetails);

public sealed class LocalHost(IDocumentStore store, DbContextOptions<DiscountDbContext> coupons,
    DbContextOptions<OrderDbContext> orders)
{
    public int ProviderCalls;
    public int Schedules;
    public bool ProviderFails;
    public Guid? BlockOrder;
    public int Interrupted;
    object Create(IServiceProvider sp, CreateOrderCommand command)
    {
        if (BlockOrder==command.OrderId)
        {
            Interlocked.Increment(ref Interrupted);
            throw new TimeoutException("synthetic Ordering outage");
        }
        return sp.GetRequiredService<CreateOrderHandler>().Handle(command, default);
    }
    public ServiceProvider Build()
    {
        var services = new ServiceCollection();
        services.AddLogging(b => b.AddConsole(options => options.LogToStandardErrorThreshold=LogLevel.Warning)
            .SetMinimumLevel(LogLevel.Warning));
        services.AddControllers();
        services.AddDistributedMemoryCache();
        services.AddSingleton(store);
        services.AddScoped(_=>new DiscountDbContext(coupons));
        services.AddScoped(_=>new OrderDbContext(orders));
        services.AddScoped<YGZ.Ordering.Application.Abstractions.Data.IGenericRepository<Order,OrderId>,OrderRepo>();
        services.AddScoped<YGZ.Discount.Domain.Abstractions.Data.IGenericRepository<YGZ.Discount.Domain.Coupons.Coupon,
            YGZ.Discount.Domain.Coupons.ValueObjects.CouponId>,DiscountRepo>();
        services.AddScoped<CreateOrderHandler>();
        services.AddScoped<UseCouponHandler>();
        services.AddScoped<CouponCoordinator>();
        services.AddScoped<CheckoutStore>();
        services.AddScoped<ISender>(sp => Calls.Route<ISender>((m,a) => a[0] switch {
            CreateOrderCommand c => Create(sp,c),
            UseCouponCommand c => sp.GetRequiredService<UseCouponHandler>().Handle(c, default),
            _ => throw new TimeoutException("Synthetic interruption")
        }));
        var scheduler = Calls.Route<IScheduler>((m,a) => {
            if (m != "ScheduleJob") throw new NotSupportedException(m);
            Interlocked.Increment(ref Schedules);
            return Task.FromResult(DateTimeOffset.UtcNow);
        });
        services.AddSingleton(Calls.Route<ISchedulerFactory>((m,a) => Task.FromResult(scheduler)));
        services.AddMassTransit(c => {
            c.AddConsumer<CheckoutConsumer>();
            c.AddConsumer<CheckoutOrderConsumer>();
            c.UsingInMemory((context, cfg) => cfg.ConfigureEndpoints(context));
        });
        return services.BuildServiceProvider();
    }

    public async Task<HttpReply> Request(ServiceProvider services, Actor actor, bool poll=false)
    {
        await using var scope = services.CreateAsyncScope();
        await using var session = store.LightweightSession();
        var user = Calls.Route<IUserHttpContext>((m,a) => m switch {
            "GetUserEmail" => actor.Email, "GetUserId" => actor.Customer.ToString(),
            _ => throw new NotSupportedException(m)
        });
        var tenant = Calls.Route<ITenantHttpContext>((m,a) => null);
        var q = scope.ServiceProvider.GetRequiredService<CheckoutStore>();
        var journal = new CheckoutJournal(store,q,user,tenant);
        var cache = services.GetRequiredService<IDistributedCache>();
        var repo = new CachedBasketRepository(NullLogger<CachedBasketRepository>.Instance, new BasketRepository(session),cache);
        var discount = new DiscountClient { Options = coupons };
        var provider = Calls.Route<IVnpayProvider>((m,a) => {
            Interlocked.Increment(ref ProviderCalls);
            return ProviderFails ? "" : "https://payment.invalid/fixture";
        });
        var standard = new CheckoutBasketHandler(repo,journal,user,tenant,discount,provider,
            new HttpContextAccessor { HttpContext=new DefaultHttpContext() },null!,
            NullLogger<CheckoutBasketHandler>.Instance,new Stock());
        var blockchain = new CheckoutBasketWithBlockchainHandler(repo,journal,user,tenant,discount,
            new Stock(),NullLogger<CheckoutBasketWithBlockchainHandler>.Instance);
        var sender = Calls.Route<ISender>((m,a) => a[0] switch {
            CheckoutBasketCommand c => standard.Handle(c, default),
            CheckoutBasketWithBlockchainCommand c => blockchain.Handle(c, default),
            _ => throw new NotSupportedException(m)
        });
        var config=new TypeAdapterConfig();
        new CheckoutBasketMapping().Register(config);
        var controller=new BasketController(NullLogger<BasketController>.Instance,sender,new MapsterMapper.Mapper(config),journal);
        var path="/api/v1/baskets/checkout";
        var ctx = new DefaultHttpContext { RequestServices=scope.ServiceProvider };
        ctx.Request.Path=path+(poll ? "/"+actor.Key : actor.Method=="SOLANA" ? "/blockchain" : "");
        controller.ControllerContext=new ControllerContext { HttpContext=ctx };
        var json=JsonSerializer.Serialize(new { checkout_id=actor.Key,crypto_uuid=actor.Key.ToString(),
            payment_method=actor.Method,discount_code=actor.Code,
            shipping_address=new {contact_name="Lab",contact_phone_number="0000000000",address_line="Test",
                district="Test",province="Test",country="Test"} });
        IActionResult result = poll ? await controller.GetCheckoutStatus(actor.Key,default)
            : actor.Method=="SOLANA" ? await controller.CheckoutBasketWithBlockchain(
                JsonSerializer.Deserialize<CheckoutBasketWithBlockchainRequest>(json)!,default)
            : await controller.CheckoutBasket(JsonSerializer.Deserialize<CheckoutBasketRequest>(json)!,default);
        if (result is NotFoundResult) return new(404,null,false,false,false);
        var obj = (ObjectResult)result;
        if (obj.Value is not CheckoutBasketResponse reply) return new(obj.StatusCode??0,null,false,false,false);
        using var doc=JsonDocument.Parse(JsonSerializer.Serialize(reply));
        var body=doc.RootElement;
        if (body.GetProperty("order_id").GetString()!=actor.Key.ToString()) throw new InvalidDataException("order identity");
        return new(obj.StatusCode??0,body.GetProperty("status").GetString(),
            (result as AcceptedResult)?.Location==path+"/"+actor.Key,
            reply.PaymentRedirectUrl!=null,reply.OrderDetailsRedirectUrl!=null);
    }
}
