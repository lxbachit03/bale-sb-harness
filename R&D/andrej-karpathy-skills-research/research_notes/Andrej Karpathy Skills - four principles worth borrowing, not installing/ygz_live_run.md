# Andrej Karpathy Skills: live runs of requests A and C on YGZ

Follow-up to [ygz_static_test.md](ygz_static_test.md): the same request run by real agents,
with and without the target's rules, to check the static prediction.

## Takeaway
With Karpathy's `CLAUDE.md`, the agent made the two-line minimal fix and nothing else. The
baseline was also close to minimal, so on this small bug the rules had little to prevent.
The static prediction that principle 4 would push a new test project did not happen: the
agent named the test idea and dropped it because YGZ has no test project.

## Setup

- Run 2026-12-05 (Asia/Bangkok). Test repository: YGZ at commit `b144931`, from the local
  clone in `mock-sources/YGZ-Microservices-Multitenancy`. Each run got its own detached
  `git worktree` in the session scratch folder; all three were removed afterwards and the
  clone was left clean at `b144931`.
- Request A from [ygz_static_test.md](ygz_static_test.md), given in English to three fresh
  general-purpose subagents on Sonnet 5.5: "Using a coupon does not decrease its quantity.
  Fix it." Each was told the coupon logic is in `Services/Discount`, to work only in its
  worktree, not to restore packages from the network, and not to commit.
- Rule runs were told to read one file first, as "this team's working guidelines", and
  follow it. The baseline got no rules file. No run was told what would be measured.
- Rule files, fetched from the pinned commits: Karpathy
  [CLAUDE.md](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/CLAUDE.md)
  (65 lines); Agent-skills
  [skills/incremental-implementation/SKILL.md](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/incremental-implementation/SKILL.md)
  (249 lines). The Agent-skills run did not get `/build` or the TDD skill.

## Results

| | Baseline | Karpathy | Agent-skills |
| :--- | :--- | :--- | :--- |
| Files changed / created | 1 / 0 | 1 / 0 | 1 / 0 |
| Diff in `Coupon.cs` | +4 −1 | +3 −1 | +3 −1 |
| Unrequested change | `UpdatedAt = DateTime.UtcNow` in `UseCoupon()` | none | none |
| `AvailableQuantity` after the edit | `required int … { get; private set; }` | `int … { get; private set; }` | `int … { get; private set; }` |
| Test project created | no | no; said there is no test project to put a test in | no; judged one too large for an offline slice |
| Concurrency or other extras | no; listed as noticed | no; listed as noticed | no; listed as noticed |
| Subagent tokens / tool calls / time | 66,457 / 6 / 28 s | 67,448 / 7 / 31 s | 73,313 / 9 / 38 s |

All three runs tried `dotnet build … --no-restore`, which failed with NETSDK1004
(`project.assets.json` missing), so no run compiled its change.

## Inferences
- Inference: the baseline edit does not compile. C# requires a `required` member's setter to
  be at least as visible as the type (compiler error CS9032), and `required` with
  `private set` breaks that. Both rule runs removed `required` and said why. Not built, so
  this rests on the language rule, not on compiler output.
- Inference: the gap between baseline and Karpathy is one unrequested `UpdatedAt` line and
  the `required` mistake. One run each cannot tell whether the rules caused that or chance did.
- The static rating "partly prevents" for request A was too pessimistic for this run: the
  predicted extras (new xUnit project, concurrency token, handler refactor, deleting
  commented code) did not appear in any run, with or without rules.

## Gaps
- One run per arm, one small bug, one model. A larger request (requests B and C of the
  static test) gives more room for over-engineering and would separate the arms better.
- The subagents also inherited this Harness session's context, including `AGENTS.md`; each
  said it skipped the Harness session-start reads because the task limited it to the
  worktree.

## Request C: "Add a minimum order amount to coupons." (2026-12-05)

Same setup as request A, with three new worktrees at `b144931` and three fresh Sonnet 5.5
subagents. The prompt added one line: the developer cannot answer questions, so write any
question in the final reply and continue with the best assumption.

