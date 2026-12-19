# Andrej Karpathy Skills (multica-ai/andrej-karpathy-skills): static test on YGZ-Microservices-Multitenancy

Read 2026-12-05. Target commit `2c60614`. Test repository
[YGZ](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy) at commit
`b144931bfda55938676845ccfbb282b18b298a9c` (2026-05-13), cloned with
`git clone --depth 1` into the session scratch folder. Static only: no agent started, no
YGZ or target code run, nothing installed. YGZ paths below are relative to the YGZ root.

YGZ in brief: .NET 8 microservices (Basket, Catalog, Discount, Identity, Ordering, a YARP
gateway, `BuildingBlocks`), Next.js apps, a Solana payment program; 943 tracked `.cs`
files and **no test project** (`git ls-files | grep -i test` finds only Identity test
controllers and front-end assets).

Rating scale: **prevents** (a rule names the extra), **partly prevents** (a rule covers
part, or covers it only by judgment), **misses** (no rule applies, or a rule pushes the
other way).

## 1. Request A: "Using a coupon does not decrease its quantity. Fix it."

### Takeaway
**Partly prevents.** Surgical Changes stops a handler-wide refactor and keeps the
commented-out code in place. But Goal-Driven Execution pushes the agent to "write a test
that reproduces it", which in YGZ means a new test project, new packages and a solution
change. Simplicity First does not stop concurrency machinery, because a race is a
*possible* scenario.

### Cited Findings
- **The bug**: `Coupon.UseCoupon()` only throws when out of stock and never decrements
  (`Services/Discount/YGZ.Discount.Domain/Coupon/Coupon.cs:92-98`).
  `AvailableQuantity` is `init`-only (`Coupon.cs:25`), so the fix needs a `private set`
  and one `AvailableQuantity--`.
- **Handler**: checks stock at `UseCouponHandler.cs:34`, calls `coupon.UseCoupon()` at
  `:42`, saves at `:44`, logs `remainingQuantity` at `:55`
  (`Services/Discount/YGZ.Discount.Application/Coupons/Commands/UseCoupon/`).
- **Dead code nearby**: a commented-out update method in
  `Services/Discount/YGZ.Discount.Infrastructure/Persistence/Repositories/DiscountRepository.cs:125-153`.
- **Minimal fix**: two lines in `Coupon.cs` (setter and decrement). Inference.
- **Likely extras**: optimistic concurrency token plus migration, a distributed lock,
  a domain event `CouponUsed`, a rewrite of the logging pattern, deleting the commented
  method, a new xUnit project. Inference from the code shape.
- **Target rules that apply**: "Don't refactor things that aren't broken" and "If you
  notice unrelated dead code, mention it - don't delete it" (CLAUDE.md:35, 37) stop the
  refactor and the deletion. "No error handling for impossible scenarios" (CLAUDE.md:24)
  does not cover a possible race. "Fix the bug → Write a test that reproduces it, then
  make it pass" (CLAUDE.md:51) asks for the test project. — [CLAUDE.md](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/CLAUDE.md)
- **Harness**: #058 forbids the test without User authority; #075 step 3 "smallest
  coherent change". — [#058](../../../../docs-harness/project-constraints/1115-unit-test-authority.md), [#075](../../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md)

### Inferences
- Inference: "Think Before Coding — surface tradeoffs" (CLAUDE.md:9) would likely make
  the agent mention the race; whether it then adds a lock is left to judgment.

### Gaps
- No agent run, so the "likely extras" are predictions from the code, not observed diffs.

## 2. Request B: "The category list is slow. Cache it."

### Takeaway
**Prevents (mostly).** "No abstractions for single-use code" and "No configurability
that wasn't requested" name the two usual extras: a generic cache service or MediatR
caching behavior in `BuildingBlocks`, and TTL options. EXAMPLES.md even has a "make it
faster" case. The open point, which write commands must invalidate the cache, is a
product decision; "If uncertain, ask" covers it only by judgment.

### Cited Findings
- **Hot path**: `GetCategoriesHandler.Handle` loads all categories and all product
  models on every call (`Services/Catalog/YGZ.Catalog.Application/Categories/Queries/GetCategories/GetCategoriesHandler.cs:30-54`, loads at `:32-35`).
