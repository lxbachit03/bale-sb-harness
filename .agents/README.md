# Shared agent skills

- [harness-check](skills/harness-check/SKILL.md) validates public structure and documentation links offline.
- [bale-review](skills/bale-review/SKILL.md) reproduces a disputed result with synthetic input.
- [rnd](skills/rnd/SKILL.md) evaluates an external tool before adoption.
- [improve-harness](skills/improve-harness/SKILL.md) implements an approved behavior change.
- [matt-wayfinder](skills/matt-wayfinder/SKILL.md) charts a large effort as decision tickets.
- [matt-retro](skills/matt-retro/SKILL.md) reviews coding sessions and writes a Harness handoff.
- [writing-for-agents](skills/writing-for-agents/SKILL.md) edits agent-facing instructions.
- [prompt-leverage](skills/prompt-leverage/SKILL.md) refines prompts without executing them.

The four additions adapt base-harness-repo revision `f7d0232`. They use BaleSBH paths and local checks. Preserve the upstream notice alongside writing-for-agents. Goal interviews use the host's goal-griller skill when available.

Maintain one implementation here. Claude adapters point to it. Keep reusable instructions separate from model settings and private examples.
