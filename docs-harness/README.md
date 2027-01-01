# Documentation Map

Start with the smallest current map. Retrieve compatibility, historical, or
upstream-maintenance material only when the task explicitly needs it.

## Installed Core

- `harness-constraints/`: session role, task authority, judgment, validation, and
  completion behavior (task authority and session role load at session start).
- `plans/`: one evolving Git-native plan for work that needs durable memory.
- `templates/decision.md`: template for a ticket-local decision.
- `templates/plan.md`: canonical durable execution-plan template.

These files are generic Harness structure. They do not select an application
stack, replace a consumer README or architecture, fabricate validation
commands, or require the optional SQLite control-plane lifecycle. The installed
`harness` binary only maintains this core structure. The skills do not run
automatically; use `$onboarding` for a named flow.

## Consumer-Owned Truth

The consumer repository's own README, architecture, code, tests, CI, runtime
signals, and application behavior remain authoritative. Harness adds navigation
and working-memory structure around that truth; it does not install upstream
`repository-harness` product documents over it.

## Documentation Ownership

- `docs-harness/` is the canonical context for AI agents and the Harness repo.
- `docs/` is team-facing documentation. Read task-relevant linked documents or
  dependencies under the session role constraint; the directory may be absent and is not bootstrapped
  merely because a workflow mentions it.

## Global Git Ignore Convention

The Harness setup expects `docs-harness/` to be present in the developer's
global Git excludes configuration. This keeps untracked local Harness context
ignored in consumer repositories. A global ignore rule affects untracked paths
only; it does not untrack the `docs-harness/` directory that this base Harness
repository intentionally keeps under version control.

## Local Folder Guide

Use [`INDEX.md`](INDEX.md) as the routing authority. The folders below are
separate context types; do not place a resource in a different folder merely
because its subject overlaps:

- `harness-constraints/`: rules that constrain files, folders, or a specific task.
- `project-constraints/`: project rules read at the start of every session.
- [`../harness-improvements/`](../harness-improvements/README.md) (at the repository
  root): the routing category for improvements to agent guidance, tools, runbooks, or
  validation.
- `agy-instructions/`: instructions for working on Antigravity (AGY), read at
  session start by Antigravity host sessions.
- `claude-instructions/`: instructions for working with Claude, read at session
  start by Claude models and platforms.
- `layers/`: model-specific add-on prompt layers and hooks loaded at session
  start.
- `onboarding/`: brownfield flow investigation workspaces managed by
  `$onboarding`.
- `plans/`: durable execution working memory, with active and completed
  lifecycle folders.
- `tickets/`: ticket intake, working records, attachments, and generated
  resolution artifacts managed by `$ticket-solving`; `active/` is the default
  route and `completed/` is historical context.
- `templates/`: stable placeholders used to create supported resources.

Start with `AGENTS.md`, then `INDEX.md`. Read task authority, session role and project
constraints at session start, then retrieve resources needed for the intent.

## Source-Repository Indexes

The following material is deliberately outside the default installation:

- [Application-legibility plan](https://github.com/hoangnb24/repository-harness/blob/main/docs/plans/active/application-legibility.md): current consumer-first evidence matrix and next gate.
- [Control-plane freeze decision](https://github.com/hoangnb24/repository-harness/blob/main/docs/decisions/0022-control-plane-freeze-and-compatibility-runway.md): current compatibility boundary for SQLite and protocol v1.
- [Optional-consumer ownership decision](https://github.com/hoangnb24/repository-harness/blob/main/docs/decisions/0023-optional-consumer-ownership.md): current ownership split between Harness, Symphony, and consumer applications.
- [Test suite map](https://github.com/hoangnb24/repository-harness/blob/main/tests/README.md): behavior protected by each current, compatibility, and historical test group.
- [CLI compatibility index](https://github.com/hoangnb24/repository-harness/blob/main/docs/compatibility/README.md): SQLite lifecycle, orchestration protocol, bootstrap, schemas, and CLI maintenance.
- [Historical index](https://github.com/hoangnb24/repository-harness/blob/main/docs/provenance/README.md): superseded decisions, story-era evidence, reviews, and migration provenance.
- [Upstream repository](https://github.com/hoangnb24/repository-harness): Rust implementation, installer, release, and maintenance truth.

Selecting the optional CLI profile installs the compatibility material required
to operate that surface. Historical and upstream-only material remains in the
source repository and Git history.

See [business verification](business-verification/README.md) for kept rules and drift.
