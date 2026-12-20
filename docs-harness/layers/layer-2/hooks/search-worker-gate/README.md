# Hook: search-worker-gate — keep the Claude Code search gate installed

Applies to Claude Code sessions (a Claude model on the Claude Code CLI or desktop app)
when the activation checklist below is checked. Other hosts skip this file and keep the
written rule in
[research-subagents.md](../../../../claude-instructions/research-subagents.md).

## Activation (User-controlled)

Scope: claude-code

- [x] Enable search-worker-gate: check at session start that the PreToolUse gate is
  installed, and offer to install it when it is not

Toggle rules live in [hooks/README.md](../README.md) (Loading).

## What it installs

- [search_worker_gate.py](search_worker_gate.py), the canonical source. Copied to
  `.claude/hooks/search_worker_gate.py`. While research-subagents.md marks
  `- [x] Code Mode worker on`, it denies a main-session repository search and names
  the worker steps.
- A `PreToolUse` entry in `.claude/settings.json`, matcher `Grep|Glob|Bash|PowerShell`,
  command `python -I "$CLAUDE_PROJECT_DIR/.claude/hooks/search_worker_gate.py"`.

The gate lets these through: the worker (the
[worker script](../../../../claude-instructions/code-search-worker.ps1) sets
`HARNESS_SEARCH_WORKER=1`), subagents, searches of named files, listings under
`docs-harness/`, and paths outside the repository. Record
[Base #115](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1129-search-worker-gate-hook.md) holds the
design and replay proof.

## Install check

At the layers walk, from the repository root:

1. Run `python -I docs-harness/layers/layer-2/hooks/search-worker-gate/install_search_worker_gate.py --check`.
   It is read-only.
2. `STATUS: current`: nothing to do.
3. `STATUS: needs-install`: report the printed lines to the User and ask once whether
   to install. Name the two files it writes: `.claude/hooks/search_worker_gate.py`, and
   `.claude/settings.json` merged so other keys and hooks stay. Writing them needs the
   User's yes for this session, so keep both files unchanged until the answer.
4. On yes: run the same script with `--install`. It ends with a fresh check. Report the
   result and `git status --short` for `.claude/`. The gate takes effect at once in
   Claude Code 2.1.332; on an older version it may need a new session.
5. On no: continue with the written rule. The question is closed for this session.

Without Python 3: compare the two script files and the settings entry by reading them.
When that is not possible, report the gap and ask the User.

Exempt: the check and install runs, and reading this folder's files.

## Changing the gate

Edit `search_worker_gate.py` here first. Then run `--check`: `script: differs` shows
the installed copy is stale, and `--install` (with the User's yes) updates it.
Include the check result (current, installed, declined) in the session outcome summary.
