# mod-effort-optimizer

New code in the `claude-mods` marketplace as `mod-effort-optimizer@claude-mods`; the idea comes from the
Effort Optimizer of `usage-mods` 0.1.0 by Nhật Anh AI. The study and the measurements behind it are in
[R&D/usage-mods-research/](../../../R&D/usage-mods-research/); the live test of the originals against
this build is in
[live-tests/2026-12-11/](../../../R&D/usage-mods-research/live-tests/2026-12-11/README.md).

A judge model picks the effort (low to max, lower or higher than the session's) for each typed
prompt of three words or more. That turn runs at the pick and the status line shows it; the next
turn starts at the session's level again. It never runs `/effort`, never writes settings, and is
idle in workers, `-p` runs and subagents. It runs in the terminal and in the desktop app: the
desktop app is an SDK host, so `isInteractive` is false there and its prompts have kind `sdk`, as in a
`-p` run; a prompt counts as typed by a person when its kind is `composer` or `bridge`, or
`sdk` with a client surface attached (a `-p` run has none). The first skipped prompt of a
session is logged with its kind and surfaces, and `/mod-effort-optimizer` prints them.
The judge is Haiku at effort low until the User picks another:
`/mod-effort-optimizer judge <model|default>` and `judge-effort <level|default>`, kept for
every chat; a chosen judge that gives no answer falls back to Haiku. The judge call has no
time limit.

Source folder: `mod-effort-optimizer/` in `lxbachit03/claude-mods`. Log: `~/.claude/usage-mods-harness/`.

The User installed it on 2026-12-11 to try it. `/mod-effort-optimizer off` stops it;
`claude plugin disable mod-effort-optimizer@claude-mods` unloads it.

Every step below needs the User's yes for this mod in this session (see
[README.md](README.md)).

## Install

1. The repository `lxbachit03/claude-mods` is private: check access with
   `git ls-remote https://github.com/lxbachit03/claude-mods.git`. "Repository not found" means
   no access. Then stop and tell the User; the User signs in, never you.
2. `claude plugin marketplace add lxbachit03/claude-mods` (skip when
   `claude plugin marketplace list` already shows `claude-mods`).
3. `claude plugin install mod-effort-optimizer@claude-mods --scope user`.
4. Done when `claude plugin list` shows `mod-effort-optimizer@claude-mods` enabled. The mod loads in
   sessions started after the install, or after `/reload-plugins`.

## Update

Change the mod in the repository, raise `version` in its `.claude-plugin/plugin.json`, run
`claude plugin validate mod-effort-optimizer` and push. Then `claude plugin marketplace update claude-mods`
and `claude plugin update mod-effort-optimizer@claude-mods`.

## Remove

`claude plugin uninstall mod-effort-optimizer@claude-mods`. Keep the marketplace: other mods come from it.
The data in `~/.claude/usage-mods-harness/` stays until the User deletes it.

## The original (nhatanhai-effort-optimizer)

On some machines the unchanged original (`usage-mods` 0.1.0) is installed from the local
marketplace `nhatanhai-usage-mods` for side-by-side use; `claude plugin list` shows whether it
is. It is not a Harness mod: the session-start check does not offer it. When it is installed:

- Keep one of the pair enabled: both act on the same events.
- The original switches with `/effort`, which saves the level as the User's default for new
  sessions.
- Remove: `claude plugin uninstall nhatanhai-effort-optimizer@nhatanhai-usage-mods`, then
  `claude plugin marketplace remove nhatanhai-usage-mods` when no `nhatanhai-*` mod is left.

[Claude Code mods](README.md)
