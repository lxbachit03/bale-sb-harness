# Deno Harness Checkup (DenoMCP `deno-harness-checkup`): product and architecture

Read 2026-12-07 in the Claude built-in browser, not signed in. Version v3 (2026-11-29).
Sources: [listing] = <https://denomcp.com/skills/all#deno-harness-checkup> (a
client-rendered page, read as a browser read); [SKILL.md] =
<https://denomcp.com/api/v1/knowhow/deno-harness-checkup/files/SKILL.md>, 26,132 bytes,
153 lines, 12,234 characters (6,681 Hangul), SHA-256
`c4dc8ab61bfdeb092b066b984b1fc3ff9dacac22ec9baa947d7274994debdc25`, read through an
in-page `fetch` and never saved to disk.

## 1. What is it, and what does it ship?

### Takeaway
A single Markdown skill file in Korean, with no scripts, hooks or code. It tells an
agent to audit the user's agent harness (CLAUDE.md, AGENTS.md, skills, hooks,
settings, memory) against 12 check items, report findings in a table, fix only the
items the user picks, and back up every file before a fix so that "roll back my
harness" restores it.

### Cited Findings
- **Kind**: one file, `SKILL.md`, listed as "TECHNIQUES · FILES" on the listing; the
  attachment list shows only `SKILL.md` (Guide, 26 KB). — [listing]
- **Frontmatter**: `name: deno-harness-checkup`; a Korean `description` of 267
  characters; it triggers on phrases such as 「하네스 점검해 줘」 ("check my harness") and
  「하네스 되돌려 줘」 ("roll back my harness"). No `disable-model-invocation`. — [SKILL.md]
- **Language**: the skill is Korean; the listing says the agent talks to the user in
  the user's language. — [listing]
- **Premise (self-described as the author's guess)**: a harness that is structurally
  and logically sound is still hard for agents to follow, because general models
  converge on how they already work best; so the skill fits the harness to the model
  instead of tightening it. "Cutting is not the goal": purpose, red lines, the
  task-to-document map and user corrections stay. — [SKILL.md] §전제
- **Origin**: the listing links the YouTube video "What 100 Billion+ Tokens Taught Me
  About Managing Agents (Claude & Codex)" (<https://youtu.be/qtD238B4Usk>) as the
  reason behind the checks. Not watched for this note. — [listing]

## 2. How does it work?

### Takeaway
Eight steps: install (optional), announce, discover what actually loads, check 12
items, report, back up, fix, close with a dated note, plus a rollback procedure.
Audit steps 1–4 are read-only by the skill's own rule; steps 5–8 write files.

### Cited Findings
- **Three red lines**: (1) the checkup only reads until the user picks items by
  number; (2) before a fix, back up the original bytes into a date-time folder and
  confirm each copy by SHA-256; (3) rollback is always possible, and the state before a
  rollback is backed up again. — [SKILL.md] §넘지 않는 선
- **Other limits**: it does not judge the user's work rules or taste, only "the shape
  of the harness"; it deletes no file; it asks again before touching global files
  (`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`) or linked/shared folders; it never
  copies keys or tokens into reports; it runs no `git reset/checkout/stash/clean` and
  commits only harness files when the user asks. — [SKILL.md]
- **Step 2 Discover**: confirm what actually loads with the app's own means
  (`/context`, `/memory`, `/status` in Claude Code; `/skills`, `/hooks` in Codex), mark
  the rest "unconfirmed"; record path, real path, size, when it loads, global or
  project; then trace one **representative task** from start to result. Its host table
  covers Claude Code, Codex (32 KiB AGENTS.md cap) and "others" (GEMINI.md, Cursor,
  Copilot). — [SKILL.md] §2
- **Step 3, 12 check items**:
  - A. What gets read and when: A1 full load at startup; A2 "read everything"
    instructions (including full re-read after compaction); A3 a reachable path from
    task to document; A4 the same rule in several places.
  - B. How rules get followed: B1 pleading lines ("carefully", "never forget", caps)
    → move to a checkpoint right before the action with an evidence column (file,
    line, value); B2 accumulated scolding rules → keep one action line, move the
    incident to a log; B3 checkpoint weight sized to the task; B4 a second pair of eyes
    (another model or a fresh session) before costly or irreversible actions.
  - C. Memory and scope: C1 rules stripped of context → manage user corrections per
    method, quote the user's words beside the rule; C2 where memory lives → project
    rules held only in tool-specific auto memory, personal skills or app settings move
    into project documents, memory keeps a pointer; C3 after compaction → reopen the
    task record and the next step's documents, not everything; C4 multiple agents →
    one owner agent, others as briefed workers. — [SKILL.md] §3
- **Anti-inflation rule**: a finding needs path, line and one quoted line; no finding
  means 0; do not add findings to raise the count. — [SKILL.md] §3
- **Step 4 Report**: a table (number, item, path:line, current line, why, fix, size)
  with at most three recommendations, ending with "pick the numbers; nothing has
  changed yet". — [SKILL.md] §4

## 3. What does it install or write?

### Takeaway
Nothing during the audit. A fix writes the picked harness files and a backup tree
under the user's home folder, outside any repository. Installing it as a skill writes
it into the project or user skills folder after asking which.

### Cited Findings
- **Backup location**: `~/.harness-backup/<YYYY-MM-DD_HHMMSS>_<project folder>/` with a
  one-line `*` `.gitignore`, `files/` (byte copies named `001__CLAUDE.md`),
  `MANIFEST.json` (kind, time with zone, path, per-file real path, type, link target,
  size, SHA-256, mode, post-fix hash), `RESTORE.md` (self-contained steps for an agent
  without the skill, with `Get-FileHash` / `shasum` / `sha256sum` examples) and
  `PATCHLOG.md`. — [SKILL.md] §5–6
- **Fix rules**: one item at a time with "before → after"; keep encoding, line endings
  and BOM; validate JSON/TOML; after a cut or move, re-trace the representative task
  and undo the fix if the always-carried context or the final checkpoint is gone. —
  [SKILL.md] §6
- **Rollback**: list backups in time order; pick a point; verify backup hashes and
  that current files still match the post-fix hashes, else show the drift and ask;
  back up the current state; restore bytes; never delete files the fix created
  (move them only with consent). — [SKILL.md] §8
- **Install**: optional; asks project or user scope; if a same-name skill exists, shows
  the diff and replaces only on the user's choice; with the DenoMCP starter kit it adds
  a line to `skills/deno-kit.json`. — [SKILL.md] §0
- **Distribution**: download from the listing, or over the DenoMCP MCP server
  (`https://api.denomcp.com/mcp`, tool `deno_knowhow_get`). — [listing]

### Inferences
- Inference: the backup design targets users whose harness is not under git; in a git
  repository it duplicates what git already gives for tracked files, but it still
  covers untracked global files (`~/.claude/settings.json`, auto memory).
- Inference: with no `disable-model-invocation`, an installed copy adds its description
  (267 characters, roughly 150–250 tokens, not measured) to every Claude Code session.
  Loading the body costs roughly 8–12k tokens (estimate from 12,234 mostly-Korean
  characters, not measured).

### Gaps
- No tokenizer count was run; token figures are estimates.
- The video was not watched; the "why" behind each item is taken from the file only.
