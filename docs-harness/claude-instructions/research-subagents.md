# Searching through a Code Mode worker

Applies to every search of code or file content in the main session: finding files,
grep, tracing a flow, finding callers, or reading part of a file to find something
(small searches included while the worker is on). These stay in the session in both
modes: reading or grepping inside one or two files the request names, reading a file
in order to edit it, session-start retrieval and the harness check. The Code Mode
worker and subagents search with their own tools and start no worker; a session that
another session started follows this file like any main session.

## Search mode (User switch)

- [x] Code Mode worker on

Marked: before the session's first search, read the step file of the marked worker
host below and follow it for every search. Unmarked: research code in Haiku Explore
subagents (`subagent_type: Explore`, `model: haiku`, the marked effort, one
self-contained question each), after one question per task that names the model,
offers both efforts with the marked one first and states how many subagents; read the
results before relying on them. In Claude Code, while this box is marked, the
PreToolUse gate [search_worker_gate.py](../../.claude/hooks/search_worker_gate.py)
denies a main-session repository search; its reason names the way on. The
[search-worker-gate hook](../layers/layer-2/hooks/search-worker-gate/README.md) holds its
source and installs it with the User's yes.

## Effort (select exactly one by marking `[x]`)

If none or several are marked, use high. The worker takes `--effort high`, or `xhigh`
for "extra"; Explore subagents take `effort` the same way.

- [ ] Haiku 5.5, effort: high
- [x] Haiku 5.5, effort: extra

## Worker host (select exactly one by marking `[x]`)

If none or several are marked, use the first; on a host without the Terminal panel
tools, use Herdr. The worker is `claude --model haiku` with Code Mode, started without
Edit, Write, NotebookEdit and Agent.

- [x] Terminal panel, TUI + `--resume`: an interactive `claude` per question, in a tab
  the User watches; a follow-up resumes the same worker
  ([steps](search-worker/terminal-panel.md))
- [ ] Terminal panel, `-p` + progress lines: `claude -p` per question, the tab shows
  each worker step as a log line ([steps](search-worker/terminal-panel.md))
- [ ] Herdr app space: one interactive `claude` kept for the session
  ([steps](search-worker/herdr.md))

On no answer within the wait, a script error or two failed searches, ask the User
once: retry, switch host, use a Haiku Explore subagent (marked effort), or search here.
Leave the worker's tab or space open at the end of the session; the User closes it.
User decisions behind these switches are recorded in
[search-worker/README.md](search-worker/README.md).

[Claude Instructions](README.md)
