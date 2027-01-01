# mod-login-watch

Warns before the claude.ai login ends, so the User can run `/login` in time. It reads
`claude auth status` at session start and every 6 hours, takes the earlier date when
Claude Code gives a range, and sends no model request. Using Claude Code does not extend a
login, so a mod that pings Claude would not help; only `/login` renews it.

- 7 days or less: a status line with the days left. 3 days or less: also a toast and a
  native notification, once a day per machine. No date to read: the status line says so.
- Plugin: `mod-login-watch@claude-mods`, user scope. It has no command and no options.
- Source: private GitHub repository `lxbachit03/claude-mods`, folder `mod-login-watch/`
  (the same marketplace as [mod-cache-watch](cache-watch.md)).
- A login that is gone is recorded under `losses` (time and last known end date) in
  `~/.claude/plugins/store/mod-login-watch_claude-mods-*.json`. A `/logout` counts too. A
  loss well before its `endsAt` points to a failed token refresh, not to the time limit.
- It warns only while a session is open.

Every step below needs the User's yes for this mod in this session (see
[README.md](README.md)).

## Install

1. The repository is private: check access with
   `git ls-remote https://github.com/lxbachit03/claude-mods.git`. "Repository not found"
   means no access. Then stop and tell the User; the User signs in, never you.
2. `claude plugin marketplace add lxbachit03/claude-mods`, or
   `claude plugin marketplace update claude-mods` when `claude plugin marketplace list`
   already shows it: an older copy does not list this mod.
3. `claude plugin install mod-login-watch@claude-mods --scope user`.
4. Done when `claude plugin list` shows `mod-login-watch@claude-mods` enabled. The mod
   loads in sessions started after the install, or after `/reload-plugins`. More than 7
   days before the end date it shows nothing; `claude auth status --text` gives the date.

## Update

Change the mod in the repository, raise `version` in its `.claude-plugin/plugin.json`, run
`claude plugin validate mod-login-watch` and `claude plugin test mod-login-watch`, and push.
Then `claude plugin marketplace update claude-mods` and
`claude plugin update mod-login-watch@claude-mods`.

## Remove

`claude plugin uninstall mod-login-watch@claude-mods`. Keep the marketplace: other mods come
from it.
