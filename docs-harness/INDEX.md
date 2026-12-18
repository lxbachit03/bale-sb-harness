# BaleSBH task index

## Session entry

Identify the requested outcome and whether it is a preview. Use the known route directly. For unclear intent run `python -X utf8 -B "harness-vault/09 - System/bale.py" route "request"` with a sanitized description. Clarify conflicting actions before execution. Reuse loaded guidance until the task or workspace changes.

## Routing

| Request | Read next | Evidence |
| --- | --- | --- |
| Personal lookup, capture, journal, review | [Vault instructions](../harness-vault/AGENTS.md) | Relevant source or verified destination |
| Business, development, finance, cloud | [Operations](harness-constraints/operations.md), then selected domain instructions and index | Plan, missing inputs and verified results |
| Git, tools, integrations | [Constraints](harness-constraints/README.md) | Scope and affected repositories |
| Structure or CLI changes | [Validation](harness-constraints/validation.md) | [Harness check](../.agents/skills/harness-check/SKILL.md) and applicable tests |
| Disputed result | [Failure review](../.agents/skills/bale-review/SKILL.md) | Reproducible case |
| Evaluate a candidate tool | [Research](../.agents/skills/rnd/SKILL.md) | Fit verdict and [public research](../R&D/README.md) when requested |
| Improve shared behavior | [Improve harness](../.agents/skills/improve-harness/SKILL.md) | [Change record](../harness-improvements/README.md) and rollback |
| Edit agent instructions | [Writing for agents](../.agents/skills/writing-for-agents/SKILL.md) | Match and near miss |
| Rewrite a prompt | [Prompt leverage](../.agents/skills/prompt-leverage/SKILL.md) | Revised prompt only |

## Reference

[Documentation map](README.md) · [Templates](templates/README.md) · [Persona](PERSONA.md) · [Glossary](UBIQUITOUS-LANGUAGES.md) · [Shared skills](../.agents/README.md) · [Claude skills](../.claude/skills/)

Use the glossary for aliases. Apply the persona to conversation only. If the private submodule is missing, use the [clone guide](../README.md) before Vault-dependent tasks.
