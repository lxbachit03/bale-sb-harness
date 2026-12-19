# Claude Instructions

Instructions written for working with Claude. A session that runs a Claude model or
a Claude platform reads this file, every Markdown file directly in this folder and
`mods/README.md` at session start, after the layers step and before task work.
`mods/README.md` routes each mod's own file; research-subagents.md routes the step
files in `search-worker/`. `harness_check.py --session` prints this list.

A session counts as Claude when its resolved model ID contains `claude`, or its host
is a Claude platform: Claude Code (CLI, desktop app, IDE extension), claude.ai, or the
Claude Agent SDK. Any other session skips this folder. Reload it after a workspace
switch or a User-reported change.

These instructions change how to work with Claude. They do not change task authority
or the session role ([#009](../harness-constraints/0822-user-authority-operation-gate.md),
[#074](../harness-constraints/1120-session-role-and-judgment.md)).

## Adding an instruction

One topic per file, a lowercase-kebab-case name, as short as the topic allows: every
file directly in this folder loads in every Claude session. Instruction files are not canonical resources and
take no ID. An instruction for one exact model and effort belongs in
[layers/layer-1/agents/](../layers/layer-1/agents/README.md) instead.

## Existing Claude material (not loaded by this folder)

- [docs/tools/claude/README.md](../../docs/tools/claude/README.md): the Claude Code
  catalog.
- `.agents/skills/utilizing-tools-claude/SKILL.md`: the capability routing skill.

## Instruction files

- [prd-research-sub-session.md](prd-research-sub-session.md): run `prd-research` in a
  new Opus 5.5 high-effort session.
- [coding-sub-session.md](coding-sub-session.md): run a coding task in a new Sonnet 5.5
  session, with a checklist for its effort and an optional Opus 5.5 advisor (on/off
  checkbox, effort checklist).
- [research-subagents.md](research-subagents.md): send every search of code or file
  content to a Haiku 5.5 Code Mode worker the User can watch: a TUI per question in a
  Terminal panel tab (default), `claude -p` with progress lines, or a Herdr app space;
  ask the User when it cannot run. An on/off checkbox switches back to Haiku Explore
  subagents. Host steps live in [search-worker/](search-worker/README.md).
- [mods/README.md](mods/README.md): Claude Code mods the User keeps; at session start,
  check which are not installed and ask the User once before installing any.
- [compact-before-task.md](compact-before-task.md): above 50% context, ask the User about
  `/compact` before a task and write the prompt for it.
