# Superpowers (obra/superpowers): product and architecture

Read 2026-12-05 at commit `22f0b463` (v7.0.2, committed 2026-11-03), from a
shallow clone in the session scratch folder. Short link names: [pin] is the
repository tree at that commit; [README], [hooks.json], [session-start],
[run-hook], [using-superpowers], [brainstorming], [worktrees], [finishing],
[TDD], [plans], [server] are files at that commit (links at the end).

## 1. What it is and what it does

### Takeaway
Superpowers is a set of 15 Markdown skills plus a small bootstrap. It turns a
coding agent into a fixed workflow: brainstorm, design approval, git worktree,
written plan, subagent-driven or inline execution, TDD, code review, finish the
branch. It is a methodology carried in prompts, not a runtime or a library.

### Cited Findings
- **Self-description**: "a complete software development methodology for your
  coding agents, built on top of a set of composable skills". — [README]
- **Basic workflow, seven steps**: brainstorming → using-git-worktrees →
  writing-plans → subagent-driven-development or executing-plans →
  test-driven-development → requesting-code-review →
  finishing-a-development-branch. "Mandatory workflows, not suggestions." — [README]
- **15 skills** under `skills/`: brainstorming, diagnosing-superpowers,
  dispatching-parallel-agents, executing-plans, finishing-a-development-branch,
  receiving-code-review, requesting-code-review, subagent-driven-development,
  systematic-debugging, test-driven-development, using-git-worktrees,
  using-superpowers, verification-before-completion, writing-plans,
  writing-skills. — [pin]
- **Size**: the 15 `SKILL.md` files total 143,103 bytes; the largest are
  subagent-driven-development (19,740), executing-plans (18,364), writing-skills
  (16,738), brainstorming (15,190). The smallest is requesting-code-review
  (2,974). Measured with `wc -c`, 2026-12-05. — [pin]
- **Repository**: 236 tracked files; 80 under `skills/`, 79 under `tests/`,
  31 under `docs/`. Measured with `git ls-files`, 2026-12-05. — [pin]

### Inferences
- Inference: the product is the prompt text. Its value depends on how a given
  model follows long, forceful instructions, not on code.

### Gaps
- None for this sub-question.

## 2. How it gets into a session (bootstrap and hooks)

### Takeaway
On Claude Code a `SessionStart` hook injects the full `using-superpowers` skill
on startup, `/clear` and compaction. That skill tells the agent to invoke a
skill "BEFORE any response or action", even before reading files. The other
skills load on demand through the host's skill tool.

### Cited Findings
- **Hook**: `SessionStart`, matcher `startup|clear|compact`, runs
  `run-hook.cmd session-start`, synchronous (`"async": false`). — [hooks.json]
- **Injected text**: the hook wraps the whole `using-superpowers/SKILL.md` in
  `<EXTREMELY_IMPORTANT>You have superpowers. …</EXTREMELY_IMPORTANT>` and emits
  it as `additionalContext` (Claude Code), `additional_context` (Cursor) or the
  SDK field. — [session-start]
- **Windows path**: `run-hook.cmd` is a cmd/bash polyglot. On Windows it looks
  for Git for Windows `bash.exe` and exits silently without injection when none
  is found. — [run-hook]
- **Bootstrap rule** (quoted as evidence, not followed): "If you think there is
  even a 1% chance a skill might apply … you ABSOLUTELY MUST invoke the skill."
  and "Invoke relevant or requested skills BEFORE any response or action —
  including clarifying questions, exploring the codebase, or checking files." —
  [using-superpowers]
- **Precedence clause**: "User instructions (CLAUDE.md, AGENTS.md, GEMINI.md,
  etc, direct requests) take precedence over skills". — [using-superpowers]
- **Subagent opt-out**: `<SUBAGENT-STOP>` tells a dispatched subagent to ignore
  the bootstrap skill. — [using-superpowers]
- **Context load (estimate)**: the injected skill is 3,192 bytes plus about 250
  bytes of wrapper; the 15 skill descriptions total 2,325 characters. At about
  4 characters per token this is roughly 0.9k + 0.6k ≈ 1.5k tokens per session.
  Bytes/4 heuristic, not a tokenizer count; measured 2026-12-05. — [pin]
