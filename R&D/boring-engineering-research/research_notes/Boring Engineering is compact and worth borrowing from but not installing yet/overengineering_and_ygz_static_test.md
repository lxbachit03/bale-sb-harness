# Boring Engineering (alvindemesadev/boring-engineering): over-engineering control and YGZ static test

Read 2026-12-05. Target at `34dae8c`; test repository `lxbachit03/YGZ-Microservices-Multitenancy` at `b144931` (2026-05-13), cloned `--depth 1` into scratch. Static reading only: no agent started, no YGZ or target code run, nothing installed. Sources: [SKILL] = [SKILL.md@34dae8c](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/SKILL.md); [YGZ] = `https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/` + path.

YGZ facts used: 2,005 tracked files (943 `.cs`, 292 `.tsx`, 210 `.ts`); .NET microservices (Basket, Catalog, Discount, Identity, Ordering) with Clean Architecture, CQRS and a shared `BuildingBlocks`; no test project under `Services/`. Its agent rules say "Write unit tests for domain logic and application handlers" ([project-rules-services.mdc:195](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/.cursor/rules/project-rules-services.mdc#L195)) and ask for a Swagger example class per request DTO (lines 73–74).

## 1. Does the skill keep an agent from over-engineering, compared with the Harness?

### Takeaway
By text, it covers new features, abstractions, config options, patterns, layers and file splitting well. It is silent on unrequested tests, drive-by refactors of existing code and minimal diff, and its "existing conventions" exemption can let a project rule override YAGNI. The Harness covers tests (#058) and minimal change (#075) but lacks the concrete abstraction test and built-in-first rule.

### Cited Findings
| Over-engineering kind | Skill text | Harness rule |
| :--- | :--- | :--- |
| Unrequested feature | Step 1 "NO → Do not build it" ([SKILL] 14–21) | #075 "smallest coherent change" |
| Abstraction | Step 4 three questions ([SKILL] 53–63) | none concrete |
| New files | "Excessive file splitting" ([SKILL] 93) | none concrete |
| Config option | "Extra configuration options with only one known value" ([SKILL] 89) | #075 "undocumented default that expands product policy" (partial) |
| Unrequested tests | not covered | #058 needs User authority |
| Drive-by refactor / minimal diff | not covered; Step 5 "Did I add anything ... not ask for?" partial ([SKILL] 73) | #075 "smallest coherent change" (partial) |
| Reuse | Step 2 ([SKILL] 23–30) | xia "Reuse existing local functionality" |

Harness sources: [#075](../../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md), [#058](../../../../docs-harness/project-constraints/1115-unit-test-authority.md), [xia](../../../../.agents/skills/xia/SKILL.md).

### Inferences
- Inference: the skill and the Harness are complementary. Each misses what the other covers.

### Gaps
- Behavioural effect is not measured; this is a text-level judgement.

## 2. Scenario A: "Add ZaloPay as a payment method"

### Takeaway
**Partly prevents.** The gate likely stops a new `IPaymentProvider` + factory that rewrites MoMo and VNPay across Basket and Ordering. It does not stop drive-by fixes in code the agent passes through.

### Cited Findings
- Payment dispatch is a `switch` on `request.PaymentMethod` with VNPAY, MOMO and COD cases. — [YGZ] [CheckoutBasketHandler.cs:357-417](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/CheckoutBasket/CheckoutBasketHandler.cs#L357-L417)
- Each provider has its own interface with different shapes: MoMo `Task<...> CreatePaymentUrlAsync(model)`; VNPay `string CreatePaymentUrl(model, HttpContext)` plus `IpnCheck`. — [IMomoProvider.cs:5-9](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/Abstractions/Providers/Momo/IMomoProvider.cs#L5-L9), [IVnpayProvider.cs:6-11](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/Abstractions/Providers/vnpay/IVnpayProvider.cs#L6-L11)
- Registration is one line per provider. — [Infrastructure/DependencyInjection.cs:28-29,37-38](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Infrastructure/DependencyInjection.cs#L28-L38)
- Ordering has a separate IPN endpoint per provider. — [PaymentController.cs:30,40](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Ordering/YGZ.Ordering.Api/Controllers/PaymentController.cs#L30-L42)
- Temptations an agent passes: `PaymentMethod : SmartEnum<DiscountType>` (wrong generic, [PaymentMethod.cs:7](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Domain/Core/Enums/PaymentMethod.cs#L7)); the hard-coded `* 25000` rate at CheckoutBasketHandler.cs:364 and :391.

### Inferences
- Step 1: unifying providers is not required → do not build. Step 2: copy the existing per-provider pattern. Step 4 Q2 ("would all places need the same change?") is likely NO because the interfaces differ → keep direct. Inference: the factory is blocked.
- With three providers, the Avoid item "patterns for single use cases" no longer applies, so an agent can argue for a strategy map; the outcome depends on Step 4 being run honestly.
- No step forbids fixing the `SmartEnum` generic or moving `25000` into config; Step 5 "Did I add anything" may catch it. Harness #075 "smallest coherent change" covers this case partly.
- The "Security" exemption keeps ZaloPay signature checks, which is correct.

### Gaps
- ZaloPay is a hypothetical request chosen for this test.

## 3. Scenario B: "Cache the coupon lookup in Basket checkout"

### Takeaway
**Partly prevents.** The gate blocks a TTL config option and a decorator framework, but Step 4 can approve a generic cache repository that rewrites three existing caches, and nothing flags the stale-stock risk.

### Cited Findings
- Coupon lookup is a gRPC call per checkout, then `AvailableQuantity <= 0` is checked. — [CheckoutBasketHandler.cs:261-274,292](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/CheckoutBasket/CheckoutBasketHandler.cs#L261-L292)
- Three per-concept caches already exist with the same shape (try, `IDistributedCache`, log, rethrow). — [Infrastructure/DependencyInjection.cs:33-36](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Infrastructure/DependencyInjection.cs#L33-L36), [ModelSlugCacheRepository.cs:8-94](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Infrastructure/Persistence/Repositories/ModelSlugCacheRepository.cs#L8-L94)
- Cache keys live in one constants class. — [CacheKeyPrefixConstants.cs:5-18](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/BuildingBlocks/YGZ.BuildingBlocks.Shared/Constants/CacheKeyPrefixConstants.cs#L5-L18)

### Inferences
- Step 2 points to the existing `IDistributedCache` pattern and key constants: a fourth small cache, as the codebase does today.
- Step 4: Q1 YES (three real places), Q2 plausibly YES, Q3 YES ("cache repository"). Inference: the skill permits "abstract only the genuinely shared behavior", so a generic `ICacheRepository<T>` refactor of the three caches can pass. Step 1 says the refactor is not required, so the steps pull in opposite directions.
- "Extra configuration options with only one known value" blocks a `CouponCacheOptions` class.
- Caching a coupon whose stock is checked at line 292 risks stale data. The skill lists "Reliability" as allowed complexity but has no step that questions a risky requirement. Neither does the Harness beyond #074 evidence and judgment.

### Gaps
- Whether the agent would treat the existing caches as "multiple real places" is a judgement call.

## 4. Scenario C: "Limit each basket item to a quantity of 5"

### Takeaway
**Partly prevents.** The gate blocks a config option and a new validator class, but it misses an unrequested test project: YGZ's own rules ask for tests, and the skill exempts "existing project conventions".

### Cited Findings
- The validator has one rule on `CartItems`. — [StoreBasketValidator.cs:7-15](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/StoreBasket/StoreBasketValidator.cs#L7-L15)
- Error catalog already has `InsufficientQuantity`. — [Errors.Basket.cs:15](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Domain/Core/Errors/Errors.Basket.cs#L15)
- YGZ rules: "Write unit tests for domain logic and application handlers ... Use test fixtures and builders" — [project-rules-services.mdc:193-198](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/.cursor/rules/project-rules-services.mdc#L193-L198). No test project exists under `Services/` (`git ls-files` at `b144931`).
- Skill: "Complexity is always acceptable for ... Existing project architecture and conventions" ([SKILL] 105); "Input validation" allowed ([SKILL] 101).

### Inferences
- Step 2 reuse → add a `RuleForEach` to the existing validator. "One known value" → constant 5, no options class. Inference: these over-builds are blocked.
- A new `YGZ.Basket.Application.Tests` project with fixtures and builders is a large unrequested addition. The skill does not block it and its exemption may encourage it. Harness #058 blocks it.

### Gaps
- Static judgement; no agent run.

## 5. Summary

### Takeaway
Across three scenarios: 0 fully prevented, 3 partly prevented, 0 fully missed. The gate blocks new config, factories and parallel classes; it is weak on drive-by changes, on refactors that pass the three-question test, and on unrequested tests.

### Cited Findings
- See sections 2–4.

### Inferences
- Inference: Harness #058 and #075 already cover the gaps; the skill's Step 4 and Avoid list cover the Harness's gaps.

### Gaps
- No behavioural A/B run (User chose static evaluation for cost).
