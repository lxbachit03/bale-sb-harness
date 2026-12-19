# anti-overengineering.mdc (PatrickJS/awesome-cursorrules): static test on YGZ-Microservices-Multitenancy

Read 2026-12-05. YGZ cloned with `git clone --depth 1` into the session scratch folder,
commit [`b144931`](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/tree/b144931bfda55938676845ccfbb282b18b298a9c)
(2026-05-13), 2,005 tracked files. Rule at `b044f95`. Static only: no agent started, no
YGZ or target code run, nothing installed. YGZ paths below are relative to its root;
line numbers are at `b144931`.

## 0. Context: YGZ already runs on Cursor rules

### Takeaway
YGZ ships 28 `.mdc` files (root, `Services/`, each service, both Next.js apps,
`Gateways/`). None of them restrains scope. One of them tells the agent to write tests,
which the target rule no longer counters.

### Cited Findings
- **28 `.mdc` files**, for example `Services/.cursor/rules/project-rules-services.mdc`, `Services/Discount/.cursor/rules/project-rules-discount.mdc`, `apps/admin/.cursor/rules/api-conventions.mdc`. — `git ls-files`, 2026-12-05
- **Pro-test rule**: `Services/.cursor/rules/project-rules-services.mdc:195-196` "Write unit tests for domain logic and application handlers" / "Write integration tests for API endpoints".
- **Optional ceremony**: `Services/Discount/.cursor/rules/project-rules-discount.mdc:30` each command/query folder holds the command, the handler "and optionally `{Command/Query}NameValidator.cs`".
- **No test projects**: no tracked `*.Tests/`, `*.test.*` or `*.spec.*` path. — `git ls-files`, 2026-12-05
- **Scope words absent**: a `Grep` of all 28 `.mdc` files for "only change, not asked, unrequested, YAGNI, over-engineer" finds nothing; "Minimal" appears only for gateway controllers (`Gateways/.cursor/project-rules-gateways.mdc:21,137,218`).
- **Side finding**: several YGZ rules nest `alwaysApply` under `globs:` or `AI:` (for example `Services/Discount/.cursor/rules/custom-agent.mdc:2-3`, `project-rules-discount.mdc:6-7`), and `Gateways/.cursor/*.mdc` sit outside a `rules/` folder.

### Inferences
- Inference: an agent in YGZ that follows `project-rules-services.mdc:195` will add test
  projects for small changes. The target rule, which dropped "tests without being asked",
  does not stop that. Moyu's PR #218 text would have.
- Inference (not verified against Cursor docs): the malformed frontmatter and the
  `Gateways/.cursor/` location may stop some YGZ rules from loading as intended.

## 1. Change request A: "UseCoupon must reject expired or inactive coupons"

### Takeaway
**Partly prevents.** The rule blocks the refactor and defensive-code temptations. It
does not block new tests, and its "concrete need" wording leaves room for a validation
abstraction.

### Cited Findings
- **Minimal change**: two guards in `Services/Discount/YGZ.Discount.Application/Coupons/Commands/UseCoupon/UseCouponHandler.cs` between lines 40 and 42, returning the existing `Errors.Coupon.Expired` and `Errors.Coupon.Inactive` (`Services/Discount/YGZ.Discount.Domain/Core/Errors/Errors.Coupon.cs:12-13`) and using the existing `Coupon.IsExpired()` and `DiscountState` (`Services/Discount/YGZ.Discount.Domain/Coupon/Coupon.cs:19,79-82`). About 10 lines, one file.
- **Temptation 1, refactor**: `Coupon.UseCoupon()` throws `InvalidOperationException` (`Coupon.cs:92-98`), while the service rule says "Never throw exceptions from application layer; use Result pattern instead" (`project-rules-discount.mdc:38`). An agent may rewrite the entity to return `Result`. Rule: "Do not modify unrequested code" (line 10) → **prevents**.
- **Temptation 2, adjacent bug**: `UseCoupon()` never decrements `AvailableQuantity` (`Coupon.cs:92-98`, and the property is `init`-only at `Coupon.cs:25`). An agent may "fix" it. Rule line 10 → **prevents the fix**, but no line tells the agent to report it.
- **Temptation 3, abstraction**: a `CouponValidator` / specification class, since `Coupon.IsValid()` (`Coupon.cs:84-90`) already bundles the checks. Rule: "add abstractions without a concrete need" → **partly**: an agent can call reuse a concrete need.
- **Temptation 4, tests**: a new test project, prompted by `project-rules-services.mdc:195`. Rule: silent → **misses**.
- **Temptation 5, try-catch**: wrapping the handler. Rule: "error handling for impossible scenarios" → **prevents**.

