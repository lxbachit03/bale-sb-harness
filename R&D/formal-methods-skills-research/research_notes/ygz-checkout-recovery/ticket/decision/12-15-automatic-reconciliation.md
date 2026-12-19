# Ticket Decision: Recover held uses separately from Basket delivery

- Date: 2026-12-15
- Status: accepted
- Decision-maker or authority: User requested this outcome. The implementation is technical judgment for the local pilot.
- Source and evidence: [requirements](../ticket.md#acceptance-criteria) and [observations](../ticket.md#validation).

## Context

An interrupted claim stayed held until a manual delivery arrived.

## Decision

Retain the checkout payload with each new hold. A periodic Discount worker leases due rows, checks for an order and resumes delivery only when needed. Release only on a definite rejection. The Basket worker retries pending documents until it gets a correlated result.

## Rationale and Alternatives

A timeout alone cannot authorize a refund. A stored order may have lost its acknowledgment. An older receipt without replay data can be confirmed from a matching order.

## Consequences and Follow-Up

Alert on old unresolved records. For missing legacy payload and no authoritative outcome, preserve the hold and investigate before release.

## History

2026-12-15. Verified in the recovery trial and reapplied on clean YGZ.
