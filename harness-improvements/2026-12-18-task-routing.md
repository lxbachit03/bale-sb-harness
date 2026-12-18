# Route documentation by task

**Problem.** Multiple entry points repeated operational instructions and referred to deleted guides.

**Decision.** Use one task index for shared navigation. Keep the direct lookup shortcut. Claude and Codex share the same constraints and tests. Separate exploratory work from verified changes.

**Verification.** Run the [structure check](../.agents/skills/harness-check/SKILL.md) without Vault access, then run the [integration checks](../docs-harness/README.md) with initialized submodules.

**Rollback.** Restore the previous entry points and constraint directory together. No Vault migration is needed for this documentation change.
