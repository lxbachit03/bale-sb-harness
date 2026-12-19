---
ticket_id: TBD
title: Coupon lifecycle through Basket, Discount and Ordering
status: resolved
created: 2026-12-15
owner: Unverified
source: Phase 11 User prompt
---

# Coupon lifecycle through Basket, Discount and Ordering

## Original ticket

> oke tiến hành giai đoạn 11 theo kế hoạch trên đi, kết hợp cả 2 bản vá Coupon Quantity và Coupon Discount để kiểm chứng toàn bộ vòng đời Coupon xuyên suốt Basket, Discount và Ordering của YGZ

## Outcome and Scope

Exercise both existing patches together at detached b144931. Use the phase 10
typed convention (1 is 100% for PERCENTAGE, fixed once per cart, positive
cap). No rounding or fixed amounts above subtotal. The experiment rechecks
eligibility when claiming a use. Preview is read-only. A committed order with
a coupon owns exactly one use. A failed attempt with no committed order must
not lose one. Retry the same logical checkout with a stable key. Treat a
missing acknowledgment as uncertain until reconciled. Do not authorize
production policy, real money, network calls or external side effects.

## Context and Evidence

See [API](apis.md) and [entities](entities.md). The coordinator owns data,
formal replay, ticket and registry. The worker acts only under a live order.
Do not write unit tests, install dependencies, commit or stage changes.

## Acceptance Criteria

- [x] AC1. Check the quoted amount, event, persisted order and one consumed use for a valid checkout.
- [x] AC2. For two eligible checkouts contending for one remaining use, exactly one discounted order can commit.
- [x] AC3. A rejected checkout or failed order write leaves no discounted order or lost use.
- [x] AC4. Retrying one logical request cannot debit twice or create two orders.
- [x] AC5. Redelivery of a checkout event has at most one durable effect, including after acknowledgment loss.
- [x] AC6. Expiry after preview or after lookup prevents a new discounted order at the claim point.
- [x] AC7. Reconcile multi-line fixed and capped discounts between Basket, event and Ordering.
- [x] AC8. Discount unavailability cannot create an unsupported successful order.
- [x] AC9. Identify stale and unaffected evidence after source changes.
- [x] AC10. The receiver rejects a stale worker submission and accepts a current scoped result.

## Plan and Decisions

Read the [decision history](decision/README.md). The approved experiment
combined the two prior patches, captured a failing baseline, compared a
direct-debit control and exercised a coordinated local delivery path.

## Implementation or Resolution

Resolved for experimental verification only. Kept in active/ for review.
The incremental patch edits four Basket files and adds a Discount
reservation component. The trial host connects it to the real Ordering
consumer. The default service deployment does not activate this bridge.
Client-visible completion remains an open product gap below.

## Validation

Evidence paths refer to `R&D/formal-methods-skills-research/research_notes/ygz-coupon-lifecycle`
in the base Harness. The reported grid concerns durable effects in two
PostgreSQL databases. Basket acknowledgment was measured separately.

| Mode | Matched | Orders stored | Net uses consumed |
| --- | ---: | ---: | ---: |
| Combined patches | 3/22 | 24 | 0 |
| Direct debit | 13/22 | 19 | 25 |
| Coordinated delivery | 22/22 | 16 | 16 |

- AC1 and AC7. The persisted line and order totals matched the selected
  reference prices. Fixed, percentage, fraction, cap, COD, a synthetic
  redirect and the blockchain command ran. Rocq checked the phase 8
  algorithm. Compiled OCaml supplied expected amounts. Z3 and cvc5
  agreed on 66 queries per mode.
- AC2. Three groups of two distinct customers each waited on database
  locks before release. Each group yielded one stored order for one use
  in the coordinated variant. The combined patches stored two per group.
- AC3. Redirect rejection published nothing after the Basket change.
  Injected PostgreSQL order rejection restored one held use. The direct
  control lost it.
- AC4 and AC5. Retried before and after delivery, conflicting customer,
  sequential and concurrent duplicates, interruption before order insert
  and acknowledgment loss after commit. Confirmed one order, one use and
  one scheduling call per logical key. Replay requires the same key.
- AC6 and AC8. Expiry at checkout or before claim and injected lookup
  or claim timeout produced no stored order or net debit. Claim timeout
  was injected at the delivery adapter. The Basket command can still
  report acceptance before the later failure.
- AC9. `lifecycle.price` remained CURRENT/PASS. Basket changed
  `lifecycle.publication` and its downstream `lifecycle.delivery`.
  Replacing the command-only adapter with actual DTO mapping made
  `lifecycle.debit` stale too. The historical verdicts remain intact.
  The 12 consumer draft files were left untracked. See `evidence/registry.json`.
- AC10. The fresh worker changed none of 2,588 files during review.
  Checked both handoffs, including the requested scope correction.
  The receiver denied all nine negative coordinator probes. See
  `evidence/agent.json` and `evidence/summary.json`.

TLC checked two keys with one and two uses, five weakened controls
and a positive recovery trace. Lean checked conservation for finite
histories and non-repetition of an established reservation. These are
model results. The actual traces are `evidence/combined.json`,
`evidence/direct.json` and `evidence/coordinated.json`.

## Risks and Open Questions

In six coordinated scenarios Basket accepted more distinct requests than
Ordering persisted. They were three last-use races, order rejection,
late expiry and claim timeout. Treat the API response as pending until a
durable outcome is known. Defer cart deletion or restore failed checkouts.
The pilot did not test a live queue, HTTP, payment settlement, deployment
migrations, unattended retry, arbitrary rounding or cross-process outages.
See [DoD](ticket-DoD.md).

## Artifacts

[API](apis.md), [entities](entities.md) and [decisions](decision/README.md).
No ticket attachments. Research retains the incremental patch and replay.