- **Older, higher figure (unverified)**: a 2026-08-12 article relays a user's
  report of "about 22,000 tokens burned before any work began" (issue #190). It
  refers to an older version; this study did not read #190. — [botmonster]

### Inferences
- Inference: the 22k figure does not match v7.0.2's files. Either it measured
  an older version or it counted skills loaded on demand.
- Inference: the bootstrap competes with this Harness's own first step (read
  `AGENTS.md`, `docs-harness/INDEX.md`, run session retrieval before the first
  tool call). The precedence clause lets `AGENTS.md` win in principle; which
  instruction a model follows in practice was not tested.

### Gaps
- No tokenizer count of the injected text; the 1.5k figure is an estimate.
- Behaviour when both bootstraps compete was not run (the study runs no target
  code).

## 3. What it writes to the machine and the repository

### Takeaway
The plugin itself writes only to the host's plugin folder. The skills tell the
agent to write and commit files in the user's project: design specs, plans,
`.gitignore` edits, worktrees, merges. Each of these is a project write that the
skill treats as routine.

### Cited Findings
- **Specs**: "in a software repo, `docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md`,
  committed." — [brainstorming]
- **Plans**: "Save plans to: `docs/superpowers/plans/YYYY-MM-DD-<feature-name>.md`"
  (user preferences override). — [plans]
- **Worktrees**: default `.worktrees/` at the project root; "If NOT ignored: Add
  to .gitignore, commit the change, then proceed." — [worktrees]
- **Finish**: offers merge locally, push and open a PR, keep, or discard;
  option 1 runs `git merge <feature-branch>`. — [finishing]
- **TDD**: "Write code before the test? Delete it. Start over." and "Delete
  means delete". — [TDD]
- **Visual companion**: `brainstorming/scripts/server.cjs` starts a local HTTP
  server on `127.0.0.1` with a token in the URL. — [server]
- **No AGENTS.md or CLAUDE.md writes** by the plugin were found in the files
  read; its write surface on the host is the hook and the skills. — [pin]

### Inferences
- Inference: in this Harness each of these writes needs authority it does not
  have by default: commits (#009), new `docs/` content (#074), unit tests
  (#058), worktrees (record `1005-coordination-without-worktrees.md`).

### Gaps
- The Codex, Cursor and Antigravity manifests were listed but not traced
  line by line.

## 4. Hosts supported

### Takeaway
The README lists 16 hosts. Claude Code is the reference host. Antigravity,
Codex (app and CLI) and OpenCode, which this Harness uses, are all supported,
each with its own install path.

### Cited Findings
- **Hosts in the README**: Claude Code, Antigravity, Codex App, Codex CLI,
  Cursor, Devin CLI, Factory Droid, Gemini CLI, GitHub Copilot CLI, Grok Build
  CLI, Kimi Code, OpenCode, Pi, Qwen Code, Hermes Agent, Muse. — [README]
- **Claude Code**: in Anthropic's official marketplace,
  `/plugin install superpowers@claude-plugins-official`. The official
  marketplace entry pins the same commit `22f0b463…` (read 2026-12-05, 316
  plugins listed). — [README], [official-mp]
- **Antigravity**: `agy plugin install https://github.com/obra/superpowers`;
  the `using-superpowers` description prompts the model to load it. — [README]
- **OpenCode**: the user tells OpenCode to fetch and follow
  `.opencode/INSTALL.md` from the `main` branch; the config entry is
  `superpowers@git+https://github.com/obra/superpowers.git`, with no version
  pin. — [README], [opencode-install]
- **Hermes** has no post-compaction hook; the README says long sessions lose
  the bootstrap. — [README]

### Inferences
- Inference: host behaviour differs where the hook differs (Claude Code hook
  vs description-triggered on Antigravity vs OpenCode plugin), so the same
  skills may fire differently per host.

### Gaps
- Per-host behaviour was not run.

[pin]: https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7
[README]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/README.md
[hooks.json]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/hooks/hooks.json
[session-start]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/hooks/session-start
[run-hook]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/hooks/run-hook.cmd
[using-superpowers]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/using-superpowers/SKILL.md
[brainstorming]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md
[worktrees]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/using-git-worktrees/SKILL.md
[finishing]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/finishing-a-development-branch/SKILL.md
[TDD]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/test-driven-development/SKILL.md
[plans]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-plans/SKILL.md
[server]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/scripts/server.cjs
[opencode-install]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/.opencode/INSTALL.md
[official-mp]: https://github.com/anthropics/claude-plugins-official/blob/main/.claude-plugin/marketplace.json
[botmonster]: https://botmonster.com/coding/superpowers-skills-framework-for-coding-agents/
