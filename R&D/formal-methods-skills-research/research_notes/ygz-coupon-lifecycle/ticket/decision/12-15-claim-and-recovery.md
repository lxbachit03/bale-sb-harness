# Ticket Decision: Separate durable reservation from order confirmation

- Date: 2026-12-15
- Status: accepted
- Decision-maker or authority: coordinator judgment within the phase 11 trial.
- Source and evidence: [experimental scope](../ticket.md#outcome-and-scope), [criteria](../ticket.md#acceptance-criteria), [measurements](../ticket.md#validation).

## Context

Both original patches priced correctly. Neither connected a discounted order to consumption. Debiting on every delivery lost a use on a rejected write and on duplicate delivery.

## Decision

Under an order key, persist a pending receipt and perform the conditional use in one Discount transaction. Serialize completion on that receipt. Check for a committed order before creating it. Confirm a matching success and release only after a definite rejection. Keep uncertain outcomes pending until redelivery.

## Rationale and Alternatives

The two stores have independent transactions. Restoring a use after an uncertain commit can oversell. A matching redelivery must not charge again. Reject a conflicting request with the same key.

## Consequences and Follow-Up

The trial host binds both operations. Validate authenticated ownership, canonical intent, stale-hold recovery, provider callbacks and a durable message transport before product adoption. No production migration is supplied.

## History

2026-12-15. The coordinator implemented the local adapter and repeated the scenario matrix in a clean consumer clone.
