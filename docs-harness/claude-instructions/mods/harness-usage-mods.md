# harness-usage-mods

Three mods in the `claude-mods` marketplace: Harness builds of Read Router,
Sub-agent Router and Effort Optimizer from `usage-mods` 0.1.0 by Nhật Anh AI. The study
and the measurements behind them are in [R&D/usage-mods-research/](../../../R&D/usage-mods-research/);
the changes from 0.1.0 are in the repository's `README.md`, and the live test of the
originals against these builds is in
[live-tests/2026-12-11/](../../../R&D/usage-mods-research/live-tests/2026-12-11/README.md); the mod-read-router test on the
FRD PDF is in [live-tests/2026-12-11-frd-pdf/](../../../R&D/usage-mods-research/live-tests/2026-12-11-frd-pdf/README.md).

- `mod-read-router@claude-mods`: Haiku summarises a big MCP connector result and keeps
  the raw text on disk; guides and artifacts pass whole. File notes stay off until
  `/mod-read-router files on` and never touch `.claude/`. Files under the project folder stay
  whole unless `/mod-read-router files project on` (0.5.0, built; installed after the push and
  update): then project files whose extension is in `/mod-read-router ext` (default .md .txt .html
  .csv .log; `ext add|remove|default`) get notes too. Instruction files (AGENTS.md, CLAUDE.md,
  skills, memory, settings, `.agents/`, `docs-harness/` outside `tickets/`) always pass whole.
  Notes start at 10,000 tokens (`/mod-read-router min <tokens|default>`, kept for
  every chat), and a Read the engine cut short passes whole. The User ranks accuracy above
  token savings: file notes stay off until the User turns them on. The Helper hand-offs pane
  opens on `/mod-read-router pane`, or at each hand-off after `/mod-read-router pane auto` (`pane on`);
  `pane manual` is the default; `pane off` (0.7.0) sets it and also closes the open pane.
  Since 0.8.0 each file note ends with a mark; a part whose reply the helper's token cap cut off
  (no mark) loses its last unfinished line and carries a line naming the lines to read. The cap is
  `words * 6 + 800` and the token estimate counts accented text at 2 characters a token (the
  threshold stays a rough estimate). A whole-file Read the engine cuts at its 25,000-token cap passes
  whole, since the mod sees only a partial read; `allow_large: true` or a range of 100 lines or more
  gets notes.
  Since 0.11.0 a script cuts the file into markdown sections and writes the note with real line
  numbers (the 0.9.x line check is gone): a section of 600 characters or less is copied, a longer one
  shows `Lx-Ly <heading>` and a helper summary. Notes are always English (0.11.1 to 0.11.5): a short
  non-English section is translated line by line and the original is copied when the line count
  differs. A summary is lossy: read the exact lines before quoting or editing. Settings: `max <tokens>|off`
  (0.10.0 ceiling), `words <n>` (100), `words long <n>` (180, sections over 3,000 characters),
  `words cut <n>` (260), `words default`. The pane also shows three tiles (0.9.0). The token
  estimate under-counts Vietnamese by about half, so a large Vietnamese file may pass whole.
- `mod-subagent-router@claude-mods`: Haiku picks the model of a built-in subagent that
  nobody chose a model for. A model the caller or a Harness rule sets is never changed. The pane
  closes on `/mod-subagent-router pane off` (0.3.0), which leaves the routing on or off as it was.
  Since 0.5.0 the mod writes no detail file: a card's Details hold the run's facts (time, models,
  tokens, prices), and since 0.6.0 also the subagent's own response, cut to 4,000 characters. A
  card made before an update lacks these.
- `mod-effort-optimizer@claude-mods` (new code): a judge model picks the effort (low to max,
  lower or higher than the session's) for each typed prompt of three words or more. That
  turn runs at the pick and the status line shows it; the next turn starts at the session's
  level again. It never runs `/effort`, never writes settings, and is idle in workers,
  `-p` runs and subagents. It runs in the terminal and in the desktop app (0.6.0): the desktop
  app is an SDK host, so `isInteractive` is false there and its prompts have kind `sdk`, as in a
  `-p` run; a prompt counts as typed by a person when its kind is `composer` or `bridge`, or
  `sdk` with a client surface attached (a `-p` run has none). The first skipped prompt of a
  session is logged with its kind and surfaces, and `/mod-effort-optimizer` prints them. Before
  0.6.0 the mod stayed idle in the desktop app. The judge is Haiku at effort low until the User picks another:
  `/mod-effort-optimizer judge <model|default>` and `judge-effort <level|default>`, kept for
  every chat; a chosen judge that gives no answer falls back to Haiku. The judge call has no
  time limit.

- On 2026-12-11 every `claude-mods` mod and its command took the `mod-` prefix; options saved
  under the old names do not carry over. Records before that date use the old names.
- Plugins: `<mod>@claude-mods`, user scope; `claude plugin list` shows each version. Logs:
  `~/.claude/usage-mods-harness/`.
- Source: private GitHub repository `lxbachit03/claude-mods`, folders `mod-read-router/`,
  `mod-subagent-router/` and `mod-effort-optimizer/` (the same marketplace as
  [mod-cache-watch](cache-watch.md)).
- The User installed them on 2026-12-11 to try them, and turns off any mod that does not
  suit. Each mod's command with `off` stops it; `claude plugin disable <mod>@claude-mods`
  unloads it.

Every step below needs the User's yes for these mods in this session (see
[README.md](README.md)).

## Install

1. The repository is private: the machine needs a git credential for github.com that can
   read it. Check with `git ls-remote https://github.com/lxbachit03/claude-mods.git`;
   "Repository not found" means no access. Then stop and tell the User; the User signs in,
   never you.
2. `claude plugin marketplace add lxbachit03/claude-mods` (skip when
   `claude plugin marketplace list` already shows `claude-mods`).
3. `claude plugin install <mod>@claude-mods --scope user` for each mod the User chose.
4. Done when `claude plugin list` shows each chosen mod enabled. The mods load in sessions
   started after the install, or after `/reload-plugins`.

## Update

Change the mod in the repository, raise `version` in its `.claude-plugin/plugin.json`, run
`claude plugin validate <mod folder>` and push. Then `claude plugin marketplace update
claude-mods` and `claude plugin update <mod>@claude-mods`.

## Remove

`claude plugin uninstall <mod>@claude-mods`. Remove the marketplace only when the User asks,
since mod-cache-watch comes from it too. The data in `~/.claude/usage-mods-harness/` stays until
the User deletes it.

## The originals (nhatanhai-*)

The unchanged originals (`usage-mods` 0.1.0, names prefixed `nhatanhai-`) are installed
from the local marketplace `nhatanhai-usage-mods` at
`C:/Users/DEV/.claude/local-marketplaces/nhatanhai-usage-mods/` for side-by-side use. They
are not Harness mods: the session-start check does not offer them.

- Keep one mod of each pair enabled (`mod-read-router` or `nhatanhai-read-router`, and so on):
  both of a pair act on the same events.
- While `nhatanhai-read-router` is enabled, a whole-file Read of a file over about 2,000
  tokens, `docs-harness/INDEX.md` included, returns Haiku notes instead of the file. Read
  Harness files in ranges (`offset` and `limit`, under 100 lines) or with `cat`; both pass
  whole.
- `nhatanhai-effort-optimizer` switches with `/effort`, which saves the level as the User's
  default for new sessions.
- Remove: `claude plugin uninstall nhatanhai-<name>@nhatanhai-usage-mods`, then
  `claude plugin marketplace remove nhatanhai-usage-mods` when none is left.
