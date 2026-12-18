---
name: writing-for-agents
description: Author or revise SKILL.md, AGENTS.md, CLAUDE.md and routing instructions. Skip ordinary notes and end-user prose.
---

# Write for selective retrieval

Identify the decision the reader makes before loading a document and the action it should take afterward. Put the trigger and a distinguishing boundary in the short description. Put the procedure, inputs and proof in the body. Avoid repeating rules already loaded by the host.

For a shared skill, use a matching lowercase folder and name, a concise YAML description and relative links. Keep one implementation in .agents/skills. Link to it from the corresponding .claude/skills adapter. Update the [catalog](../../README.md) and the [task index](../../../docs-harness/INDEX.md) for new routes.

Review a matching request and a near miss. For example, asking whether to adopt a plugin belongs to research, while changing a routing rule belongs to improvement. Verify referenced paths and run [harness-check](../harness-check/SKILL.md). Report any behavior that still requires a live host test.

Adapted from Matt Pocock’s writing-for-agents. See [license](LICENSE).
