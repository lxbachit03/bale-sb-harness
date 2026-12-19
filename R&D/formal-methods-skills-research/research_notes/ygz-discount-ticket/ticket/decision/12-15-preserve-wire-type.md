# Ticket Decision: Preserve the fixed coupon across the wire

- Date: 2026-12-15
- Status: accepted
- Decision-maker or authority: worker proposal and coordinator review for the pilot.
- Source and evidence: [AC1](../ticket.md#acceptance-criteria), [API inventory](../apis.md#api-inventory), [observations](../ticket.md#validation).

## Context

At detached `b144931`, the persisted name FIXED_AMOUNT reaches the
service. The service expects FIXED. The client expects DiscountTypeFixedAmount
while the generated enum member is DiscountTypeFixed.

## Decision

Accept both spellings at each conversion. Leave protobuf fields, numeric
values and the original discount amount and ceiling intact. Limit the
first delivery to the two converters.

## Rationale and Alternatives

Changing a percentage inequality alone cannot restore the type. Renaming
a protobuf member or changing global SmartEnum values expands the scope.

## Consequences and Follow-Up

Verify both aliases, the stored result and the actual decoded message.
Shared converter callers beyond the ticket need separate review before adoption.

## History

2026-12-15. Accepted the two-file handoff for AC1 verification. The cart
criteria remain a separate obligation.
