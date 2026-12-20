# Agent Instructions

<!-- HARNESS:BEGIN -->
At every session start, including worker sessions, read
[docs-harness/INDEX.md](docs-harness/INDEX.md) and run every step of its
Session retrieval before the first tool call or answer for the task, whatever
the request's size: a one-line question or a read-only lookup runs them too.
If INDEX cannot be read, report the gap and pause task work.

When importing or merging Base Harness content into an existing domain Harness,
preserve that repository's purpose, boundaries, routing and BALE contract. Read
its current `AGENTS.md`, `README.md`, INDEX and contract before merging shared
content, then verify those identity surfaces still describe that domain. Replace
them only when the User explicitly directs it and the new identity is clear.
<!-- HARNESS:END -->

## Repeated User requests

When the User asks for the same action a second time in a session, ask whether
to add it as a rule in this file. After a yes, write the rule with
`improve-harness`; after a no, the question for that action is closed. A
delegated worker reports the repeat to its coordinator instead of asking.

## Length of this file

When this file is longer than 50 lines, ask whether to move its rules into
`docs-harness/project-constraints/`. After a yes, add each rule there as a
constraint and cut this file to the harness block; after a no, the question is
closed.
