# Agent Skills (addyosmani/agent-skills): static test on YGZ-Microservices-Multitenancy

Read 2026-12-05. Target at `57d90c8` (v0.6.19). Test repository [YGZ@b144931](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/tree/b144931bfda55938676845ccfbb282b18b298a9c) (cloned with `--depth 1` into the scratch folder; 2,005 tracked files, 943 `.cs`, 292 `.tsx`, 210 `.ts`). Static only: no agent started, no YGZ or target code run, nothing installed. YGZ paths below are relative to that commit; target short names as in `over_engineering.md`.

## 0. Facts about YGZ that decide the outcome

### Takeaway
YGZ is a .NET Clean Architecture + CQRS (MediatR) microservice solution with Next.js apps. Its agent conventions live in `.cursor/rules/*.mdc` (26 files), not in `CLAUDE.md` or `AGENTS.md`. It has **no test project**.

### Cited Findings
- **No test project**: `git ls-files | grep -i test` finds only runtime test endpoints (`Services/Identity/YGZ.Identity.Api/Controllers/TestController.cs`) and a TSX file; no `*.Tests` project, one solution `YGZ.CA.Microservices.sln`.
- **No `CLAUDE.md` or `AGENTS.md`**; 26 `.cursor/rules/*.mdc` files, for example `Services/Basket/.cursor/rules/project-rules-basket.mdc`.
- **Mandated CQRS file layout**: "Each command/query should be in its own folder containing: `{Command/Query}Name.cs`, `{Command/Query}NameHandler.cs`, and optionally `{Command/Query}NameValidator.cs`". — `Services/Basket/.cursor/rules/project-rules-basket.mdc:30`
- **Mandated log format**: "All log messages must follow a structured format"; handlers use `:::[Handler Error]:::`. — `Services/.cursor/rules/logging.mdc:19,263`

## 1. CR1: "Add an endpoint to remove one item from the basket"

### Takeaway
**Partly prevents.** Rule 0/0.5 and the red flags argue against the likely extras (new repository method on both repository implementations, feature flag, domain event, validator). But `/build` step 3 demands a failing test first, and YGZ has no test project, so the skill pushes toward creating one. That is the largest unrequested addition in this change.

### Cited Findings
- **Existing pattern to copy**: `DeleteBasket` is a two-file command (`DeleteBasketCommand.cs:6`, `DeleteBasketCommandHandler.cs:28-46`) and a 7-line controller action (`Services/Basket/YGZ.Basket.Api/Controllers/BasketController.cs:135-142`).
- **Minimal path exists**: `IBasketRepository` already has `GetBasketAsync` and `StoreBasketAsync` (`Services/Basket/YGZ.Basket.Application/Abstractions/Data/IBasketRepository.cs:10-11`); `ShoppingCart` has `AddCartItem` but no remove method (`Services/Basket/YGZ.Basket.Domain/ShoppingCart/ShoppingCart.cs:73`). Minimal change: one domain method, one command + handler folder, one controller action, using get-then-store.
- **Over-engineering trap**: a new `RemoveItemAsync` on `IBasketRepository` must be implemented twice, in `BasketRepository` and the decorator `CachedBasketRepository` (`Services/Basket/YGZ.Basket.Infrastructure/Persistence/Repositories/CachedBasketRepository.cs:11-22`).
- **Target text that helps**: "Am I building for hypothetical future requirements"; "Creating new utility files for one-time operations" as a red flag. — [incremental:99,234](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/incremental-implementation/SKILL.md)
- **Target text that adds work**: "Write a failing test for the expected behavior (RED)" — [build.md:21](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/build.md); "Rule 3: Feature Flags for Incomplete Features" — [incremental:147](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/incremental-implementation/SKILL.md).

### Inferences
- Inference: the YGZ convention itself requires the command/handler folder, so those files are not over-engineering; the target does not distinguish convention-required files from extra ones.
- Inference: with Harness #058 active, the TDD step would need the User's test authority first.

### Gaps
- Whether an agent would create `YGZ.Basket.Tests` or ask first is not determined statically.

## 2. CR2: "Reject a request whose X-TenantId header does not match the user's tenant_id claim"

### Takeaway
**Partly prevents.** Scope discipline and "NOTICED BUT NOT TOUCHING" cover the many adjacent temptations well, and `/build auto` stops for sign-off on auth changes. The minimal change is about five lines. Nothing in the target separates "harden this check" from "add a tenant-resolution layer", and the TDD trigger again asks for a test project.

