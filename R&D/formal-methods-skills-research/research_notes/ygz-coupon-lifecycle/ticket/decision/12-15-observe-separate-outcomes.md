# Ticket Decision: Distinguish Basket acknowledgment from a committed order

- Date: 2026-12-15
- Status: accepted
- Decision-maker or authority: coordinator judgment within the phase 11 trial.
- Source and evidence: [experimental scope](../ticket.md#outcome-and-scope), [criteria](../ticket.md#acceptance-criteria), [measurements](../ticket.md#validation).

## Context

The Basket command publishes and requests deletion of selected items before Ordering confirms the result.

## Decision

Measure the Basket response, event, committed rows, remaining uses and schedules independently. Report a separate gap wherever success is returned for a checkout without a corresponding stored order.

## Rationale and Alternatives

A successful publish alone is insufficient to prove durable completion. The experimental state verdict cannot certify the client response.

## Consequences and Follow-Up

Propose a pending checkout status and confirmation-driven basket cleanup, with a recovery path for rejected deliveries. Client semantics remain a separate product decision.

## History

2026-12-15. Recorded both outcomes in the ticket and the machine-readable comparison.
