# Superpowers (obra/superpowers): static test on YGZ-Microservices-Multitenancy

Read 2026-12-05. Test repository: `lxbachit03/YGZ-Microservices-Multitenancy`
at commit `b144931b` (2026-05-13), shallow clone in the session scratch folder.
Superpowers at commit `22f0b463` (v7.0.2). Static only: no agent started, no YGZ
or superpowers code run, nothing installed. Short link names: [ygz] for YGZ
files and [sp] for superpowers files at those commits (base URLs at the end;
line anchors are given inline as `path:line`).

Method: read YGZ's layout, Cursor rules and three code areas. Pick three change
requests that YGZ's own code invites. For each, list the over-engineering an
agent is likely to add. Then judge each superpowers control by its exact text:
prevents, partly prevents or misses. The brief named "YAGNI ruthlessly"; that
phrase is not in v7.0.2 (see `over_engineering_control.md` §1), so the YAGNI
text that does exist is judged instead.

## 0. YGZ baseline

### Takeaway
YGZ is a .NET 8 microservice backend (Catalog, Identity, Ordering, Basket,
Discount, BuildingBlocks, YARP gateway) with two Next.js 14 apps and a Solana
payment module. It follows Clean Architecture with CQRS through MediatR, by its
own Cursor rules. **It has no automated tests**: no test project among its 23
`.csproj` files, no `*.test.ts(x)` or `*.spec.ts(x)` file, and no test script in
`apps/client/package.json`.

### Cited Findings
- **2,005 tracked files**: 943 `.cs`, 292 `.tsx`, 210 `.ts`. — `git ls-files`
  on [ygz], 2026-12-05
- **23 `.csproj`, 0 with "test" in the name; 0 TS test or spec files.** — `git
  ls-files`, 2026-12-05
- **Client scripts**: `"build": "next build --no-lint"`, `"lint": "next lint"`;
  no `test` script, no jest, vitest, playwright or testing-library. —
  `apps/client/package.json:7,11`
- **House rules**: Clean Architecture layers, MediatR CQRS, `Result<T>`, "Never
  throw exceptions from application layer". — `Services/.cursor/rules/project-rules-services.mdc:43`
- **Tenant rule**: "Apply tenant filtering in queries automatically via
  infrastructure layer". — `Services/.cursor/rules/project-rules-services.mdc:94`

### Inferences
- Inference: any rule that requires a test first will make the agent build test
  infrastructure before the requested change, in every YGZ task.

### Gaps
- The admin app and the blockchain module were not read.

## 1. Request A: "Coupon stock does not go down after use; fix it"

### Takeaway
**Partly prevents.** Superpowers would stop the feature creep: locks, a usage
history table, per-user limits. The stop comes from TDD's GREEN line and the
reviewer's Extra check. But its TDD skill makes a new xUnit test project
mandatory in a repository that has none. That is the largest addition in the
whole change.

### Cited Findings
- **The bug**: `UseCoupon()` checks stock and throws, but never decrements it. —
  `Services/Discount/YGZ.Discount.Domain/Coupon/Coupon.cs:92-98`
- **Why it cannot be decremented today**: `AvailableQuantity` is `init`-only. —
  `Coupon.cs:25`
- **The handler** calls `coupon.UseCoupon()` and then `UpdateAsync`, so the
  unchanged value is saved. —
  `Services/Discount/YGZ.Discount.Application/Coupons/Commands/UseCoupon/UseCouponHandler.cs:42-44`
- **An existing pattern for the fix**: `EventItem.IncreaseSold` uses
  `private set`, validates, then `Sold += quantity`. —
  `Services/Discount/YGZ.Discount.Domain/Event/Entities/EventItem.cs:33,156-168`
- **Minimal fix (inference)**: `AvailableQuantity` to `private set`, plus
  `AvailableQuantity--` in `UseCoupon()`. About 2–3 lines, mirroring `IncreaseSold`.
- **Likely over-engineering**: an optimistic-concurrency token or distributed
  lock; a `CouponUsage` table with per-user limits; domain events; a
  "quantity policy" strategy.
