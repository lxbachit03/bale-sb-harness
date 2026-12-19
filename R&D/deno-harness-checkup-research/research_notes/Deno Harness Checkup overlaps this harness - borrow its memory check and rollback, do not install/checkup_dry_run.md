# Deno Harness Checkup (DenoMCP `deno-harness-checkup`): its 12 items applied to this Harness

Read-only desk check, 2026-12-07, `base-harness-repo` main `0508ec3`, by the research
session (Claude Opus 5.5). The target's skill was not run or installed; its 12 items
(v3, [SKILL.md](https://denomcp.com/api/v1/knowhow/deno-harness-checkup/files/SKILL.md))
were used as a lens on the session-start files and the Claude auto memory. Its own
format is kept: path:line and one quoted line per finding, 0 when nothing is found.

## 1. What would its audit find?

### Takeaway
Four items find something real (A1, A4, B1, C2), two find a deliberate design the
target disagrees with (A2, B2), and six find 0. The only finding no Harness check
already covers is C2.

### Cited Findings
| # | Item | Where | Current line | Finding |
| :--- | :--- | :--- | :--- | :--- |
| 1 | A1 startup load | `docs-harness/claude-instructions/README.md:3-4` | "reads this file and every Markdown file under this folder at session start" | `coding-sub-session.md` (3,027 B) and `prd-research-sub-session.md` (1,648 B) load in every Claude session; each applies only to a coding task or a `prd-research` request. |
| 2 | A1 startup load | `docs-harness/PERSONA.md:12-43` | "Select exactly one by marking `[x]`" | All seven persona descriptions (4,524 B file) load; one is selected. |
| 3 | A2 read everything | `AGENTS.md:3-6`, `docs-harness/INDEX.md:9-11` | "whatever the request's size: a one-line question or a read-only lookup runs them too" | Deliberate Harness design; the target's premise calls it a defect. User decision. |
| 4 | A4 same rule twice | `AGENTS.md:3-6` and `docs-harness/INDEX.md:9-11` | nearly the same sentence in both | The "every step, whatever the request's size" rule appears in both files. Small. |
| 5 | B1 emphasis | `docs-harness/PERSONA.md:7` | "**NEVER** apply this tone..." | Capitals for a rule. Small; the rule is a real guardrail. |
| 6 | B2 history in rules | `docs-harness/harness-constraints/0822-user-authority-operation-gate.md:53-58` | "## Change history" | Change history loads every session inside the constraint. Small; records already hold it. |
| 7 | C2 memory location | Claude auto memory `MEMORY.md` (outside the repo) | "Commit directly to main", "Keep replays cheap", "Use mock-sources for code experiments", "Code Mode workflow decision" | Four project rules live only in Claude Code's auto memory. Antigravity, Codex and OpenCode do not load it. Correction 2026-12-07 (#132 replay): the mock-sources rule is memory-only by User choice (2026-12-05), and the Code Mode entry is stale rather than misplaced, so two remain to move. |
| — | A3, B3, B4, C1, C3, C4 | INDEX Routing table; #075 work shapes; `cross-review` (#128); records with `## Purposes`; `compact-before-task.md`; #074 roles | — | 0 findings. |

### Inferences
- Inference: findings 1 and 2 together are about 8 KB of the 43 KB start-up load
  (about 19%), the same lever as record #064.
- Inference: finding 7 is the one a Harness tool misses today: `improve-harness`
  reviews session evidence and `harness-check` reads only the repository.

### Gaps
- Only session-start files, the named skills and the auto-memory index were read; a
  full audit would also trace a representative task (the target's step 2) and read
  every skill, hook and `.claude/settings*.json`.
- Whether each memory rule also exists somewhere in the repository was not searched
  repository-wide.
- No fresh session tested whether any change here would alter agent behaviour.
