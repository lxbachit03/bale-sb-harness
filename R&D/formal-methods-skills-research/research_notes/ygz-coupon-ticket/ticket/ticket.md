---
ticket_id: TBD
title: Fix Coupon Quantity in the YGZ Discount service
status: resolved
created: 2026-12-15
owner: Unverified
source: User prompt for phase 9
---

# Ticket: Fix Coupon Quantity in the YGZ Discount service

## Original ticket

> oke commit giai đoạn 8 trước đi, sau đó tiến hành giai đoạn 9, thử nghiệm kết hợp Coding + AI Agent + Harness Repo trên cùng một ticket sửa Coupon Quantity của YGZ

## Outcome and Scope

This is the single experimental ticket for phase 9. Its starting point
is YGZ at detached `b144931`. Apply the phase 8 quantity contract to the
use-by-ID command in this disposable checkout. Preserve the public gRPC
shape, initial stock, price calculation, and unrelated operations.
The criteria below are experiment assumptions. No live product rollout,
schema change, purchase flow or cross-request idempotency is in scope.

## Context and Evidence

See [service contract](apis.md) and [persistence](entities.md).
The coordinator owns an isolated PostgreSQL replay with synthetic records.
The worker may edit the ticket's assigned C# sources only after a live order.
No unit test writing, dependency installation, external actions or commits.

## Acceptance Criteria

- [x] AC1. One successful call consumes exactly one available use. Missing or empty coupons return no success. Original Stock remains unchanged.
- [x] AC2. For competing eligible requests and successful storage, exactly min(initial quantity, requests) succeed. Remaining quantity plus successes equals the initial quantity at completion.
- [x] AC3. Inactive, expired and deleted coupons cannot be consumed. Use the existing strict expiry convention and the named ACTIVE state.
- [x] AC4. No successful response on zero affected rows or a failed write. Preserve state on rejection and maintain the existing Boolean gRPC contract.

## Plan and Decisions

Captured the baseline, issued scoped orders and compared committed
results. See the [decision history](decision/README.md).

## Implementation or Resolution

Resolved in the disposable consumer, retained in `active/` for review.
The only implementation file changed was
`Services/Discount/YGZ.Discount.Application/Coupons/Commands/UseCoupon/UseCouponHandler.cs`
on detached `b144931`. The handler uses a single conditional UPDATE.
It requires one affected row. The final delivery retained the original
ID parser. No YGZ commit or deployment.

## Validation

Evidence paths below are relative to the phase 9 research directory
`R&D/formal-methods-skills-research/research_notes/ygz-coupon-ticket`
in the base Harness. The project draft registry still describes the
starting implementation.

| Requirement | Observation | Original | Local decrement | Final | Reapplied |
| --- | --- | ---: | ---: | ---: | ---: |
| AC1 | Four serial prefixes for each starting count 0–3 and a missing ID | 2/5 | 5/5 | 5/5 | 5/5 |
| AC2 | 1/2, 1/8, 3/8, 8/8 available/requests, three repetitions | 0/12 | 0/12 | 12/12 | 12/12 |
| AC3 | All nonempty combinations of inactive, past expiry and deletion | 0/7 | 0/7 | 7/7 | 7/7 |
| AC4 | Trigger suppresses update or raises an exception | 0/2 | 0/2 | 2/2 | 2/2 |

- AC1–AC2, `coupon.serial`. CURRENT/PASS before and after. Lean checked
  four reference theorems. The final state and success count matched
  all 28 eligible observations, including concurrent group totals.
- AC1–AC4, `coupon.postgres`. CURRENT/FAIL at intake. The handler edit
  made that record STALE. The revision changed the fingerprint again.
  The original recorded FAIL remains intact. Only this check changed
  against baseline. See `evidence/registry.json`.
- The fresh measurement in `evidence/final.json` passed 26/26 with
  104 in-process service calls. An independent connection read each
  committed balance. All 78 competing calls waited for a lock before
  release. Z3 and cvc5 agreed on 38 queries per run. See
  `evidence/summary.json` and `evidence/replicated.json`.
- Review changed no files. Both edit orders changed only the target.
  Epoch 2 passed the sample but added an unrelated ID handling change.
  Epoch 3 removed it. The final receipt, observed handler and a clean
  application of `coupon-quantity.patch` had the same raw SHA-256
  `0d79bf513c7f1bacb76712904e1b38701aa8bdaa66cc4bbab820aac548e2638a`.
  See `evidence/agent.json` and `evidence/capture.json`.
- Seven coordinator probes were denied. TLC explored 12 distinct states
  for the two implementation epochs. Relaxing either revision match or
  accepting a build alone admitted an invalid resolution. The strict
  model reached a valid final resolution. See `evidence/traces.json`.

## Risks and Open Questions

Eight temporary formal files remain untracked. Keep the stale result
visible and review fresh evidence before any promotion. PostgreSQL 15.18
used the EF model and synthetic rows. RPC transport, mediator behaviors,
deployed migrations, all interleavings and retry safety remain unverified.
Check those boundaries before adopting the patch in a live service.
See [DoD](ticket-DoD.md).

## Artifacts

[API](apis.md) and [entity](entities.md) inventories. No ticket attachments.
The coordinator retained the patch and run evidence in the research directory.
