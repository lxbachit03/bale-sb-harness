# Ticket Decision: Preserve the existing coupon ID parser

- Date: 2026-12-15
- Status: accepted
- Decision-maker or authority: coordinator review within the experimental ticket.
- Source and evidence: [scope](../ticket.md#outcome-and-scope), [revision comparison](../ticket.md#validation).

## Context

Epoch 2 converted malformed or empty UUID input to a NotFound result.
The original `CouponId.Of(string)` throws for this input. See
`Services/Discount/YGZ.Discount.Domain/Coupon/ValueObjects/CouponId.cs`
at detached `b144931`. The 26 scenarios use valid UUIDs.

## Decision

Return to `CouponId.Of(request.CouponId)` and keep the atomic update.
Request a fresh order and rerun the same observations.

## Rationale and Alternatives

Keeping the new diagnostic would change behavior outside this ticket.
Neither the ACs nor the passing epoch 2 observations authorize that change.

## Consequences and Follow-Up

The final handler preserves the original call by source inspection.
Malformed IDs remain outside the runtime sample. Evaluate any new
invalid-input behavior as a separate product choice.

## History

2026-12-15. Detected after the first delivery. Epoch 3 superseded that
delivery. A clean patch application reproduced the epoch 3 behavior.