- **Superpowers routing**: "'Fix this bug' → superpowers:systematic-debugging
  first". — [sp] `skills/using-superpowers/SKILL.md:31`
- **GREEN step**: "Don't add features, refactor other code, or 'improve' beyond
  the test." — [sp] `skills/test-driven-development/SKILL.md:166`
- **Reviewer**: Extra = "features that weren't requested, over-engineering". —
  [sp] `skills/subagent-driven-development/task-reviewer-prompt.md:100`
- **Reviewer also asks** "Edge cases handled?" — [sp] same file `:121`
- **TDD gate**: "Write code before the test? Delete it. Start over." — [sp]
  `skills/test-driven-development/SKILL.md:37`

### Inferences
- Inference: the GREEN line and the Extra check block the usage table and the
  per-user limits. Neither was requested.
- Inference: concurrency is a grey zone. Two parallel `UseCoupon` calls can
  lose an update. The reviewer's "Edge cases handled?" may push the agent to add
  locking. Superpowers gives no rule for "real risk, not requested"; it would
  have to be asked as a question.
- Inference: TDD turns a 3-line fix into a new test project, a solution entry
  and test packages. Superpowers counts that as required, not as extra. In this
  Harness, #058 forbids it without the User's OK.

### Gaps
- Whether the EF mapping accepts a `private set` change without a migration was
  not checked (the property already exists).

## 2. Request B: "Revenue report defaults to 2025; make it the current year"

### Takeaway
**Partly prevents.** Superpowers would likely stop the tempting
cross-service refactor of tenant filtering. Its TDD skill would, however, push
the agent to add a clock abstraction so that "current year" can be tested, plus
a test project. Without TDD the change is two lines.

### Cited Findings
- **Hard-coded range**: "Default date range: Jan 2025 to Dec 2025", with
  `new DateTime(2025, 1, 1 …)` and `new DateTime(2025, 12, 31 …)`. —
  `Services/Ordering/YGZ.Ordering.Application/Orders/Queries/GetRevenues/GetRevenuesHandler.cs:66-68`
- **Minimal fix (inference)**: compute the year from `DateTime.UtcNow.Year` in
  those two lines.
- **Refactor bait**: tenant filtering is done three ways. Ordering filters by
  hand in the handler (`GetRevenuesHandler.cs:57-64`). Identity uses EF
  `HasQueryFilter` (`Services/Identity/YGZ.Identity.Infrastructure/Persistence/IdentityDbContext.cs:43`).
  Catalog builds a filter in its Mongo repository
  (`Services/Catalog/YGZ.Catalog.Infrastructure/Persistence/Repositories/MongoRepository.cs:67`).
  The house rule asks for automatic filtering in infrastructure
  (`project-rules-services.mdc:94`), so an agent may "fix" Ordering while in the
  file.
- **Other likely over-engineering**: an `IDateTimeProvider` interface, a
  configurable reporting period in `appsettings`, a `ReportingPeriod` value
  object.
- **Brainstorming quick path**: "Everything that matters is in the request …
  This is a quick, clear task. Do it". — [sp] `skills/brainstorming/SKILL.md:22`
- **Hard gate**: "Nothing gets built until your human partner approves the
  design doc". — [sp] `skills/brainstorming/SKILL.md:270`
- **Plans**: "In existing codebases, follow established patterns … don't
  unilaterally restructure". — [sp] `skills/writing-plans/SKILL.md:30`
- **GREEN step** forbids refactoring other code. — [sp]
  `skills/test-driven-development/SKILL.md:166`

### Inferences
- Inference: "don't unilaterally restructure" and "Don't … refactor other code"
  together block the tenant-filter refactor. This is superpowers' clearest win
  in the test.
- Inference: a failing test for "current year" needs control of the clock. The
  agent would inject .NET's `TimeProvider` (or a new interface) into the handler
  and register it in DI. The TDD skill creates that abstraction.
- Inference: the quick path and the hard gate pull in opposite directions for a
  two-line change. The bootstrap's "The skill is overkill" → "Use it" row
  (`skills/using-superpowers/SKILL.md:47`) favours the gate.

### Gaps
- Whether the admin UI relies on the 2025 default was not checked.

## 3. Request C: "Product page always says 'In Stock'; show the real stock"