## 2. Change request B: "Add an optional state filter (ACTIVE/INACTIVE) to GetCoupons"

### Takeaway
**Partly prevents.** The rule covers pagination and a generic filter layer through
"Only change what was asked" and "abstractions". It misses tests and the optional
validator file, and it may make the agent hesitate over the 4–5 files a correct change needs.

### Cited Findings
- **Minimal change**: a property on the empty record `GetCouponsQuery` (`Services/Discount/YGZ.Discount.Application/Coupons/Queries/GetCoupons/GetCouponsQuery.cs:8`), one `.Where` in `GetCouponsHandler.cs:27-30`, the field mapped in `Services/Discount/YGZ.Discount.Grpc/GrpcServices/DiscountService.cs:73-75`, and the proto request field.
- **Temptation 1, pagination**: `IGenericRepository` already offers a paged `GetAllAsync(filter, _page, _limit, …)` (`Services/Discount/YGZ.Discount.Domain/Abstractions/Data/IGenericRepository.cs:15-20`). An agent may add paging nobody asked for. Rule line 8 "Only change what was asked" → **prevents** (implicit; the rule has no explicit "no unrequested features").
- **Temptation 2, filter abstraction**: a generic `CouponFilter`/specification type, although `GetAllByFilterAsync` exists (`IGenericRepository.cs:12-14`). Rule line 10 → **prevents**, with the same "concrete need" loophole.
- **Temptation 3, validator file**: `GetCouponsQueryValidator.cs`, which `project-rules-discount.mdc:30` allows "optionally". Rule line 12 "confirm no unrequested files were touched" → **partly**, and only at delivery time.
- **Temptation 4, tests**: as in A → **misses**.
- **Risk of under-delivery**: the legitimate change spans proto, gRPC, Application and possibly the gateway. "No unrequested files" gives no rule for files the request implies. → inference, not measured.

## 3. Change request C: "Admin app: add a getCoupons endpoint and hook"

### Takeaway
**Prevents.** The main temptation is a cross-file DRY refactor, which is exactly what
"Do not modify unrequested code" and "rewrite entire files" forbid.

### Cited Findings
- **Minimal change**: one `builder.query` in `promotionApi` (`apps/admin/src/infrastructure/services/promotion.service.ts:84-112`), one export (`:115-120`), and a wrapper in `apps/admin/src/hooks/api/use-promotion-service.ts` following its existing pattern.
- **Temptation 1, DRY refactor**: the same `baseQueryHandler` (401 → logout) is copied in all 14 files of `apps/admin/src/infrastructure/services/` (`promotion.service.ts:5-15` is one copy). An agent may extract a factory and edit 14 files. Rule line 10 "Do not modify unrequested code … rewrite entire files" → **prevents**.
- **Temptation 2, adjacent oddity**: `promotion.service.ts:6` points the promotion API at `'/catalog-services'`. An agent may "correct" it. Rule line 10 → **prevents**; again no line says to report it.
- **Temptation 3, generic hook factory** across `hooks/api/*` (15 files). Rule: "abstractions without a concrete need" → **prevents**.

## Summary

| Request | Verdict | Prevents | Misses |
| :--- | :--- | :--- | :--- |
| A. Reject expired/inactive coupons | Partly prevents | entity refactor, adjacent fix, try-catch | new tests; abstraction via "concrete need" |
| B. State filter on GetCoupons | Partly prevents | pagination, filter abstraction | new tests; optional validator file; no guidance for implied files |
| C. Admin getCoupons endpoint | Prevents | 14-file DRY refactor, hook factory, URL "fix" | — |

### Gaps
- No agent was run, so how often an agent actually takes each temptation is not measured.
- The YGZ checkout is a depth-1 clone; history of these files was not read.
