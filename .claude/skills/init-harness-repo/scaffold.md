# Scaffold contents

The [generator](scripts/scaffold.py) reads each path heading and its
Markdown fence below. See [the workflow](SKILL.md) for the interview,
conflict choices and verification. Paths start at the repository root.

| Placeholder | Value |
| --- | --- |
| `{{HARNESS_DIR}}` | answer 1, e.g. `docs-harness` |
| `{{ORCHESTRATOR}}` | answer 2, e.g. `BALE` |
| `{{HARNESS_GOAL}}` | answer 3, as the User worded it |
| `{{ROUTING_FILE}}` | answer 4, e.g. `INDEX.md` |
| `{{HARNESS_URL}}` | answer 1 encoded for a Markdown link destination, preserving directory separators |
| `{{ROUTING_URL}}` | answer 4 encoded for a Markdown link destination |
| `{{TO_ROOT}}` | relative path from `{{HARNESS_DIR}}` back to the root: `..` for one segment, `../..` for two |

Write each file's content exactly as shown inside its fence, without the fence
lines.

## `AGENTS.md`

```markdown
# Agent Instructions

Harness repo: [`{{HARNESS_DIR}}/`]({{HARNESS_URL}}/{{ROUTING_URL}}). Whenever
the User says "harness repo", they mean this folder.

Harness goal: {{HARNESS_GOAL}}

Orchestrator: {{ORCHESTRATOR}}. When the User addresses {{ORCHESTRATOR}}, the
main agent of the current session coordinates other main agents for the task.

## Session start

1. Read [{{ROUTING_FILE}}]({{HARNESS_URL}}/{{ROUTING_URL}}) before any other
   repository documentation.
2. Select enabled shared instructions and exact model add-ons per
   [layers/README.md]({{HARNESS_URL}}/layers/README.md).
3. Apply every enabled constraint in
   [harness-constraints/]({{HARNESS_URL}}/harness-constraints/README.md) for
   the whole session.

## Mindsets

- **Top-Down** (default): start from the routing file and load a routed
  resource only when the User's intent needs it, to save tokens.
- **Bottom-Up**: when Top-Down routing cannot answer, search files directly
  and accept the extra tokens for better retrieval. Use it only when you judge
  it necessary.

## Working rules

- **Clarify:** when the User's intent is unclear, ask the questions needed for
  a fitting result, one at a time (Meta-Prompting). When several options fit,
  recommend one, explain each option, and offer a free-text answer.
- **Status check:** when the User asks about the harness repo's status, read
  its state: the routing file, its folder tree against the routes, enabled
  layers, the toggle state of each constraint, and the status of each
  improvement record. Report drift with a proposed fix.
- **Templates first:** before creating a `.md` file in the harness repo, look
  for a matching template in
  [templates/]({{HARNESS_URL}}/templates/README.md). If none exists, ask the
  User whether you should create one, and offer a free-text input for a custom
  template.
- **Improvements:** when the User asks to improve the harness repo or invokes
  an `improve-harness` skill, record the change in
  [harness-improvements/]({{HARNESS_URL}}/harness-improvements/README.md).
```

## `CLAUDE.md`

Imports `AGENTS.md` for hosts that load only `CLAUDE.md`, so `AGENTS.md`
stays the single source.

```markdown
@AGENTS.md
```

## `{{HARNESS_DIR}}/{{ROUTING_FILE}}`

```markdown
# Harness Routing

Top-Down entry point of the harness repo. Back to [AGENTS.md]({{TO_ROOT}}/AGENTS.md).
Read this file first; open a routed resource only when the current intent
needs it.

## Maintenance

When you create, rename, or remove a file under a routed folder, update that
folder's Resources list here in the same task. Then verify that every link in
this file resolves and that each folder README still links back here.

## harness-improvements/

Purpose: audit trail of every improvement to the harness repo.

Read when: the User asks to improve the harness repo or invokes an
`improve-harness` skill.

Skip when: the task does not change the harness repo.

Resources:

- [harness-improvements/README.md](harness-improvements/README.md)

## layers/

Purpose: layered instructions loaded before the agent takes a task or checks
the harness repo's status.

Read when: every session start and every status check.

Skip when: never. Apply shared toggles and exact model selection before
loading instruction bodies.

Resources:

- [layers/README.md](layers/README.md)
- [layers/layer-1/README.md](layers/layer-1/README.md)
- [layers/layer-1/agents/README.md](layers/layer-1/agents/README.md)

## harness-constraints/

Purpose: constraints the agent follows for the whole session.

Read when: every session start and every status check.

Skip when: never; the toggle on each constraint decides whether it applies.

Resources:

- [harness-constraints/README.md](harness-constraints/README.md)

## templates/

Purpose: templates used before creating a `.md` file in the harness repo.

Read when: creating a new file in the harness repo.

Skip when: no file is being created.

Resources:

- [templates/README.md](templates/README.md)
```

## `{{HARNESS_DIR}}/harness-improvements/README.md`