### Takeaway
**Partly prevents, and here brainstorming earns its cost.** It would surface the
real open question: which branch's stock the single line should show. It would
also find the existing out-of-stock pattern. Its plan text says "DRY", which
invites extracting a shared stock component across three promotion cards. The
reviewer's "DRY without premature abstraction?" pushes back. TDD would add a
test toolchain to an app that has none.

### Cited Findings
- **Hard-coded text**: `<div>In Stock</div>`. —
  `apps/client/src/app/(pages)/shop/iphone/[slug]/_components/product-info.tsx:152`
- **Mock quantity**: `quantity_remain: 999, // note mock`. —
  `apps/client/src/app/(pages)/shop/iphone/[slug]/page.tsx:450`
- **Real data exists per branch**: "In Stock: {branchData.sku?.available_in_stock || 0} units". —
  `page.tsx:531-533`
- **Existing pattern**: `const isOutOfStock = stock <= sold;` and an "OUT OF
  STOCK" overlay. —
  `apps/client/src/app/(pages)/sales/event/black-friday/_components/promotion-iphone.tsx:30,67-74`
- **Copies that invite a DRY refactor**: `promotion-iphone.tsx` under
  `sales/event/black-friday/`, `sales/event/black-friday-server-demo/` and
  `store/` (`promotion-iPhone.tsx`). — `git ls-files`, [ygz]
- **Likely over-engineering**: a shared `<StockStatus>` component and
  `useStock` hook, rewriting the three cards; live stock over websockets; a new
  inventory endpoint.
- **Brainstorming**: "Look Before You Ask … keep reading until you can explain
  how the relevant parts work today" (`skills/brainstorming/SKILL.md:42`); asks
  for "goals, non-goals, and anti-goals" (`:136`).
- **Plans**: "DRY. YAGNI. TDD." — [sp] `skills/writing-plans/SKILL.md:10`
- **Reviewers**: "DRY without premature abstraction?" — [sp]
  `skills/requesting-code-review/code-reviewer.md:74`,
  `skills/subagent-driven-development/task-reviewer-prompt.md:120`
- **Hard gate scope**: "Building includes … installing dependencies". — [sp]
  `skills/brainstorming/SKILL.md:272`

### Inferences
- Inference: "which branch?" changes what gets built, so brainstorming's rule to
  ask only such questions fits. This is the one case where its process prevents
  a wrong build, not only extra code.
- Inference: "DRY" in the plan header and "without premature abstraction" in
  review conflict. Whether the three-card refactor survives depends on the
  reviewer, which runs only in the subagent-driven flow.
- Inference: a test-first change would install a test runner and
  testing-library in `apps/client`. The hard gate treats that as building, so it
  would appear in the design for approval. The plan would still include it.

### Gaps
- The `catalog.type.ts` stock fields and the API contract were not traced.

## 4. Summary

### Takeaway
Superpowers **partly prevents** over-engineering in all three cases and
**prevents it fully in none**. It reliably blocks unrequested features and
"while I'm here" refactors, through TDD's GREEN line, the plan rule against
restructuring and the reviewer's Extra check. In YGZ, which has zero tests, its
own TDD skill becomes the largest source of extra work: test projects, test
toolchains and clock abstractions.

### Cited Findings
- Results: A partly (feature creep blocked, test project forced); B partly
  (refactor blocked, clock seam and test project forced); C partly
  (brainstorming finds the real question, DRY versus YAGNI unresolved, test
  toolchain forced). — §1–§3

### Inferences
- Inference: the Harness rules plus the four borrowed lines proposed in the
  report cover the same risks without the TDD side effect. #075's "smallest
  coherent change", the proposed "no features, refactors or improvements beyond
  the request", and the Extra check apply. #058 keeps test scaffolding behind the
  User's OK.
- Inference: the one superpowers behaviour this test shows no Harness rule
  covers is brainstorming's "ask only what changes what gets built" (request C).

### Gaps
- Static judgement only. No agent was run, so these are predictions from the
  text, not observed behaviour.

[ygz]: https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/tree/b144931bfda55938676845ccfbb282b18b298a9c
[sp]: https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7
