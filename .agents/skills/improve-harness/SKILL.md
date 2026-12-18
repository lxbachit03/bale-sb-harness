---
name: improve-harness
description: Implement a requested change to reusable BaleSBH rules, routing, skills or checks. Skip read-only critiques and personal note edits.
---

# Improve the harness

1. Identify the observed gap and expected outcome. Check current changes in the owning repo. For a failure, use [bale-review](../bale-review/SKILL.md) to reproduce it with synthetic input.
2. Change the smallest owner. Put selection rules in the task index, durable boundaries in harness-constraints, detailed procedures in skills, and executable behavior in the relevant code. Preserve existing user edits. Use [writing-for-agents](../writing-for-agents/SKILL.md) for guidance changes.
3. Exercise the original example and a neighboring case that should remain unchanged. Apply the [validation rules](../../../docs-harness/harness-constraints/README.md#validation). Check relative paths and both hosts for skill changes.
4. Report before and after, limitations and rollback. For a verified reusable improvement use the [record outline](../../../docs-harness/templates/README.md#improvement) with public evidence only. Keep commits and pushes separate unless requested.
