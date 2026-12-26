# Search worker steps

Step files for the Code Mode search worker that
[research-subagents.md](../research-subagents.md) switches on. Nothing in this folder
loads at session start: before the session's first search, research-subagents.md sends
you to the one file of the marked worker host.

- [terminal-panel.md](terminal-panel.md): both Terminal panel hosts (TUI + `--resume`,
  and `-p` + progress lines), run through [code-search-worker.ps1](../code-search-worker.ps1).
- [herdr.md](herdr.md): one worker kept for the session in a Herdr app space.

## User decisions

- 2026-11-24: Haiku 5.5 for every search; on failure ask the User.
- 2026-11-25: the Terminal panel hosts, TUI first.
- 2026-11-28: the script starts the worker with `--dangerously-skip-permissions`.
- 2026-11-29: the host steps moved here so they load only when a search runs.
- 2026-11-29: reading or grepping inside one or two files the request names stays in
  the session with the worker on too.
- 2026-11-29: a PreToolUse hook enforces the switch in Claude Code; the script sets
  `HARNESS_SEARCH_WORKER=1` so the worker is not blocked.
- 2026-11-29: the gate's canonical source and installer live in
  `layers/layer-2/hooks/search-worker-gate/`; a session installs it only after the User's yes.

[Claude Instructions](../README.md)