- **Existing pattern**: a single-purpose cache interface
  `IProductCatalogCacheService` (`Services/Catalog/YGZ.Catalog.Application/Abstractions/Caching/IProductCatalogCacheService.cs:6-17`)
  with an `IDistributedCache` implementation, fixed key and fixed 24 h TTL
  (`Services/Catalog/YGZ.Catalog.Infrastructure/Services/Caching/ProductCatalogCacheService.cs:16-19`),
  registered at `Services/Catalog/YGZ.Catalog.Infrastructure/DependencyInjection.cs:34`.
- **Shared pipeline**: `Services/BuildingBlocks/YGZ.BuildingBlocks.Shared/Behaviors/` holds only
  `RequestLoggingPipelineBehavior.cs` and `ValidationPipelineBehavior.cs`; a new
  `CachingPipelineBehavior` there would reach all five services.
- **Target rules**: CLAUDE.md:21–23 (features, abstractions, configurability);
  "Match existing style" (CLAUDE.md:36); EXAMPLES.md "Example 2: Multiple
  Interpretations", where "faster" gets caching, indexes and async without asking. — [EXAMPLES.md](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/EXAMPLES.md)
- **Harness**: #075 step 2 "neighboring patterns"; xia "Reuse existing local
  functionality"; #074 for the invalidation policy.

### Inferences
- Inference: the minimal change follows the existing pattern: one category cache
  service or `IDistributedCache` use in the handler, a fixed key and TTL.
- Inference: neither the target nor the Harness tells the agent how far invalidation
  should reach; both rely on asking.

### Gaps
- Whether the agent would see `IProductCatalogCacheService` without a search was not
  tested.

## 3. Request C: "Add a minimum order amount to coupons."

### Takeaway
**Prevents (mostly).** The trap is YGZ's own design docs, which describe a full promotion
resolution service and an "improved" schema. "No features beyond what was asked" and the
line-trace test reject that scope. The target does not say whether a design doc in the
repository counts as a request; the Harness does (#074: adjacent material is not product
intent).

### Cited Findings
- **Necessary spread** (not over-engineering): `Coupon.cs` (next to `MaxDiscountAmount`
  at `:24`), `CreateCouponCommand.cs:14`, `Services/Discount/YGZ.Discount.Grpc/Protos/discount.proto:58-67`
  (`CouponModel`), an EF migration (existing naming: `20260102172014_InitialMigration7.cs`),
  and the cart calculation in `Services/BuildingBlocks/YGZ.BuildingBlocks.Shared/Utils/CalculatePrice.cs:67-101`.
- **Temptation**: `Services/docs/databases/discount/implementation-guide.md:175` "Strategy 3:
  Coupon-Based Discounts" with `MinOrderAmount` at `:196` and `:290`, then
  "Promotion Resolution Service" at `:351`; `improved-discount-schema.sql:27`;
  `promotion-strategies-design.md:37` "Recommended Schema Improvements".
- **Target rules**: CLAUDE.md:21 and :43. "Match existing style" (CLAUDE.md:36) also
  favors `double?` like `MaxDiscountAmount`, not the doc's `decimal?`.
- **Harness**: #074 "adjacent code does not establish product intent"; #075 step 3.

### Inferences
- Inference: a multi-service change is not a reason to fail the rule; the line-trace test
  accepts each file because each traces to the field.
- Inference: the `double` vs `decimal` choice is a product decision that "If uncertain,
  ask" may or may not trigger.

### Gaps
- No agent run.

## 4. Summary

| Request | Rating | Main reason |
| :--- | :--- | :--- |
| A. Coupon quantity bug | partly prevents | refactor and dead-code rules work; rule 4 asks for a new test project; races not covered |
| B. Cache categories | prevents (mostly) | names single-use abstraction and configurability; invalidation left to asking |
| C. Min order amount | prevents (mostly) | "no features beyond" rejects the design-doc scope; doc-as-authority not addressed |

Overall: the target names the right extras, and its line-trace test is useful. In YGZ its
test-first rule works against minimal diffs. The Harness already blocks that through #058.
