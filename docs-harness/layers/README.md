# Model add-ons and hooks

At [session start](../INDEX.md#session-retrieval), follow the read list
for your model and host. Apply layers cumulatively and report conflicts.
Only the User changes activation switches.

## Loading procedure

Use the runtime's exact model and effort without asking the User.
Announce each selected add-on's path before reading it. Without a read
list, walk `layer-<N>/` in numeric order. In each layer select the
enabled exact add-on, then check hooks against that layer's
`hooks/README.md` for activation and scope. If the model is unknown,
skip add-ons and still check hooks. Report the gap only if it affects
the task.

## Model-specific file matching

Match `agents/<model-and-effort>.md` in kebab-case, using just the model
ID when effort is unavailable. Exclude `README.md` and
`reasons-and-purposes.md`. The first checkbox under `## Activation`
controls loading. An add-on without a checkbox stays enabled.

For [authoring](layer-1/agents/README.md#adding-a-model-specific-add-on-prompt)
use the existing model guide. Platform rules belong in
[Claude instructions](../claude-instructions/README.md) or
[Antigravity instructions](../agy-instructions/README.md).
