---
ticket_id: TBD
title: Fix Coupon Discount across YGZ Discount and Basket
status: resolved
created: 2026-12-15
owner: Unverified
source: User prompt for phase 10
---

# Ticket: Fix Coupon Discount across YGZ Discount and Basket

## Original ticket

> oke commit giai đoạn 9 trước đi, sau đó tiến hành giai đoạn 10, thử nghiệm kết hợp Coding + AI Agent + Harness Repo trên ticket sửa Coupon Discount của YGZ tương tự như Coupon Quantity

## Outcome and Scope

One experimental ticket on detached YGZ `b144931`. Use the phase 8 typed
contract as a research hypothesis. It does not establish production policy.
Eligible coupons only. Values range from 0 to 100 in hundredths.
Fixed amounts do not exceed the selected subtotal. Positive ceilings cap
the monetary discount. Use no rounding. Keep the protobuf schema, legacy
mapping aliases, coupon quantity, payment and unrelated pricing code intact.

## Context and Evidence

See [API](apis.md) and [entities](entities.md). The coordinator owns the
runtime and formal comparison. The worker follows one live order at a
time. No unit tests, dependency installs, external services or commits.

## Acceptance Criteria

- [x] AC1. Preserve PERCENTAGE and FIXED_AMOUNT, the original value and the cap through storage, lookup, protobuf and client decoding.
- [x] AC2. Normalize percentages in (0, 1] to points by multiplying by 100. Above 1 use points directly. Keep fixed values unchanged. Both queries must display the correct type and value.
- [x] AC3. Apply a percentage to the subtotal or deduct a fixed amount once per cart. Apply a positive cap once. Match the reference discount and total on both queries and both checkout calculation paths.
- [x] AC4. With multiple selected lines and quantities, preserve the same cart result. Line discounts and line totals must reconcile with the cart on the exact allocation fixtures.

## Plan and Decisions

After review, the coordinator authorized wire conversion and basket
pricing in two separate orders. See [decision history](decision/README.md).

## Implementation or Resolution

Resolved on the experimental branchless checkout. Retain the ticket
in `active/` for review. The delivery applies to detached `b144931`.
Two converters now accept current and legacy spellings. One shared
cart function normalizes percentages and distinguishes coupon kinds
by name. Two queries and two checkout handlers use the resulting
calculation. The final patch changes seven C# files and no schema.
No User action is needed for the experiment. See [DoD](ticket-DoD.md).

## Validation

The evidence below is in `R&D/formal-methods-skills-research/research_notes/ygz-discount-ticket`
in the base Harness. The experimental criteria were fixed before implementation.

| Claim | Original | Inequality only | Wire only | Final | Clean clone |
| --- | ---: | ---: | ---: | ---: | ---: |
| AC1 · lookup, wire, decode | 64/128 | 64/128 | 128/128 | 128/128 | 128/128 |
| AC2 · normalized values and display | 56/128 | 64/128 | 96/128 | 128/128 | 128/128 |
| AC3 · discount and total on four paths | 68/128 | 76/128 | 68/128 | 128/128 | 128/128 |
| AC4 · exact split line amounts | 34/64 | 38/64 | 34/64 | 64/64 | 64/64 |
| Complete scenarios | 56/128 | 64/128 | 68/128 | 128/128 | 128/128 |

- `discount.reference` remained CURRENT/PASS. Rocq checked the algorithm
  against the independent piecewise policy, its conditional bounds and a
  concrete boundary. Compiled extracted OCaml supplied the reference.
  See `evidence/rocq.json`. Z3 and cvc5 agreed on 256 queries per variant.
- AC1, `discount.wire`. CURRENT/FAIL became STALE after the two converter
  edits. PostgreSQL 15.18, the source EF model, the real lookup handler,
  in-process gRPC method and a protobuf byte round trip produced the inputs.
  The legacy aliases were exercised. See `evidence/wire.json`.
- AC2–AC4, `discount.cart`. CURRENT/FAIL became STALE via the wire
  prerequisite. A new comparison after the pricing edit identified
  five changed inputs even though the snapshot remained STALE.
  `evidence/registry.json` retains the original verdicts. The 14 project
  files are a local draft. No evidence was promoted at the old commit.
- `evidence/scores.json` covers two types, eight values from 0 to 100,
  two subtotals, two cap settings and two basket shapes. Both query
  handlers and two checkout calculation methods ran for each row.
  The final `coupon-discount.patch` reapplied with identical file bytes.
  The new build reproduced every observation in `evidence/final.json`.
- `evidence/agent.json` records three receipts. Review changed no file.
  The receiver rejected nine invalid coordinator probes. The permission
  model agreed. `evidence/handoff.json` retains the bounded TLC check,
  four counterexamples for weakened rules and one valid reuse trace.

## Risks and Open Questions

Confirm mixed input units, fixed amounts above subtotal and currency
rounding before adoption. Run full transport, shared event callers and
payment integration separately. The observer uses synthetic identities,
basket and catalog data. No real orders, payments or User policy
decisions were made. Review and track the actual project evidence
against the approved code before sharing it.

## Artifacts

[API](apis.md) and [entity](entities.md) inventories. No attachments.
The patch, replay sources and observations live in the research directory.
