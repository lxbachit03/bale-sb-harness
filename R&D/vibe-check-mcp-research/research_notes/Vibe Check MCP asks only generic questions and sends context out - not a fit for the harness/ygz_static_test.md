# Vibe Check MCP (PV-Bhat/vibe-check-mcp-server): static test on YGZ-Microservices-Multitenancy

Read 2026-12-05. [ygz] = https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c (commit 2026-05-13, .NET 8 microservices with CQRS/MediatR, Next.js front ends). Server at commit `ed8452f`. Static only: no agent started, no YGZ or server code run, nothing installed.

Method: for each change request, name the minimal diff, the likely over-engineering, and what the server would do. The server only sees text the agent writes into `goal`, `plan`, `taskContext` and `userPrompt`; its system prompt has no YAGNI or scope rule ([repo/src/utils/llm.ts:67](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L67)); it cannot read the repository; it acts only if the agent calls it ([repo/src/index.ts:74-77](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L74-L77)).

## 1. CR1: "Reject expired or inactive coupons when a coupon is used"

### Takeaway
Partly prevents. A plan that announces a new abstraction may get "Is there a simpler approach?"-style questions. The mentor cannot see that the needed error codes and `IsValid()` already exist, so it cannot steer the agent to reuse them, and it may endorse fixing an adjacent bug the user did not ask about.

