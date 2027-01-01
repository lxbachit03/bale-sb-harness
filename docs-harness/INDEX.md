# Harness Index

Start here after `AGENTS.md`, before other repository documents.

## Session retrieval

Every session, including workers, runs these steps in order before any
task, even a read-only lookup. Report unreadable files and pause dependent
work. Reuse this INDEX until a workspace switch, loss of routing context
or a User-reported change to a loaded file. Then repeat retrieval.

1. Read and apply [task authority](harness-constraints/0822-user-authority-operation-gate.md)
   and [session role and judgment](harness-constraints/1120-session-role-and-judgment.md).
2. From the repository root, run
   `python -I .agents/skills/harness-check/scripts/harness_check.py --quick --session --model <id>`
   with the exact model+effort ID, omitting unavailable effort. The host
   defaults to `claude` for Claude models and `other` otherwise. Override
   with `--host` as needed. Use `claude` for Claude Code CLI or desktop,
   `claude-other` for other Claude platforms, `agy` for Antigravity and
   `other` elsewhere. Add `--intent coding` for code changes or
   `--intent prd-research` for PRD research. Use both when applicable.
   Open the first answer with RESULT and any drift rows.
   Follow each `read` in order. Without Python 3 or a shell, compare
   `docs-harness/` paths except `templates/` with these routes and select
   files manually.
3. Read [PERSONA.md](PERSONA.md) for conversation only. Use Default unless
   exactly one style is selected.
4. Follow [layers/README.md](layers/README.md). Announce each enabled exact
   add-on's path before loading it. Apply checked hooks within their scope.
5. Claude model or platform — read [Claude instructions](claude-instructions/README.md)
   and their required files. On Antigravity, read [its guide](agy-instructions/README.md)
   and all Markdown below it. For Claude on Antigravity load both.
   Antigravity tools take precedence.
6. Read [project constraints](project-constraints/README.md) and all Markdown
   under that folder recursively, even unindexed files. Apply active rules.
7. Read only metadata for `plans/active/` (ID, title, status, priority,
   references) and nested `tickets/active/**/ticket.md` (identity, status).
8. Read the [routing guide](harness-routing/README.md) and shared
   [registry](harness-routing/registry.yaml). Defer source reads until needed.

Load bodies as needed, including proposals with their ticket or plan.
Read completed history only by request or dependency. Before resuming
an experiment, check its scope and decision. Current policy governs.

For a requested Harness check, follow [harness-check](../.agents/skills/harness-check/SKILL.md) and run the full check with business drift. Session startup only runs the quick check.

## Folder Tree

```text
docs-harness/
├── agy-instructions/
├── harness-constraints/
├── claude-instructions/
│   ├── mods/
│   └── search-worker/
├── layers/
│   ├── layer-1/
│   │   └── agents/
│   └── layer-2/
│       └── hooks/
│           └── search-worker-gate/
├── formal-verification/
├── runtime-verification/
├── harness-routing/
├── business-verification/
├── domain/
├── onboarding/
├── plans/
│   ├── active/
│   └── completed/
├── project-constraints/
├── proposed-constraints/
├── tickets/
│   ├── active/
│   │   └── 01-sample-ticket/
│   │       └── docs/
│   │           ├── formal-verification/
│   │           │   └── models/
│   │           └── prd-research/
│   └── completed/
│       └── TBD-code-graph-pilot-ygz/
│           └── decision/
└── templates/
    ├── {sample-big-ticket}/
    │   ├── {ticket-number}-{ticket-1}/
    │   └── {ticket-number}-{ticket-2}/
    └── {ticket-number}-{single-ticket}/
```

Match all shared folders on disk, including template scaffolds, in any
order.

## Routing

For aliases, external skills, specialist tasks or combined workflows, follow
[harness-router](../.agents/skills/harness-router/SKILL.md).

