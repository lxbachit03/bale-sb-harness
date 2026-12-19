# Ticket Decision: Expose an asynchronous checkout receipt

- Date: 2026-12-15
- Status: accepted
- Decision-maker or authority: User requested this outcome. The implementation is technical judgment for the local pilot.
- Source and evidence: [requirements](../ticket.md#acceptance-criteria) and [observations](../ticket.md#validation).

## Context

Basket previously returned a final-looking success and redirects before Ordering persisted an order.

## Decision

Both routes accept a durable request with HTTP 202 and Pending. Scope the status lookup to customer, email, tenant and branch. Return redirects only after confirmation. Share polling between the two client flows.

## Rationale and Alternatives

Publication cannot certify the final order. A stable key permits a status read without another payment preparation.

## Consequences and Follow-Up

Verify gateway routing, authorization middleware and real provider idempotency before release.

## History

2026-12-15. Verified in the recovery trial and reapplied on clean YGZ.
