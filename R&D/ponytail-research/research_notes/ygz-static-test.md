# Ponytail (DietrichGebert/ponytail): static test on YGZ-Microservices-Multitenancy, and over-engineering control compared with the Harness

Read 2026-12-05. Ponytail at commit `ebd8654` (unchanged since the 2026-11-23 study). Test
repository at commit `b144931`. This note adds to the study; it does not change
[upstream-verification.md](upstream-verification.md), [upstream-rules.md](upstream-rules.md)
or [harness-fit.md](harness-fit.md).

Short link names:

- **[API]**: <https://api.github.com/repos/DietrichGebert/ponytail>, read with curl on 2026-12-05
- **[SKILL]**: ponytail `skills/ponytail/SKILL.md` at `ebd8654`, <https://github.com/DietrichGebert/ponytail/blob/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10/skills/ponytail/SKILL.md>. The verbatim text is in [upstream-rules.md](upstream-rules.md) lines 14-67. Rule quotes below cite that file's line numbers.
- **[YGZ]**: <https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/>, cloned with `git clone --depth 1` into the session scratch folder on 2026-12-05. `YGZ/<path>:<line>` means that file at that commit.
- **[#075]**: `docs-harness/harness-constraints/1120-work-shape-proof-completion.md` at base-harness-repo HEAD `0a80bbb` (2026-12-05).

Method: static only. I read the files. I started no agent and ran no YGZ or ponytail code. I installed nothing.
Each judgment says what the rule text would push an agent to do. That is inference, not a measured run.

## 1. Did ponytail change since the studied commit?

### Takeaway
No. `main` is still `ebd8654` (2026-11-22). The compare API reports `identical`, 0 commits ahead. The latest release is still v5.3.3.
The rule text and hooks in the earlier notes are still current. Only the counters moved.

### Cited Findings
- **Head commit**: `ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10`, 2026-11-22T02:31:58Z, "fix(hooks): decode stdin across UTF-8 chunk boundaries (#1495)"; `pushed_at` is the same time. — [API] `/commits/main`
- **Compare `ebd8654...main`**: `status: identical`, `ahead_by: 0`, `behind_by: 0`. — [API] `/compare/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10...main`
- **Releases**: v5.3.3 (2026-10-29T03:11:08Z) is still the newest; then v5.3.2, v5.3.1, v5.3.0 (2026-10-16), v5.2.0 (2026-10-13). — [API] `/releases`
- **Counters on 2026-12-05**: 204,954 stars, 11,786 forks, 482 subscribers, `open_issues_count` 374 (issues plus PRs), license MIT, not archived. On 2026-11-23 they were 197,081 stars, 11,124 forks, 456 subscribers. — [API]
- **The "about 200k stars" figure from the 2026-12-05 web-research worker**: consistent with the primary count (204,954). — [API]

### Inferences
- Inference: no commit for 13 days on a repository with this many stars is a pause, not a sign of abandonment. Releases came in bursts before (four in October 2026).

### Gaps
- I did not re-read issues opened after 2026-11-23.

## 2. Does ponytail keep an agent from over-engineering, compared with the Harness's existing rules and skills?

### Takeaway
Ponytail names concrete over-engineering moves and forbids each one. The Harness states the same goal only in general words.
The Harness is stronger in one place: it asks the User before it fills a gap in product intent. Ponytail's default level builds a guess instead.
On YGZ (section 3), ponytail's text blocks the over-build in all three cases. In two of the three, a product decision is still open, and ponytail full would guess it.

### Cited Findings
- **Ponytail, concrete bans**: "No abstraction, wrapper, type conversion, option, config, boilerplate or 'for later' code nobody asked for", "Deletion beats addition", "Keep the structure the codebase already has". — [SKILL] (upstream-rules.md:49)
- **Ponytail, reuse ladder**: skip what nobody asked for; reuse the codebase; then the stdlib; then an installed dependency; "Never add a dependency for a few lines". — [SKILL] (upstream-rules.md:41-46)
- **Ponytail, bug fix rule**: "grep every caller of the function you touch, then fix the root cause once in the shared code". — [SKILL] (upstream-rules.md:52)
- **Ponytail, vague requests**: "A vague request ('build me X') gets the smallest version that does the core job." — [SKILL] (upstream-rules.md:41)
- **Ponytail levels**: lite "Build what was asked. Name the smaller option in one line and let the user pick"; ultra "push back on any part the need does not justify". — [SKILL] (upstream-rules.md:64-66)
- **Harness #075, step 3**: "Make the smallest coherent change; do not choose an undocumented default that expands product policy." This loads in every session. — [#075] lines 35-36
- **Harness #074**: "When intent, authority, recovery or proof is missing, pause the dependent action". — `docs-harness/harness-constraints/1120-session-role-and-judgment.md`, Evidence and judgment
- **Harness `xia` ladder**: reuse local, then built-in, then upstream pattern, then scratch. It runs only for ambiguous, version-sensitive or risky work. — `.agents/skills/xia/SKILL.md:46-55`
- **Harness scope-creep catalog**: `docs/AI_PROBLEMS.md:54-61` describes silent scope creep and over-engineering. It is a consumer document, not part of the session-start reads.
- **Host skills**: `simplify` and `code-review` review a diff after the fact. They do not steer the first draft.

### Inferences
- Inference: for code projects, ponytail adds what the Harness lacks: a named list of banned constructs, and "fix once in shared code and delete the copies". #075 step 3 covers the same goal, but "smallest coherent change" leaves the agent to decide what counts as extra.
- Inference: ponytail full and lite resolve missing intent by building. #074 and #075 resolve it by asking. This is the conflict that harness-fit.md already lists. Section 3 shows it is not rare: it appears in two of three typical YGZ changes.
- Inference: ponytail's test rule fires on "money or security". All three YGZ cases touch money. Under the Harness, #058 then requires the agent to ask before it writes a test, in every case.

### Gaps
- No behavioral measurement. The independent runs in upstream-verification.md (DocSpring, KuldeepB19) are the only measured evidence. They did not use YGZ.

## 3. Static test on YGZ-Microservices-Multitenancy

### Takeaway
YGZ is a .NET 8 microservice e-commerce system with a Next.js front end. It has 2,005 tracked files, 943 of them `.cs`, and six services that use CQRS and MediatR.
I picked three change requests where an agent is likely to over-engineer. Ponytail's rules **prevent** the over-build in case A. They **partly prevent** it in cases B and C: they block the abstraction, but leave a product decision that ponytail full would guess.
YGZ has no anti-over-engineering rule of its own, so ponytail would add a real guard there.

### Cited Findings
Repository facts:

- **Size and stack**: 2,005 tracked files: 943 `.cs`, 292 `.tsx`, 210 `.ts`. Folders: `Services/` (1,044 files), `apps/` (772), `blockchain/` (48), `Gateways/` (13). README: .NET 8, Next.js 14, Solana, Keycloak, multi-tenancy. — [YGZ] `git ls-files` on 2026-12-05; `README.md`
- **YGZ's own agent rules**: `.agent/rules/`, `.agent/workflows/create-new-endpoint.md`, and `.cursor/rules/*.mdc` in each service. A search for "yagni", "over-engineer", "keep it simple", "minimal" and "simplest" in YGZ's `.md` and `.mdc` files finds only the gateway's "Minimal Controllers" rule. — [YGZ] `Gateways/.cursor/project-rules-gateways.mdc:21`
- **Endpoint convention**: each new endpoint gets a Request DTO, a Command or Query, a Handler, an optional FluentValidation Validator and a Controller action. — [YGZ] `.agent/workflows/create-new-endpoint.md`
- **Settings convention**: "Settings classes location: `Infrastructure/Settings/`", bound in `DependencyInjection.cs`. — [YGZ] `Services/Basket/.cursor/rules/project-rules-basket.mdc:293-297`

#### Case A: "Make the USD to VND exchange rate configurable"

- **Code**: the rate is the literal `25000` in two places only: `TotalAmount * 25000` for VNPay and for MoMo. — [YGZ] `Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/CheckoutBasket/CheckoutBasketHandler.cs:364`, `:391` (a search of all `.cs`, `.ts`, `.tsx`, `.json` and `.rs` files on 2026-12-05 found no other hit)
- **Existing pattern**: `services.Configure<VnpaySettings>`, `Configure<MomoSettings>` and `Configure<WebClientSettings>`. — [YGZ] `Services/Basket/YGZ.Basket.Infrastructure/DependencyInjection.cs:28-30`
- **Over-engineering risk**: an `IExchangeRateService` interface, a live FX API client with caching, a per-tenant or per-branch currency, or a `Money` value object across services.
- **Ponytail rules that apply**: ladder step 1, "Skip features, options and flexibility nobody asked for" (upstream-rules.md:41), which rules out the live API and the per-tenant rate. Ladder step 2, "Already in this codebase ... Use it the way the surrounding code does" (:42), points to the Settings pattern. The ban on "abstraction, wrapper ... nobody asked for" (:49) rules out the interface.
- **Judgment: prevents** (all three levels). Full and lite give one settings value and two edited lines. Ultra may also ask whether configurability is needed at all.
- **What ponytail does not decide**: the handler is in the Application layer and the settings classes are in Infrastructure. "Keep the structure the codebase already has: its layers" (:49) forbids crossing the layer, but does not choose between the options. The test rule fires because the code touches money (:55).

#### Case B: "A 100 % PERCENTAGE coupon stored as 1 only takes 1 % off"

- **Code**: the decimal-to-percent conversion `if (discountType == EDiscountType.PERCENTAGE && discountValue > 0 && discountValue < 1) discountValue = discountValue * 100m;` is copied seven times in four handlers, plus one commented-out copy. A stored value of exactly 1 is not converted. — [YGZ] `Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/CheckoutBasket/CheckoutBasketHandler.cs:454`; `.../Commands/CheckoutBasketWithBlockchain/CheckoutBasketWithBlockchainHandler.cs:398`; `.../Queries/GetBasket/GetBasketHandler.cs:202`, `:266`, `:345`; `.../Queries/GetCheckoutBasket/GetCheckoutBasketHandler.cs:318`, `:486` (commented copy at `:420`)
- **Shared code already exists**: `CalculatePrice.CalculateEfficientCart` in BuildingBlocks takes a 0-100 percentage (`subtotalAmount * (discountValue / 100m)`). — [YGZ] `Services/BuildingBlocks/YGZ.BuildingBlocks.Shared/Utils/CalculatePrice.cs:67`, `:93`
- **Another caller with no conversion**: the event-promotion path passes `eventPromotion.DiscountValue` straight into `CalculateEfficientCart`. — [YGZ] `.../Queries/GetCheckoutBasket/GetCheckoutBasketHandler.cs:194-201`
- **The request is an assumption**: I derived it from the code. Whether a stored 1 means 100 % or 1 % is a data decision that YGZ does not document.
- **Over-engineering risk**: an `IDiscountCalculator` with one strategy class per discount type, DI registration, or a new pricing service. **Under-engineering risk**: patching one of the seven copies.
- **Ponytail rules that apply**: "Bug fix: before you edit, grep every caller ... then fix the root cause once in the shared code" (upstream-rules.md:52), "Deletion beats addition" and the abstraction ban (:49), and "List every place your change must reach: callers" (:35). Together they push towards one conversion in `CalculatePrice`, seven deleted copies, and a check of the event path.
- **Judgment: partly prevents.** It blocks the strategy-pattern build and the one-copy patch. It misses the open question (1 = 100 % or 1 %?). Full answers it by building the smallest guess (:41). Lite builds what was asked (:64). Ultra may question the request, but its text pushes back on scope, not on data meaning (:66). The test rule fires (money).

#### Case C: "Each customer may use a coupon only once"

- **Code**: `Coupon.UserId` is the owner of a personal coupon, not a usage record. — [YGZ] `Services/Discount/YGZ.Discount.Domain/Coupon/Coupon.cs:15`
- **Usage is never counted**: `AvailableQuantity` is `init`-only. `UseCoupon()` throws when stock is 0 but never decrements. — [YGZ] `Coupon.cs:25`, `:92-98`. `UseCouponHandler` calls it, then saves. — `Services/Discount/YGZ.Discount.Application/Coupons/Commands/UseCoupon/UseCouponHandler.cs:42-44`
- **No caller uses the coupon**: `UseCouponGrpc` is declared and implemented, and a search of the whole repository found no client call. — [YGZ] `Services/Discount/YGZ.Discount.Grpc/Protos/discount.proto:38`; `.../GrpcServices/DiscountService.cs:141`
- **Checkout only reads the coupon**. It publishes the order event before VNPay or MoMo payment completes. — [YGZ] `CheckoutBasketHandler.cs:261-311`, `:353`
- **Over-engineering risk**: a generic coupon rules engine (`ICouponRule`, max uses per user, minimum order value), configurable policies, a redemption aggregate with an outbox or saga, or a Redis distributed lock.
- **Ponytail rules that apply**: ladder step 1 (:41) limits the build to the one rule asked for. The abstraction and config ban (:49) rules out the rules engine. "Check what your change could break ... That is scope" (:35) should lead the agent to find the no-op `UseCoupon()` and the missing caller.
- **Judgment: partly prevents.** It blocks the rules engine. It leaves two product decisions: when a use counts (at checkout, or after payment), and whether a cancelled order gives the use back. It also leaves an unstated edge case: two checkouts at the same time. Full builds the smallest version (:41) and so guesses the counting point. The only edge-case rule is "Between options of equal size, take the one that is correct on edge cases" (:54). "Keep the structure the codebase already has" (:49) keeps YGZ's full CQRS ceremony for any new endpoint, so ponytail does not shrink that part.

Independent results that match cases B and C:

- **KuldeepB19**: about 44 % less code with no loss of correctness, but weaker on jobs with unstated edge cases, and worse from lite to full to ultra. — issue [#236](https://github.com/DietrichGebert/ponytail/issues/236) (read 2026-11-23, see upstream-verification.md §3)
- **DocSpring**: completeness 2.1 vs 2.4; both ponytail runs missed a sign-up path. — <https://docspring.com/blog/posts/ponytail-vs-agents-md/> (2026-11-13)

### Inferences
- Inference: all three over-builds are blocked by rule text that the Harness does not have in concrete form. This supports borrowing the ban list and the shared-code bug-fix rule.
- Inference: the open decisions in cases B and C are exactly what #074 and #075 step 3 require the agent to ask about. A borrowed rule must replace ponytail's "smallest version" sentence with "ask". Section 3 now shows this matters in typical YGZ work, not only in theory.
- Inference: ultra does not close the gap. Its text questions the size of the request, not missing edge cases or data meaning. KuldeepB19 measured that higher levels lose robustness.
- Inference: the three cases suit the pilot that the report proposes. Each has a known over-build, a known complete answer, and a hidden check: case A, two call sites; case B, seven copies plus the event path; case C, the no-op `UseCoupon()`.

### Gaps
- Static reading only. No agent ran with or without ponytail on these cases, so the judgments predict behavior; they do not measure it.
- I did not trace how Ordering consumes the checkout event, or where payment confirmation lands. A complete design for case C needs that trace.
- I did not check YGZ's database data. The real format of stored PERCENTAGE values (case B) is unknown.
- I read only the Basket, Discount and BuildingBlocks code that the three cases touch, not the whole repository.
