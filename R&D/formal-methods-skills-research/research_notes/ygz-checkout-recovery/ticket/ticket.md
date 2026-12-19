---
ticket_id: TBD
title: Pending checkout and automatic recovery in YGZ
status: resolved
created: 2026-12-15
owner: Unverified
source: User follow-up on the phase 11 trial
---

# Pending checkout and automatic recovery

## Original ticket

> oke commit giai đoạn 11 trước đi, sau đó xử lý 3 vấn đề vừa phát hiện, trả trạng thái Pending cho Checkout, phục hồi giỏ hàng khi tạo đơn thất bại và tự động đối soát các lượt coupon Held

## Outcome and Scope

Extend the isolated YGZ checkout at b144931 with the patches from phases
9 through 11. Preserve the response order ID. Exercise both checkout
commands and avoid real messages, payments or global configuration changes.

## Context and Evidence

The phase 11 host measured six cases of premature Basket success.
The previous adapter required manual redelivery to settle interrupted
claims. See the [API](apis.md) and [persistence](entities.md) inventories.
The coordinator owns persistence, transport, recovery and integration
checks. A worker may only act under a live scoped order.

## Acceptance Criteria

- [x] AC1. Accepted checkout returns Pending and HTTP 202 on both paths. Clients can retrieve their own status and only confirmed outcomes expose payment or order links.
- [x] AC2. A definite order failure restores selected lines once, preserving unrelated or newer items. Confirmation consumes the snapshot once. Unknown outcomes remain pending.
- [x] AC3. Reconcile held coupons on a background schedule after interruption without another client call. Confirm an existing order, resume an unfinished delivery, release after definitive rejection, and retain on uncertainty.
- [x] AC4. Replays, competing claims and restarts cannot duplicate orders, debit, refunds or cart restoration.

## Plan and Decisions

Inspect the baseline, implement and observe recovery, then replay from
a clean clone. See [decisions](decision/README.md).

## Implementation or Resolution

Resolved in the disposable consumer and retained in active/ for review.
The incremental patch covers the Basket API, both handlers, the Marten
journal, two background services, correlated messages with Ordering,
the Discount claims store and both web checkout call sites.

## Validation

Evidence paths below are relative to the base research directory
`R&D/formal-methods-skills-research/research_notes/ygz-checkout-recovery`.

- AC1. Fourteen accepted requests returned Pending with HTTP 202 and
  Location. Another customer saw 404. Eight finished Confirmed, six
  finished Failed. The redirect failure returned 400 before acceptance.
  The web polling helper replayed all 14 terminal results. The complete
  Next.js bundle and a deployed authentication stack were not tested.
- AC2. The six failures restored selected quantities and retained newer
  items. Repeated or contradictory notifications had no further effect.
  Matched durable and cached reads on all 15 scenarios.
- AC3. While the Basket dispatcher was stopped, the Discount worker
  recovered a missing order, recognized a committed legacy order, released
  a rejected hold and kept an uncertain attempt held until connectivity
  returned. The next scheduled attempt confirmed it without a client retry.
- AC4. The last-use race produced one order and one restored cart.
  Replaying each request while pending and after settlement did not repeat
  provider preparation or scheduling. The finite model explored 10 states
  and produced the four expected control failures.
- Registry. `checkout.price` remained CURRENT/PASS. `checkout.pending`
  began CURRENT/FAIL and `checkout.recovery` CURRENT/INCONCLUSIVE.
  Both old records became STALE. The observer results above are new.
  See `evidence/registry.json` and `evidence/summary.json`.

## Risks and Open Questions

Exercise real transport, concurrent writers, credentialed status routes,
provider callbacks and cache outages before release. Preserve uncertain
legacy holds and route them for reconciliation. No deployment is part
of this experiment. See [DoD](ticket-DoD.md).

## Artifacts

[API](apis.md), [entities](entities.md), [decisions](decision/README.md).
The research directory holds the patch and runnable observations.
