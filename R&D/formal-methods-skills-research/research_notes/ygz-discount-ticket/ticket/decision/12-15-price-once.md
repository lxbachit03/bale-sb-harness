# Ticket Decision: Normalize coupon values once in the cart

- Date: 2026-12-15
- Status: accepted
- Decision-maker or authority: worker implementation and coordinator review within the experiment.
- Source and evidence: [AC2–AC4](../ticket.md#acceptance-criteria), [comparisons](../ticket.md#validation), [enum names](../entities.md#enum-definitions).

## Context

The wire repair preserved both coupon kinds on every sampled input.
All four cart paths still returned the same amounts as the original.
The SmartEnum members share numeric value zero. The seven repeated
percentage guards also excluded the boundary value one.

## Decision

Use the coupon promotion name and canonical discount names in
`CalculatePrice.CalculateEfficientCart`. Normalize percentage inputs in
(0, 1] there. Use the computed type and value for both displays.
Eliminate repeated normalization and the duplicate preview calculation.
Keep existing cap and line distribution arithmetic.

## Rationale and Alternatives

Changing just the inequality made a fixed coupon of one consume all
200 units. The separate per-unit calculator has a different contract.
Changing global enum identities would affect unrelated paths.

## Consequences and Follow-Up

The experiment assumes a mixed percentage convention. Confirm it at
the source before deployment. Inspect other users of the shared
converters and exercise event pricing independently before extending scope.
The selected line fixtures have exact decimal allocations.

## History

2026-12-15. Accepted after pricing order 3, comparison with the reference
and byte-identical reapplication in a clean clone.
