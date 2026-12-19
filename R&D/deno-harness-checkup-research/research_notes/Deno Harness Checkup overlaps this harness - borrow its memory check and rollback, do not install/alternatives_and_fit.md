# Deno Harness Checkup (DenoMCP `deno-harness-checkup`): alternatives and fit

Read 2026-12-07 at `base-harness-repo` main `0508ec3`. Target sources as in
`product_and_architecture.md`: [SKILL.md] =
<https://denomcp.com/api/v1/knowhow/deno-harness-checkup/files/SKILL.md> (v3, SHA-256
`c4dc8ab6…dc25`). Local figures were measured with `git ls-files`, `wc -c` and `ls`
on 2026-12-07 10:35 (UTC+7).

## 1. Harness baseline

### Takeaway
The Harness already owns most of what the target checks, through its own skills and
a session-start contract. The target's audit lens fits; its fix-and-backup workflow
writes outside the Harness's change process.

### Cited Findings
- **Size**: 861 tracked files; 66 tracked `SKILL.md` files = 33 skills mirrored in
  `.agents/skills/` and `.claude/skills/` (byte-identical, checked by
  `harness_check.py` `skill-mirror`). — `git ls-files`, 2026-12-07
- **Hosts**: Claude Code, Codex, OpenCode, Antigravity, Orca (one
  `utilizing-tools-*` skill each). — `.agents/skills/`
- **No `CLAUDE.md`**: the repository has `AGENTS.md` (1,017 bytes) and `.claude/`
  (`hooks/`, `settings.json`, `settings.local.json`, `skills/`). — `ls`, 2026-12-07
- **Session-start load (Claude session)**: the files INDEX Session retrieval reads
  total 43,049 bytes: `AGENTS.md` 1,017; `INDEX.md` 10,033; two constraints
  3,331 + 3,091; `PERSONA.md` 4,524; `claude-instructions/` 2,640 + 3,027 + 2,060 +
  1,648 + 2,831 + `mods/README.md` 1,663; `layers/README.md` 3,652;
  `project-constraints/` 1,587 + 1,945. Layer-2 hook files and the `harness_check`
  output are not counted. — `wc -c`, 2026-12-07
- **Past cut**: record #064 cut the start-up load from 44,814 to 32,531 bytes on
  2026-11-15; by 2026-11-29 it had grown back to about 58 KB, mostly from
  `claude-instructions/`. — Claude auto memory `harness-check-and-context-cut-goals.md`

## 2. Overlap with existing Harness skills

### Takeaway
Ten of the twelve items have an owner here already. What the target adds: the
memory-location check (C2), a per-item "path:line + quoted line" finding format with
an anti-inflation rule, a representative-task trace as audit evidence, and a
hash-verified backup and rollback for files outside git.

### Cited Findings
| Target item | Existing Harness owner | What the target adds |
| :--- | :--- | :--- |
| Discover what loads (step 2) | `harness-check --quick` (INDEX alignment), INDEX Session retrieval list | Host commands (`/context`, `/memory`) as proof of what really loads |
| A1 startup load, A2 "read everything" | `improve-harness` session-review check "Always-loaded text"; record #064 | A2's view that mandatory full reads are a defect (conflicts, see §3) |
| A3 reachable path | INDEX Routing and "Read when" column; `writing-for-agents` "context pointers" | Representative-task trace as the test |
| A4 same rule in several places | `writing-for-agents` "single source of truth"; `harness-check` mirror check | — |
| B1 pleading lines | `writing-for-agents` "no-ops", "negation", "leading words" | Evidence column (file, line, value) at the checkpoint before the action |
| B2 scolding rules | `improve-harness` "Rules"; records keep history in `harness-improvements/` | — |
| B3 checkpoint weight | #075 work shapes (read-only, bounded, durable, audit) | — |
| B4 second pair of eyes | `cross-review` skill (#128); `improve-harness` fresh replay | — |
| C1 rules stripped of context | `improve-harness` record per change, `## Purposes` | Quote the user's words beside the rule |
| C2 where memory lives | none found in the files read | New check: project rules held only in tool-specific auto memory |
| C3 after compaction | `compact-before-task.md`; INDEX "rerun after a compaction that loses routing context" | — |
| C4 multiple agents | #074 Bale/worker roles; `research-subagents.md` | — |
| Backup + SHA-256 + `RESTORE.md` | git for tracked files | Rollback for untracked or global files |

Sources: `.agents/skills/improve-harness/SKILL.md` §1 (session-review list),
`.agents/skills/writing-for-agents/SKILL.md`, `docs-harness/INDEX.md`,
`docs-harness/harness-constraints/1120-work-shape-proof-completion.md`, [SKILL.md] §3.

### Gaps
- A repository-wide search for an existing memory-location rule was not run (the
  search gate routes such searches to a worker); the C2 "none found" covers only the
  session-start files and the skills named above.

## 3. Fit checks

### Takeaway
Installing it as is would conflict with the Harness's change process and with its
deliberate session retrieval; its triggers would also collide with `harness-check`.
Borrowing named parts is clean.

### Cited Findings
- **Write surface**: a fix edits `AGENTS.md`, `CLAUDE.md`, skills, hooks, settings and
  memory directly and keeps its log in `~/.harness-backup/`, not in
  `harness-improvements/`. The Harness requires harness changes to go through
  `improve-harness` with a record (#009: "A request to improve the Harness ...
  authorizes that scoped change through `improve-harness`"). — [SKILL.md] §5–6;
  `docs-harness/harness-constraints/0822-user-authority-operation-gate.md`
- **Session retrieval**: the target does not block Read or Grep, but its A2 treats
  "read everything before work" and "re-read after compaction" as defects. The
  Harness requires every session, "whatever the request's size", to run all
  retrieval steps (`AGENTS.md` lines 3–6, `INDEX.md` lines 9–14). A run would flag this
  as A2 and propose cutting it; that is a User design decision, not a defect to fix
  silently. — [SKILL.md] §3 A2
- **Trigger collision**: the target triggers on "check my harness"; `harness-check`
  is the Harness's owner for "every User request to check the Harness status"
  (`INDEX.md` Root resources). Installed model-invoked, both would compete. —
  [SKILL.md] frontmatter; `docs-harness/INDEX.md`
- **Host coverage**: written for Claude Code and Codex with a generic row for others;
  Antigravity and OpenCode are not named. As plain Markdown it would run on any host
  that can read a file; `/context`-style proof exists only on Claude Code and Codex. —
  [SKILL.md] §2
- **Context load**: installed model-invoked, the 267-character Korean description
  loads every session (about 150–250 tokens, estimate); user-invoked it costs 0 until
  called, then about 8–12k tokens for the body (estimate). Borrowing a few lines into
  existing skills costs under 1k tokens, loaded only when those skills run (inference).
- **Language**: Korean body; the Harness writes agent documents in English. A copy
  would need translation and the attribution line. — `R&D/` studies and skills, 2026-12-07
- **Data and supply chain, license**: see `maturity_and_license.md` (no code; mutable
  URL; terms §7 allow reuse with attribution).

### Inferences
- Inference: the strongest value is C2. Four of the six Claude auto-memory entries
  for this repository hold project rules (commit to main, keep replays cheap, Code Mode
  workflow, use mock-sources) that Antigravity, Codex and OpenCode sessions never
  see.
- Inference: the backup pattern matters only for files outside git, such as
  `~/.claude/settings.json`, Claude auto memory and the global Antigravity
  `mcp_config.json`, which Harness work sometimes touches with User authority.
