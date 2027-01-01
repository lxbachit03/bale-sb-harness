# Bale Second Brain Harness

BaleSBH is BALE's agent harness for Second Brain work. This parent repository
holds shared agent guidance, skills and checks. `harness-vault` is a Git
submodule that holds the domain Harnesses and private knowledge; this parent
tracks its pointer, not the Vault's note contents.

## Start here

Moving machines? Follow [Windows setup and migration](docs-harness/MACHINE-SETUP.md).
From a trusted clone, run `.\bootstrap\setup.ps1` in PowerShell.

1. Read [AGENTS.md](AGENTS.md), then [the task index](docs-harness/INDEX.md).
2. Follow only the route needed for the current task.
3. For a named skill such as `BASE/desktop-control`, a domain task or combined
   workflows, use [cross-Harness routing](docs-harness/harness-routing/README.md).
   Enter each selected source through its own AGENTS and INDEX. Route business and MMO to SBH,
   project research to its owner and general technology to BASE. Respect scoped writes. Avoid sibling copies.
4. For saved lessons, select SDH and follow its lesson route and the shared
   [lesson-path skill](.agents/skills/lesson-path/SKILL.md).

## Shared guidance

| Need | Starting point |
| --- | --- |
| Task authority, privacy and external actions | [Task authority](docs-harness/harness-constraints/0822-user-authority-operation-gate.md) |
| Session role and evidence | [Session role and judgment](docs-harness/harness-constraints/1120-session-role-and-judgment.md) |
| Work shape and completion proof | [Work shape and proof](docs-harness/harness-constraints/1120-work-shape-proof-completion.md) |
| Project-specific constraints | [Project constraints](docs-harness/project-constraints/README.md) |
| Plans and tickets | [Task index](docs-harness/INDEX.md) |
| Shared improvement history | [Harness improvements](harness-improvements/README.md) |
| Harness structure and routing check | [Harness check skill](.agents/skills/harness-check/SKILL.md) |

Skills live under `.agents/skills/` and `.claude/skills/`. Use the workflow
that matches the task; goal shaping, ticket intake and tool selection are not
required for every request.

## Checks

Run the focused session check from the repository root:

```powershell
python -I .agents/skills/harness-check/scripts/harness_check.py --quick --session --model <id>
```

Run the full structural check when reviewing links, metadata or folder
consistency:

```powershell
python -I .agents/skills/harness-check/scripts/harness_check.py
```

## Data and Git boundaries

Keep personal notes in the Vault. Keep `.local/` and secrets out of commits.
Stage only the paths in the current task. Commit or push only when the User
asks.