```markdown
# Harness Improvements

Back to [{{ROUTING_FILE}}](../{{ROUTING_URL}}).

Purpose: audit trail of every improvement to the harness repo.

Trigger: the User asks to improve the harness repo or invokes an
`improve-harness` skill.

Rules:

- Record each improvement in one file here named
  `MMDD-short-kebab-description.md`, created before the change is made.
- Use the matching template from `../templates/` when one exists; otherwise
  follow the templates-first rule in AGENTS.md.
- Each record states the objective, purpose, files changed, proof, and result.
  Continue the same improvement in its existing record.
- Add each record to the `harness-improvements/` Resources list in
  `../{{ROUTING_FILE}}`.
```

## `{{HARNESS_DIR}}/layers/README.md`

```markdown
# Layers

Back to [{{ROUTING_FILE}}](../{{ROUTING_URL}}).

Purpose: layered instructions that the agent loads into context before it
takes a task from the User and when the User asks for the harness repo's
status. The User defines the instructions; this README holds the rules.

## Structure

- `layer-<N>/` folders are stages, loaded in ascending order (`layer-1`,
  `layer-2`, ...). A later layer may refine an earlier one; report any conflict
  between them to the User.
- Put shared instructions directly in a layer and model add-ons in its
  flat `agents/` folder. Keep `README.md` and `reasons-and-purposes.md`
  for documentation. Neither is an instruction.

## Toggle

For a shared instruction put the toggle immediately under the title.
For a model add-on put it under `## Activation`:

    - [x] Enabled: <one-line summary of the instruction>

- `[x]`: load and apply the instruction.
- `[ ]`: skip the instruction.
- Only the User changes a toggle. Agents read its current state at each load
  point and leave the line as it is.

## Loading

At session start, and again when the User asks for the harness repo's status:

1. Walk `layer-<N>/` in numeric order. In each layer apply enabled shared
   instructions, even when the runtime model is unknown.
2. Use the runtime's exact model ID and effort in kebab-case, for example
   `gemini-3.8-flash-high`. Use the ID alone only when effort is unavailable.
   If the model is unknown, skip model add-ons.
3. Compare filenames first. Only consider `agents/<exact-id>.md`.
   Skip absent matches without guessing a family, another effort or a
   shorter ID. Never inspect other models' instructions.
4. Check the first checkbox under the matching file's heading that starts
   with `## Activation`, including `## Activation (User-controlled)`.
   Skip an unchecked add-on. As in Base, a legacy add-on with
   no activation checkbox stays enabled. Announce each selected path
   before loading its body. Selection needs no confirmation.

## Adding an instruction

Use a matching template from `../templates/` when available. Give each
instruction its toggle and a link back to its folder README. List it in
that README and in the `layers/` Resources of [{{ROUTING_FILE}}](../{{ROUTING_URL}}).
```

## `{{HARNESS_DIR}}/layers/layer-1/README.md`

```markdown
# Layer 1

Back to [layers/README.md](../README.md) and
[{{ROUTING_FILE}}](../../{{ROUTING_URL}}).

Put shared instructions here and [model add-ons](agents/README.md) in
`agents/`. Follow the loading and toggle rules in the layers guide.
```

## `{{HARNESS_DIR}}/layers/layer-1/agents/README.md`

```markdown
# Model add-ons

Back to [Layer 1](../README.md), [selection rules](../../README.md)
and [{{ROUTING_FILE}}](../../../{{ROUTING_URL}}).

The User defines the add-ons. Keep one Markdown file per exact runtime
identifier, with no provider subfolders. For example, `gemini-3.8-flash-high.md`
targets that effort only. Include this switch after the title:

    ## Activation

    - [x] Enabled: <purpose>

Link back to this README. Add a link here and in the routing file.
Leave switch changes to the User.
```

## `{{HARNESS_DIR}}/harness-constraints/README.md`

```markdown
# Harness Constraints

Back to [{{ROUTING_FILE}}](../{{ROUTING_URL}}).

Purpose: constraints on the harness repo that the agent must follow for the
whole session.

## Toggle

Every constraint file starts, right below its title, with one checklist line
that works as the User's on/off switch:

    - [x] Enabled: <one-line summary of the constraint>

- `[x]`: the constraint applies for the rest of the session.
- `[ ]`: the constraint is dormant.
- Only the User changes a toggle. Agents read its current state at session
  start, at each status check, and when the User reports a change; they leave
  the line as it is.

## Rules

- One constraint per `.md` file in this folder; this README is documentation,
  not a constraint.
- If an enabled constraint conflicts with the User's request, pause and ask
  the User before acting.
- Add each constraint file to the `harness-constraints/` Resources list in
  `../{{ROUTING_FILE}}`, starting from a template in `../templates/` when one
  exists.
```

## `{{HARNESS_DIR}}/templates/README.md`

```markdown
# Templates

Back to [{{ROUTING_FILE}}](../{{ROUTING_URL}}).

Purpose: templates the agent uses before creating a `.md` file in the
harness repo.

## Templates first

Before creating a file in the harness repo:

1. Look here for a template that matches the file's kind.
2. If one exists, start from it.
3. If none exists, ask the User whether you should create a template first.
   Offer the options (create a suggested template, create the file without a
   template) and a free-text input for the User's own template.

Templates hold placeholders, not facts. Add each new template to the
`templates/` Resources list in `../{{ROUTING_FILE}}`.
```
