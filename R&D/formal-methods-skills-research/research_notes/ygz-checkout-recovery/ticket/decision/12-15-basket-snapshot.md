# Ticket Decision: Restore only the submitted quantities

- Date: 2026-12-15
- Status: accepted
- Decision-maker or authority: User requested this outcome. The implementation is technical judgment for the local pilot.
- Source and evidence: [requirements](../ticket.md#acceptance-criteria) and [observations](../ticket.md#validation).

## Context

Removing every selected line at publication can lose the basket on failure. Replacing a whole cart can destroy later edits.

## Decision

In one Marten transaction, reload source lines, match submitted SKUs and quantities and park them in a checkout document. On failure restore once into the latest cart, merging quantities into an existing SKU. On success drop the saved lines. Invalidate the cache.

## Rationale and Alternatives

Version checks and a terminal-state guard prevent repeated restoration. A missing cart is recreated from the saved lines only.

## Consequences and Follow-Up

Test production Redis failures, pricing changes and simultaneous cart writes under load.

## History

2026-12-15. Verified in the recovery trial and reapplied on clean YGZ.