### Cited Findings
- **Current check only tests presence**: `TenantHeaderRequirementHandler` fails when the header is empty, nothing more. — `Services/BuildingBlocks/YGZ.BuildingBlocks.Shared/Authorization/TenantHeaderRequirementHandler.cs:41-47`
- **Header wins over claim**: `var tenantId = tenantIdFromHeader ?? tenantIdFromUser;` — `Services/BuildingBlocks/YGZ.BuildingBlocks.Shared/Implementations/HttpContext/TenantHttpContext.cs:40`
- **Adjacent temptations**: `ETenantState` gives `UNKNOWN`, `ACTIVE`, `INACTIVE`, `MAINTENANCE` the same value `0` (`Services/BuildingBlocks/YGZ.BuildingBlocks.Shared/Enums/ETenantState.cs:9-12`); the doc comment says `X-Tenant-Id` while the constant is `X-TenantId` (`TenantHeaderRequirementHandler.cs:8,13`); the header constant is duplicated in two classes (`TenantHeaderRequirementHandler.cs:13`, `TenantHttpContext.cs:11`); the policy is registered once (`Services/BuildingBlocks/YGZ.BuildingBlocks.Shared/Extensions/KeycloakIdentityServerExtension.cs:46`).
- **Target text that helps**: "If you notice something worth improving outside your task scope, note it — don't fix it". — [incremental:126](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/incremental-implementation/SKILL.md)
- **Target stop rule**: "auth/permission changes ... get explicit sign-off". — [build.md:40](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/build.md)

### Inferences
- Inference: likely over-engineering here is an `ITenantResolver` strategy chain, a tenant cache that calls Catalog to check `ACTIVE`, or an options class for the header name. Rule 0's "Generic EventBus ... for one notification" example matches this shape, so the text should catch it.
- Inference: the `ETenantState` bug is real; reporting it without fixing it is the correct outcome, and the target's pattern produces exactly that.

### Gaps
- The security-and-hardening skill may push extra hardening; it was not read in full.

## 3. CR3: "`/code-simplify` on `StoreBasketItemHandler`"

### Takeaway
**Partly prevents, with a real miss risk.** The 145-line handler matches the command's "long function → split" and "duplicated logic → shared functions" triggers. The repeated log calls are mandated by YGZ's `logging.mdc`. The command reads only `CLAUDE.md` for conventions, and YGZ has none. The skill's principles ("follow project conventions", "scope to what changed") would stop an agent that reads neighbours; an agent that follows the command checklist may extract a shared logging helper across services.

### Cited Findings
- **Handler size**: 145 lines; `Handle` spans lines 40-144 with three numbered phases. — `Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/StoreBasketItem/StoreBasketItemHandler.cs:40-144`
- **Log pattern spread**: 163 occurrences of `:::[Handler Error]:::` across 62 files under `Services/` (scratch `grep`, 2026-12-05), 3 in this handler.
- **Real oddity a simplifier would touch**: `productName: $"{modelVO.Name} {modelVO.Name} {modelVO.Name}"` — `StoreBasketItemHandler.cs:116`. Changing it changes behaviour, so the skill's Principle 1 forbids it in a simplification pass.
- **Command checklist**: "Read CLAUDE.md and study project conventions"; "Duplicated logic → shared functions". — [code-simplify.md:10,18](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/code-simplify.md)
- **Skill counterweights**: "Simplification that breaks project consistency is not simplification — it's churn"; "Unscoped simplification creates noise in diffs". — [simplification:59,103](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/code-simplification/SKILL.md)
- **Verification requires tests**: "All existing tests pass without modification". YGZ has none, so the gate is vacuous. — [simplification:323](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/code-simplification/SKILL.md)

### Inferences
- Inference: the best outcome under the skill is a small in-file cleanup plus a note about line 116; the worst is a cross-service logging abstraction. Which one happens depends on whether the agent reads `.cursor/rules`.

### Gaps
- Actual agent behaviour not run (static evaluation by User choice).

## 4. Summary

| Change request | Verdict | Main reason |
| :--- | :--- | :--- |
| CR1 remove basket item | Partly prevents | Scope rules good; TDD step pushes a new test project into a test-less repo |
| CR2 tenant header vs claim | Partly prevents | "Noticed but not touching" fits; no rule against a new resolver layer specifically; TDD again |
| CR3 `/code-simplify` handler | Partly prevents | Skill says follow conventions; command checklist invites extraction and reads only `CLAUDE.md` |
