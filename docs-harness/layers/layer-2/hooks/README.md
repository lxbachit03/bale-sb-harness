# Hooks

`docs-harness/layers/layer-<N>/hooks/` holds hook files: agent-facing
pre-action gates that may invoke runnable local tooling (PowerShell scripts,
CLIs, helpers) at defined session moments. Their activation and scope
determine which hook guides a session needs.

## Loading

Use the session read list. Without it, inspect `## Activation` in each
hook's Markdown file or folder README in layer order.

1. The first checkbox controls activation. Skip an unchecked hook.
2. For a checked hook, `Scope: claude-code` requires a Claude model on
   the Claude Code CLI or desktop app. Skip the guide when either condition
   is known to be false. Other checked hooks remain in the read list.
   If identity, scope or activation is unclear, read the guide and resolve
   applicability before acting. A read line alone never enables a hook.
3. Only the User toggles a checklist. Conversation cannot override it. The
   change applies at the next load point — session start, post-compaction
   reload, a workspace switch, or when the User reports a toggle mid-session.

A hook's own tool invocations and the session-start retrieval are exempt
from the hook's gate, so a hook cannot deadlock on itself.

## Adding a hook

1. Create `layers/<layer>/hooks/<hook-name>.md`, or
   `layers/<layer>/hooks/<hook-name>/README.md` when the hook ships scripts or
   other files (add the folder to INDEX's Folder Tree), with its `## Activation`
   checklist section first after the title, then its gate rule, script/tool
   selection, verdict handling, and an explicit default for when the invoked
   tooling cannot answer.
2. Exempt the hook's own tool invocations explicitly.
3. Include the hook's verdicts and bypasses in session outcome summaries.

Hooks carry no global resource ID and no TAG; they are routed only through
this folder.

[Layer 2](../README.md)

- [Jev verdict gate](jev-hook.md)
- [Search worker gate](search-worker-gate/README.md)
