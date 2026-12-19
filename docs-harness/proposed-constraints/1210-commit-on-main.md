# Constraint Resource

ID: #143_CONSTRAINTS_1210
TAG: [CONSTRAINTS]
PRIORITY: [MEDIUM]
TITLE: Commit on main; branch or open a pull request only when the User asks
CREATED: 2026-12-10
STATUS: proposed
REFERENCES:
- docs-harness/harness-constraints/0822-user-authority-operation-gate.md
- docs-harness/UBIQUITOUS-LANGUAGES.md
- harness-improvements/1210-move-memory-rules-into-harness.md

## Constraint

When the User asks to commit in this repository, commit on the current `main`. Cut a
branch or open a pull request only when the User asks for one. Push only when the User
asks to push.

## Applies To

All agent sessions in this repository on every host, including delegated workers, and
host defaults that branch before a commit. Clones under `mock-sources/` follow their own
repository's rules and are never pushed.

## Rationale

The User's rule since 2026-11-25. That day an agent branched before committing #107,
following its host's default; the User asked why it was not on `main`, fast-forwarded
`main` and deleted the branch. The history is direct commits on `main`.

## Enforcement

1. On "commit": check the branch is `main`, stage only the task's files, and commit
   there. If the working tree holds other unrelated changes, name them and leave them
   unstaged.
2. A request to commit grants no push and no branch; a push or pull request needs its
   own request ([task authority](../harness-constraints/0822-user-authority-operation-gate.md)).

## Validation

- A "commit" request produces a commit on `main` and no new branch.
- No push follows a commit unless the User asked for it.