Choose by intent. Follow the owner's README, references and dependencies
until the evidence answers the task. Continue safe discovery across a
missing route. Separate unrelated surveys. Apply [Routing and proof](templates/README.md#routing-and-proof)
before editing INDEX or creating, moving or reclassifying a resource.
Read-only work reports drift without repair.

For creating, updating, studying, resuming or reviewing a lesson or course, use the shared
[lesson-path skill](../.agents/skills/lesson-path/SKILL.md) after selecting its
domain. It uses [local Visual Explainer](../.agents/skills/visual-explainer/SKILL.md).
In study mode, it reads the course-root `MENTOR.md` before teaching and uses
[Teach](../.agents/skills/lesson-path/references/teach.md) to select practice from evidence.

## Root resources

- [Machine setup](MACHINE-SETUP.md) for Windows bootstrap, diagnostics, sync, backup and restore.

- [Retrospective handoff](harness-handoff.md) for the current session review.
- [README.md](README.md)
- For cross-provider code review, see [outside reviewers](AGENTS-CODE-REVIEW.md).
- Read [work shape, proof and completion](harness-constraints/1120-work-shape-proof-completion.md)
  before any change and before reporting results, including self-review.
- Look up unfamiliar terms and abbreviations in [Ubiquitous language](UBIQUITOUS-LANGUAGES.md).
- See [Jev](JEV-AI.md) for project context, semantic scripts and criteria.
- Read [UI controls](DESKTOP-CONTROL.md) before driving a web page or Windows app.
- Only on request, use [Herdr TUI](HERDR-TUI.md) for the TUI, a pane or `herdr`,
  and [Herdr desktop](HERDR-APP.md) for the app or `hc`. If the User says only
  "Herdr", clarify which before reading either.

## TAG: [CONSTRAINTS]

Before creating, editing, moving or validating constrained files, consult
[Harness rules](harness-constraints/README.md) and [project rules](project-constraints/README.md).

- [Risk and proposed response constraint](harness-constraints/0812-risk-proposal-suggestion-cross-link.md) — `#001_CONSTRAINTS_0812`, `PRIORITY: [MEDIUM]`
- [Task authority for local work and explicit external boundaries](harness-constraints/0822-user-authority-operation-gate.md) — `#009_CONSTRAINTS_0822`, `PRIORITY: [CRITIAL]`
- [Session role, evidence and judgment, and documentation ownership](harness-constraints/1120-session-role-and-judgment.md) — `#074_CONSTRAINTS_1120`, `PRIORITY: [MEDIUM]`
- [Work shape, proof and completion](harness-constraints/1120-work-shape-proof-completion.md) — `#075_CONSTRAINTS_1120`, `PRIORITY: [MEDIUM]`
- [User authority for writing unit tests](project-constraints/1115-unit-test-authority.md) — `#058_CONSTRAINTS_1115`, `PRIORITY: [MEDIUM]`

Read [proposals](proposed-constraints/README.md) only for User review.
They await approval and do not apply.

- [Commit on main; branch or open a pull request only when the User asks](proposed-constraints/1210-commit-on-main.md) — `#143_CONSTRAINTS_1210`, `PRIORITY: [MEDIUM]`
- [Keep fresh-session replays cheap and state their cost and gaps first](proposed-constraints/1210-cheap-replays.md) — `#144_CONSTRAINTS_1210`, `PRIORITY: [MEDIUM]`

## Folder routes

| Folder | Read when |
| :--- | :--- |
| [harness-improvements/](../harness-improvements/README.md) `[IMPROVE_HARNESS]` | Changing Harness guidance, tools, routing or workflows, or locating a record from `#015`. See completed plans for `#002`–`#014`. |
| [domain/](domain/README.md) | Archived guidance only. |
| [business-verification/](business-verification/README.md) | Keeping, finding or rechecking a business rule of the project, reviewing drift, or changing code that a kept rule lists. |
| [plans/](plans/README.md) | Work spans sessions, contributors or dependencies, or needs recovery. |
| [plans/active/](plans/active/README.md) | Resuming or coordinating work. None indexed. |
| [plans/completed/](plans/completed/README.md) | Relevant execution history. |
| [tickets/](tickets/README.md) | `$ticket-solving` or a supplied ticket source. |
| [tickets/active/](tickets/active/README.md) | Creating, resuming or solving tickets. Default location. |
| [tickets/completed/](tickets/completed/README.md) | Named history or a ticket dependency. |
| [layers/](layers/README.md) | Step 4. [Layer 1](layers/layer-1/README.md) and [add-ons](layers/layer-1/agents/README.md), [Layer 2](layers/layer-2/README.md) and [hooks](layers/layer-2/hooks/README.md). |
| [claude-instructions/](claude-instructions/README.md) | Claude model or platform, step 5. |
| [agy-instructions/](agy-instructions/README.md) | Antigravity, step 5. |
| [runtime-verification/](runtime-verification/README.md) | Check measured effects or replay saved runtime evidence. |
| [formal-verification/](formal-verification/README.md) | Inspect the local registry or compare evidence before and after a change. |
| [onboarding/](onboarding/README.md) | `$onboarding` or one flow. Load only that workspace. |
| [templates/](templates/README.md) | Creating resources, choosing templates or checking IDs and metadata. Exclude example scaffolds from records. |
