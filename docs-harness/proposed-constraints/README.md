# Proposed Constraints

Draft constraints that wait for the User's approval. They are not rules: no session
reads this folder at start, and no agent applies a file here. Until the User approves a
draft, the rule it describes stays where it was before (for example the host memory).

## Lifecycle

- A draft uses the [constraint template](../templates/constraint.md) with
  `STATUS: proposed`, and its INDEX entry sits under "Proposed, not applied".
- On the User's approval: move the file to
  [project-constraints/](../project-constraints/README.md) (or
  [harness-constraints/](../harness-constraints/README.md)), set `STATUS: active`, move
  its INDEX entry with it, and keep its ID, creation date and file name.
- On rejection: delete the file and its INDEX entry, and say so in the record that
  proposed it.
- Only the User approves or rejects a draft; an agent proposes, through
  `improve-harness` with its record.

[Harness index](../INDEX.md)
