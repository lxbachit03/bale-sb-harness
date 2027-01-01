# mod-read-router

Harness build of Read Router from `usage-mods` 0.1.0 by Nhật Anh AI, in the `claude-mods`
marketplace as `mod-read-router@claude-mods`. The study and the measurements behind it are in
[R&D/usage-mods-research/](../../../R&D/usage-mods-research/); the live test of the originals against
this build is in
[live-tests/2026-12-11/](../../../R&D/usage-mods-research/live-tests/2026-12-11/README.md), and the
test on the FRD PDF is in
[live-tests/2026-12-11-frd-pdf/](../../../R&D/usage-mods-research/live-tests/2026-12-11-frd-pdf/README.md).

Haiku summarises a big MCP connector result and keeps the raw text on disk; guides and artifacts
pass whole. File notes stay off until
`/mod-read-router files on` and never touch `.claude/`. Files under the project folder stay
whole unless `/mod-read-router files project on`:
then project files whose extension is in `/mod-read-router ext` (default .md .txt .html
.csv .log; `ext add|remove|default`) get notes too. Instruction files (AGENTS.md, CLAUDE.md,
skills, memory, settings, `.agents/`, `docs-harness/` outside `tickets/`) always pass whole.
Notes start at 10,000 tokens (`/mod-read-router min <tokens|default>`, kept for
every chat), and a Read the engine cut short passes whole. The User ranks accuracy above
token savings: file notes stay off until the User turns them on. The Helper hand-offs pane
opens on `/mod-read-router pane`, or at each hand-off after `/mod-read-router pane auto` (`pane on`);
`pane manual` is the default; `pane off` sets it and also closes the open pane.

Each file note ends with a mark; a part whose reply the helper's token cap cut off
(no mark) loses its last unfinished line and carries a line naming the lines to read. The cap is
`words * 6 + 800` and the token estimate counts accented text at 2 characters a token (the
threshold stays a rough estimate). A whole-file Read the engine cuts at its 25,000-token cap passes
whole, since the mod sees only a partial read; `allow_large: true` or a range of 100 lines or more
gets notes.

A script cuts the file into markdown sections and writes the note with real line
numbers: a section of 600 characters or less is copied, a longer one
shows `Lx-Ly <heading>` and a helper summary. Notes are always English: a short
non-English section is translated line by line and the original is copied when the line count
differs. A summary is lossy: read the exact lines before quoting or editing. Settings: `max <tokens>|off`
(ceiling), `words <n>` (100), `words long <n>` (180, sections over 3,000 characters),
`words cut <n>` (260), `words default`. The pane also shows three tiles. The token
estimate under-counts Vietnamese by about half, so a large Vietnamese file may pass whole.

Source folder: `mod-read-router/` in `lxbachit03/claude-mods`. Log: `~/.claude/usage-mods-harness/`.

The User installed it on 2026-12-11 to try it. `/mod-read-router off` stops it;
`claude plugin disable mod-read-router@claude-mods` unloads it.

Every step below needs the User's yes for this mod in this session (see
[README.md](README.md)).

## Install

1. The repository `lxbachit03/claude-mods` is private: check access with
   `git ls-remote https://github.com/lxbachit03/claude-mods.git`. "Repository not found" means
   no access. Then stop and tell the User; the User signs in, never you.
2. `claude plugin marketplace add lxbachit03/claude-mods` (skip when
   `claude plugin marketplace list` already shows `claude-mods`).
3. `claude plugin install mod-read-router@claude-mods --scope user`.
4. Done when `claude plugin list` shows `mod-read-router@claude-mods` enabled. The mod loads in
   sessions started after the install, or after `/reload-plugins`.

## Update

Change the mod in the repository, raise `version` in its `.claude-plugin/plugin.json`, run
`claude plugin validate mod-read-router` and push. Then `claude plugin marketplace update claude-mods`
and `claude plugin update mod-read-router@claude-mods`.

## Remove

`claude plugin uninstall mod-read-router@claude-mods`. Keep the marketplace: other mods come from it.
The data in `~/.claude/usage-mods-harness/` stays until the User deletes it.

## The original (nhatanhai-read-router)

On some machines the unchanged original (`usage-mods` 0.1.0) is installed from the local
marketplace `nhatanhai-usage-mods` for side-by-side use; `claude plugin list` shows whether it
is. It is not a Harness mod: the session-start check does not offer it. When it is installed:

- Keep one of the pair enabled: both act on the same events.
- While the original is enabled, a whole-file Read of a file over about 2,000 tokens,
  `docs-harness/INDEX.md` included, returns Haiku notes instead of the file. Read Harness files
  in ranges (`offset` and `limit`, under 100 lines) or with `cat`; both pass whole.
- Remove: `claude plugin uninstall nhatanhai-read-router@nhatanhai-usage-mods`, then
  `claude plugin marketplace remove nhatanhai-usage-mods` when no `nhatanhai-*` mod is left.

[Claude Code mods](README.md)
