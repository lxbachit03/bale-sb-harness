# Ticket Decision: Preserve request identity and validate payment preparation

- Date: 2026-12-15
- Status: accepted
- Decision-maker or authority: coordinator judgment within the phase 11 trial.
- Source and evidence: [experimental scope](../ticket.md#outcome-and-scope), [criteria](../ticket.md#acceptance-criteria), [measurements](../ticket.md#validation).

## Context

The original regular path generated a new OrderId on each retry. A failed redirect still left an event and a persisted order.

## Decision

Map an optional checkout_id to the regular OrderId. Validate the payment method and redirect before publication. Keep CryptoUUID on the blockchain path.

## Rationale and Alternatives

A new key creates a different operation. Retain GUID generation when callers omit the key. A missing or empty requested coupon must not silently become an undiscounted checkout.

## Consequences and Follow-Up

The client must reuse the key. This does not deduplicate provider-side operations or wait for order durability. Exercise provider idempotency and confirmation before release.

## History

2026-12-15. Worker order 2 supplied four files. Order 3 removed an unrelated new SOLANA-only restriction from the blockchain handler.
