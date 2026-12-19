# Ticket Decision: Consume one available use in a conditional update

- Date: 2026-12-15
- Status: accepted
- Decision-maker or authority: worker recommendation and coordinator judgment for the experiment.
- Source and evidence: [AC1–AC4](../ticket.md#acceptance-criteria), [observations](../ticket.md#validation), [storage](../entities.md#entity-and-schema-inventory).

## Context

The original domain operation checked the count without decrementing it.
A decrement on a previously read object still lets competing callers
claim the same use. A successful wrapper can also carry a false result.

## Decision

Use the repository query in `UseCouponHandler.Handle`. Filter on key,
eligibility and positive available quantity. Subtract one in the database
and accept exactly one affected row. Read again only to classify rejection.
Keep the Boolean wire contract. This choice is local to the pilot.

## Rationale and Alternatives

With one available use, the read-modify-write control acknowledged all
eight competitors. The conditional statement acknowledged one and left zero.
The zero-row and database exception controls both returned false after the fix.

## Consequences and Follow-Up

The predicate depends on the provider translating the state by name.
Recheck the actual runtime provider and any SaveChanges hooks before adoption.
An explanatory read can see a later state. It cannot authorize a write.

## History

2026-12-15. Recommended in review, implemented in epoch 2 and retained
in epoch 3. Both revisions ran against PostgreSQL.