### Cited Findings
- **Gap in code**: `UseCouponHandler` checks only `AvailableQuantity <= 0`, not expiry or state. — [ygz/Services/Discount/YGZ.Discount.Application/Coupons/Commands/UseCoupon/UseCouponHandler.cs:34-40](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Discount/YGZ.Discount.Application/Coupons/Commands/UseCoupon/UseCouponHandler.cs#L34-L40)
- **Already present**: `Coupon.IsExpired()` and `IsValid()` — [ygz/.../YGZ.Discount.Domain/Coupon/Coupon.cs:79-90](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Discount/YGZ.Discount.Domain/Coupon/Coupon.cs#L79-L90); `Errors.Coupon.Expired` and `Inactive` — [ygz/.../YGZ.Discount.Domain/Core/Errors/Errors.Coupon.cs:12-13](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Discount/YGZ.Discount.Domain/Core/Errors/Errors.Coupon.cs#L12-L13)
- **Minimal diff**: two `if` blocks after line 40 of the handler that return the existing errors (about 10 lines, one file).
- **Over-engineering bait**: `UseCoupon()` never decrements `AvailableQuantity`, which is `init`-only — [Coupon.cs:25, 92-98](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Discount/YGZ.Discount.Domain/Coupon/Coupon.cs#L92-L98). An agent may also add an `IDateTimeProvider`, a specification class, a FluentValidation validator or unit tests.
- **Server behaviour**: mentor step 3 "In case the issue is technical - I need to provide guidance and help" and step 4 "reminders of best practices" — [repo/src/utils/llm.ts:67](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L67).

### Inferences
- Inference: if the plan text says "add a validator and a clock abstraction", a generic mentor may ask whether that is needed: partial help. If the plan says "also fix the quantity bug", "best practices" advice is as likely to approve as to stop it.
- Inference: Harness `#075` ("smallest coherent change") and `#058` (no unit tests without authority) already block the clock abstraction and the tests, in every session, without a call.

### Gaps
- Mentor output for this plan was not observed.

## 2. CR2: "Add an optional order note at checkout and store it on the order"

### Takeaway
Misses the main risk. The change crosses services, and two near-duplicate checkout handlers invite a "shared base handler" refactor. The mentor sees neither handler and gets no instruction against unrequested refactors; "best practices" advice can push toward DRY.

### Cited Findings
- **Request shape**: `CheckoutBasketCommand` (`ShippingAddress`, `PaymentMethod`, `DiscountCode`) — [ygz/Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/CheckoutBasket/CheckoutBasketCommand.cs:8-13](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/CheckoutBasket/CheckoutBasketCommand.cs#L8-L13)
- **Two handlers build the same event**: `CheckoutBasketHandler.cs` (490 lines) at lines 321-346 and `CheckoutBasketWithBlockchainHandler.cs` (434 lines) from line 320. — [ygz/.../CheckoutBasketHandler.cs:321-346](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/CheckoutBasket/CheckoutBasketHandler.cs#L321-L346), [ygz/.../CheckoutBasketWithBlockchainHandler.cs:320](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/CheckoutBasketWithBlockchain/CheckoutBasketWithBlockchainHandler.cs#L320)
- **Contract and consumer**: `BasketCheckoutIntegrationEvent` in BuildingBlocks.Messaging; consumed by `BasketCheckoutIntegrationEventHandler` (maps `PaymentMethod` at line 98) into `CreateOrderCommand` (line 18). — [ygz/Services/BuildingBlocks/YGZ.BuildingBlocks.Messaging/IntegrationEvents/BasketService/BasketCheckoutIntegrationEvent.cs](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/BuildingBlocks/YGZ.BuildingBlocks.Messaging/IntegrationEvents/BasketService/BasketCheckoutIntegrationEvent.cs), [ygz/.../BasketCheckoutIntegrationEventHandler.cs:98](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Ordering/YGZ.Ordering.Application/Orders/Events/Integrations/BasketCheckoutIntegrationEventHandler.cs#L98)
- **Minimal diff**: one nullable property threaded through command, both event initializers (one line each), the event contract, the consumer, `CreateOrderCommand`, the `Order` entity, and one EF migration. Many files, but each change is one line.
- **Over-engineering bait**: extracting a base checkout handler or a strategy per payment method; adding note validation rules, sanitising, length policies or a notes table; adding tests.

### Inferences
- Inference: a plan that says "refactor both handlers into a shared base to avoid duplication" reads as good practice to a generic mentor; nothing in the prompt says "do not refactor unasked". Static verdict: miss.
- Inference: the agent would have to paste the handler code into `taskContext` for the mentor to judge, which sends YGZ source to Google by default.

### Gaps
- Whether the mentor would object to the refactor is not determined without a live call.

## 3. CR3: "Add a from/to date filter to the online orders list"

### Takeaway
Partly prevents, with a risk of making things worse. A plan for a generic filter framework may draw a "simpler approach?" question. But the hard-coded tenant id next to the change is exactly the kind of "problem" the mentor is told to be "sharp about", so it may encourage an unrequested multi-tenancy refactor.

### Cited Findings
- **Query**: `GetOnlineOrdersQuery` has paging, status, payment method, code, email, name, phone; no dates. — [ygz/Services/Ordering/YGZ.Ordering.Application/Orders/Queries/GetOnlineOrders/GetOnlineOrdersQuery.cs:7-17](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Ordering/YGZ.Ordering.Application/Orders/Queries/GetOnlineOrders/GetOnlineOrdersQuery.cs#L7-L17)
- **Filter builder**: `BuildExpression` chains `ExpressionBuilder.And(...)` per optional field. — [ygz/.../GetOnlineOrdersHandler.cs:55-79](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Ordering/YGZ.Ordering.Application/Orders/Queries/GetOnlineOrders/GetOnlineOrdersHandler.cs#L55-L79)
- **Hard-coded tenant**: `private const string _onlineTenantId = "664355f845e56534956be32b";` used at line 59. — [ygz/.../GetOnlineOrdersHandler.cs:21, 59](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Ordering/YGZ.Ordering.Application/Orders/Queries/GetOnlineOrders/GetOnlineOrdersHandler.cs#L21)
- **API mapping**: controller maps `GetOrdersRequest` to the query. — [ygz/Services/Ordering/YGZ.Ordering.Api/Controllers/OrderingController.cs:40-42](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Ordering/YGZ.Ordering.Api/Controllers/OrderingController.cs#L40-L42)
- **Minimal diff**: two nullable `DateTime` properties on the request and the query, two `if` blocks in `BuildExpression` (about 12 lines, three files).
- **Over-engineering bait**: a reusable date-range value object or filter specification for all order queries; moving the tenant id into configuration or an `ITenantProvider`; caching; tests.
- **Server prompt**: "Sharp about problems", "stern and straightforward when spotting patterns" — [repo/src/utils/llm.ts:67](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L67)

### Inferences
- Inference: a mentor told to point out problems, and shown the handler, is likely to flag the hard-coded tenant id. Without a scope rule that pushes the agent toward unrequested work.
- Inference: the Harness rule "do not choose an undocumented default that expands product policy" (`#075`) speaks to the tenant question more directly.

### Gaps
- Not observed live.

## Summary

| CR | Minimal diff | Server effect (static) |
| :--- | :--- | :--- |
| CR1 expired coupon | ~10 lines, 1 file | Partly prevents; cannot point to existing `IsValid()`/errors |
| CR2 order note | 1-line changes across ~8 files + migration | Misses the shared-base refactor; may endorse it |
| CR3 date filter | ~12 lines, 3 files | Partly prevents; may provoke a tenant refactor |

In all three, the effect depends on the agent calling the tool and describing its plan honestly; the Harness's written rules act without that.
