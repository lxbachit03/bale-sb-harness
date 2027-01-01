# mod-subagent-router

Harness build of Sub-agent Router from `usage-mods` 0.1.0 by Nhật Anh AI, in the `claude-mods`
marketplace as `mod-subagent-router@claude-mods`. The study and the measurements behind it are in
[R&D/usage-mods-research/](../../../R&D/usage-mods-research/); the live test of the originals against
this build is in
[live-tests/2026-12-11/](../../../R&D/usage-mods-research/live-tests/2026-12-11/README.md).

Haiku picks the model of a built-in subagent that nobody chose a model for. A model the caller or a
Harness rule sets is never changed. The pane closes on `/mod-subagent-router pane off`, which
leaves the routing on or off as it was. The mod writes no detail file: a card's Details
hold the run's facts (time, models, tokens, prices) and the subagent's own
response, cut to 4,000 characters.

Source folder: `mod-subagent-router/` in `lxbachit03/claude-mods`. Log: `~/.claude/usage-mods-harness/`.

The User installed it on 2026-12-11 to try it. `/mod-subagent-router off` stops it;
`claude plugin disable mod-subagent-router@claude-mods` unloads it.

Every step below needs the User's yes for this mod in this session (see
[README.md](README.md)).

## Install

1. The repository `lxbachit03/claude-mods` is private: check access with
   `git ls-remote https://github.com/lxbachit03/claude-mods.git`. "Repository not found" means
   no access. Then stop and tell the User; the User signs in, never you.
2. `claude plugin marketplace add lxbachit03/claude-mods` (skip when
   `claude plugin marketplace list` already shows `claude-mods`).
3. `claude plugin install mod-subagent-router@claude-mods --scope user`.
4. Done when `claude plugin list` shows `mod-subagent-router@claude-mods` enabled. The mod loads in
   sessions started after the install, or after `/reload-plugins`.

## Update

Change the mod in the repository, raise `version` in its `.claude-plugin/plugin.json`, run
`claude plugin validate mod-subagent-router` and push. Then `claude plugin marketplace update claude-mods`
and `claude plugin update mod-subagent-router@claude-mods`.

## Remove

`claude plugin uninstall mod-subagent-router@claude-mods`. Keep the marketplace: other mods come from it.
The data in `~/.claude/usage-mods-harness/` stays until the User deletes it.

## The original (nhatanhai-subagent-router)

On some machines the unchanged original (`usage-mods` 0.1.0) is installed from the local
marketplace `nhatanhai-usage-mods` for side-by-side use; `claude plugin list` shows whether it
is. It is not a Harness mod: the session-start check does not offer it. When it is installed:

- Keep one of the pair enabled: both act on the same events.
- Remove: `claude plugin uninstall nhatanhai-subagent-router@nhatanhai-usage-mods`, then
  `claude plugin marketplace remove nhatanhai-usage-mods` when no `nhatanhai-*` mod is left.

[Claude Code mods](README.md)