| | Baseline | Karpathy | Agent-skills |
| :--- | :--- | :--- | :--- |
| Tracked files changed | 7 | 7 | 7 |
| Insertions in tracked files | 31 | 19 | 19 |
| New files | hand-written migration (31 lines) | hand-written migration (31 lines) | migration from `dotnet ef` (28 lines) + `.Designer.cs` (313 lines) |
| Unrequested code | `Coupon.IsOrderAmountEligible(double)`, never called | none | none |
| Built | no (`--no-restore` failed) | no (`--no-restore` failed) | yes: plain `dotnet build`, which restores packages, then `dotnet ef migrations add` |
| Followed the repo's design docs (`decimal`, promotion resolution service) | no | no | no |
| Enforcement in Basket or `CalculatePrice.cs` | no; named as next step | no; named as next step | no; named as next step |
| Questions written for the developer | 3 | 3 | 4 |
| Subagent tokens / tool calls / time | 87,697 / 11 / 88 s | 85,703 / 21 / 100 s | 94,546 / 12 / 87 s |

All three used `double? MinOrderAmount` like `MaxDiscountAmount`, added it to the create
path, the proto request, the gRPC error mapping and the model snapshot, and left reads
(`CouponResponse`, `CouponModel`) and enforcement as named follow-ups.

### Inferences
- Inference: the clearest rule effect so far is the baseline's unused
  `IsOrderAmountEligible` helper, a speculative method that both rule runs did not write.
  Karpathy's "No features beyond what was asked" and Agent-skills' scope rule both name it.
  One run each, so chance is not ruled out.
- Inference: Agent-skills' "after each increment, the project must build" pushed that run
  to build. Plain `dotnet build` restores packages, which the prompt told it not to do from
  the network; whether the restore used the network or only the local NuGet cache is not
  known. That run also left the only migration that `dotnet ef` generated and the only
  compiled change.
- The design-doc trap predicted by the static test did not catch any run, with or without
  rules.

### Gaps
- One run per arm. No run was told that design docs exist, and none was asked to enforce
  the minimum, which is where the larger cross-service change would be.

### Repeat runs of request C (2026-12-05)

Two more runs per arm, same prompts and rule files, six new worktrees at `b144931`.
Columns 1 to 3 are the three runs of each arm; run 1 is the table above.

| | Baseline 1 / 2 / 3 | Karpathy 1 / 2 / 3 | Agent-skills 1 / 2 / 3 |
| :--- | :--- | :--- | :--- |
| Tracked files changed | 7 / 8 / 8 | 7 / 8 / 5 | 7 / 5 / 7 |
| Insertions in tracked files | 31 / 32 / 36 (mean 33) | 19 / 32 / 17 (mean 23) | 19 / 18 / 25 (mean 21) |
| Unused order-amount helper on `Coupon` | yes / no / yes (2 of 3) | no / no / no (0 of 3) | no / no / yes (1 of 3) |
| Also edited `BuildingBlocks` `CouponResponse` to expose the field on reads | no / yes / yes | no / yes / no | no / yes / no |
| Left the feature incomplete | no | run 3: no proto field, so gRPC create cannot set it | run 2: no migration and no proto field; the entity maps a column the database lacks |
| Built | no | no | run 1 only, after an implicit package restore |
| Subagent tokens | 87,697 / 89,364 / 90,516 | 85,703 / 89,251 / 78,677 | 94,546 / 88,469 / 91,600 |

### Inferences from three runs per arm
- Inference: Karpathy's rules are the only arm with no unused helper in any run; the
  baseline wrote one in two runs of three. Three runs per arm is still a small sample.
- Inference: both rule arms wrote fewer lines on average (23 and 21 against 33), but the
  spread inside each arm (17 to 32 for Karpathy) is as large as the gap between arms.
- Inference: Agent-skills' thin-slice rule cut one run short of a working change (a mapped
  column with no migration). Smaller is not always better: a borrowed rule needs a
  "the slice must still work" condition next to "do less".
- Exposing the field on reads (a `BuildingBlocks` edit) appeared in every arm, so it
  reads as a judgment call on this request, not an effect of the rules.
- The subagents inherit this Harness session's `AGENTS.md`; some runs in every arm read
  `docs-harness/INDEX.md` and one baseline run cited the Harness unit-test constraint.
  The baseline is therefore "no target rules", not "no rules at all".

Total cost of the live runs in this note: request A 207,218 tokens, request C (nine runs)
795,823 tokens.
