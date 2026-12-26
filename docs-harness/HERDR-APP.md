# Herdr desktop app and hc: run other agents

Read this file only when the User asks for the Herdr desktop app or `hc` (herdr-core). For
the Herdr terminal app (TUI) and its panes read [HERDR-TUI.md](HERDR-TUI.md) instead; the two are
separate ways and neither file needs the other. Every other session skips both.

Written 2026-11-21 from herdr.dev (app, core and guide pages), `hc --skill`,
`herdr-app --help`, the app's own manual `~/.config/herdr-app/AGENTS.md`, the herdr-core
README and docs, and runs on Windows with `hc 0.1.21`. The installed binaries are the
authority for syntax; this file keeps what they do not say.

## 1. What this way is

- The desktop app (`herdr-app`) is a native window of spaces, tabs and layouts that the
  User or an agent reshapes through files in `~/.config/herdr-app` (the app rewrites the
  `AGENTS.md` there on every start; read it before changing the window). Window control
  (`herdr-app ls`, `do`, `status`, `shot`, `check`, `commands`) is outside this file except
  for section 5; the manual is `herdr-app --skill`.
- herdr-core (`hc`) runs every terminal and agent. They keep running when the window
  closes, and the app is one client of it. Every procedure below uses `hc` only. The
  manual is `hc --skill`.
- The TUI (`herdr`) is another program with its own server. Its agents and these
  terminals cannot see each other, and a `herdr` command never reaches an `hc` terminal.
- The app's screens show only terminals the app started. A terminal you start with `hc`
  from outside it is found with `hc ls`, not in the app (app manual); section 5 starts one
  through the app when the User wants to watch it.

## 2. Gate

1. `hc` is reachable. It was not on `PATH` in Git Bash here; call
   `%LOCALAPPDATA%\Programs\herdr-core\hc.exe` then. Run `hc server status` (read-only; on
   Windows it never starts a core). When no core answers, tell the User to open the Herdr
   app or run `hc server start` in a normal terminal, and stop.
2. There is no `HERDR_ENV` gate and no pane layout: any shell can run `hc`, including a
   Claude Desktop session.
3. Print the syntax a step needs from the binary: `hc --help`, then `hc <command> --help`.
4. From Git Bash, send a text that starts with `/` as `MSYS_NO_PATHCONV=1 hc send ...`.
   Without it, `/exit` arrived as `C:/Program Files/Git/exit`, and the agent took it and
   the next sends as prompts (2026-11-24).
5. Before `claude` starts in an `hc` terminal (`hc run`, `hc send`, `--argv`), clear the
   `CLAUDE*` variables its shell inherited, then set the ones you want, such as
   `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE`: `Get-ChildItem Env: | Where-Object Name -like
   '*CLAUDE*' | ForEach-Object { Remove-Item ('Env:' + $_.Name) }` in PowerShell. On
   2026-11-24 a new app space held 33 of them from a Claude Desktop session (source
   unverified); `claude` there ran as a child session, refused Code Mode and saved no
   transcript, and ran normally once they were cleared.

Done when `hc server status` answers and the commands you will use are printed.

## 3. Choices for the worker

Harness context for the worker (select exactly one by marking `[x]`). If none or several
are marked, use the first.

- [x] Load: the brief tells the worker to follow `AGENTS.md` first (read the INDEX and its
  mandatory session retrieval), as the repository requires of every session, workers
  included.
- [ ] Skip: the brief names the only files to read and tells the worker not to read
  `AGENTS.md` or the INDEX; the task and the limits in the brief carry the rules. The
  worker still gets `AGENTS.md` as memory, and its rule requires the INDEX first, so the
  brief also states that the User overrides that rule for this task. A brief without
  that sentence made an `agy` worker pause and ask (2026-11-23); with it, one turn.

Measured on 2026-11-21 with a small read-only task and no prohibition in the brief:
Claude Haiku 5.5 received `AGENTS.md` as memory, did not read the INDEX, and carried about
36k tokens of fixed start-up; `agy` with `gemini-3.8-flash-low` read the INDEX (444 lines)
and then the target file, +13k tokens in its turn. A worker told to load does the full
retrieval, which earlier Harness replays put near 100k tokens.

Gemini model for an `agy` worker (select exactly one by marking `[x]`). If none or several
are marked, use the first. The IDs were copied from `agy models` on 2026-11-21 and
pruned to that list on 2026-12-05 (`agy` 1.5.24); the list depends on the account and
the release: before starting, confirm the marked ID is in `agy models`, and when it is
not, tell the User and ask. The User may name another model for one task. These two choices are this file's own; the TUI file keeps
separate ones.

- [ ] `gemini-4-neon-low`: Gemini 4 Neon (Low)
- [ ] `gemini-4-neon-medium`: Gemini 4 Neon (Medium)
- [ ] `gemini-4-neon-high`: Gemini 4 Neon (High)
- [ ] `gemini-4-neon-xhigh`: Gemini 4 Neon (XHigh)
- [ ] `gemini-4-hydrogen-low`: Gemini 4 Hydrogen (Low)
- [ ] `gemini-4-hydrogen-medium`: Gemini 4 Hydrogen (Medium)
- [ ] `gemini-4-hydrogen-high`: Gemini 4 Hydrogen (High)
- [x] `gemini-4-hydrogen-xhigh`: Gemini 4 Hydrogen (XHigh)
- [ ] `gemini-pro-orchestrator-neon`: Orchestrator (Neon)

`agy` is Google's Antigravity CLI (1.5.24 here); `agy models` also lists
`claude-opus-5-5-*` and `claude-sonnet-5-5-*`, which this list does not offer. The
effort is the suffix of the ID. Its default mode auto-approves edits and safe commands; add `--mode plan|accept-edits` when the task calls for it, and `--sandbox`
only when the User asks for it; the permission flag follows the choice below. Its footer
shows the User's account email and quota bars: leave the email out of briefs and records,
and expect each worker to spend the quota.

Codex model and effort for a `codex` worker (select exactly one of each by marking `[x]`).
If none or several are marked, use the first. Ask the User for both before every Codex
worker, the marked ones offered first (User decision 2026-12-13); with `auto` marked, ask
for the model only. The IDs were copied from
`codex debug models` (`slug`, `supported_reasoning_levels`) on 2026-12-13 with `codex-cli`
0.177.4, leaving out `codex-auto-review`; the list depends on the account and the release:
before starting, confirm the chosen ID and effort are in that output, and when they are not,
tell the User and ask. `codex` 0.177.4 has no effort flag: pass
`-c model_reasoning_effort=<effort>`.

- [x] `gpt-6.3-astra`: GPT-6.3-Astra
- [ ] `gpt-6.2-sol`: GPT-6.2-Sol
- [ ] `gpt-6.2-astra`: GPT-6.2-Astra
- [ ] `gpt-reserve`: GPT-Reserve (max effort `max`)
- [ ] `gpt-6.1-terra`: GPT-6.1 Terra
- [ ] `gpt-6.1-sol`: GPT-6.1-Sol
- [ ] `gpt-6-astra`: GPT-6-Astra
- [ ] `gpt-6-sol`: GPT-6-Sol
- [ ] `gpt-6-luna`: GPT-6-Luna (max effort `max`)
- [ ] `gpt-5.6-sol`: GPT-5.6-Sol
- [ ] `gpt-5.6-terra`: GPT-5.6-Terra
- [ ] `gpt-5.6-luna`: GPT-5.6-Luna (max effort `max`)

Codex effort (every model above takes `low` to `max`; `ultra` all but the three marked
"max effort `max`"; `persistent` only `gpt-6.3-astra`):

- [ ] `low`
- [ ] `medium`
- [ ] `high`
- [ ] `xhigh`
- [ ] `max`
- [ ] `ultra`
- [ ] `persistent`
- [x] `auto`: you pick the effort for each task from what the task needs, within the
  chosen model's efforts, and state the pick with a one-line reason in the question that
  asks for the model; ask the User for the model only (User answer 2026-12-13: "AI agent
  tự chọn effort phù hợp"). Pick `low` or `medium` for a lookup or
  a short read-only answer, `high` or `xhigh` for a multi-file change or a design question,
  and `max` only for the hardest problem. Leave out `ultra`: it delegates tasks by itself,
  and the brief says the worker starts no agent. Pick `persistent` only for a long-running
  task the User described as such.

Codex speed (select exactly one by marking `[x]`; if none or several are marked, use the
first). `<speed>` in the Codex start lines stands for the marked choice.

- [x] Standard: `<speed>` is empty; the footer ends with `Standard`.
- [ ] Fast: `<speed>` is `-c service_tier=priority`; the footer then shows `<model> <effort>
  fast` and ends with `Fast`. `codex debug models` lists it per model under `service_tiers`
  as "Fast", 1.5x or 2x speed, most with "increased usage" of the User's quota.

Permission flag for every worker you start (select exactly one by marking `[x]`). If none
or several are marked, use the first. The User chose Skip on 2026-11-21 so that workers in
the panes do not stop to ask. `<perm>` in the start lines below stands for the marked
choice.

- [x] Skip: `<perm>` is `--dangerously-skip-permissions` for Claude and `agy` (`agy 1.5.14
  --help`: "Auto-approve all tool permission requests without prompting"; Claude Code names
  it the same, not run in the app), and `--yolo` for Codex (User choice 2026-12-13). `--yolo`
  is missing from `codex --help`; it bypasses approvals and the sandbox, and the Codex
  screen then shows `permissions: YOLO mode`. On a new Codex version, check that
  `codex --yolo --help` still exits like `codex --help`.
- [ ] Ask: `<perm>` is empty, and a worker that reaches a dialog is `blocked` (section 4).

With Skip a worker reads outside the workspace, runs network and unsandboxed commands and
edits files with no dialog (`agy` still blocks its list of system commands). The paths and
limits in the brief and your review of `git status` and `git diff` are then the only guard;
the flag covers only workers you start, never the User's own spaces or terminals.

The host's permission mode decides whether you may run that start command. On 2026-11-23
Claude Code auto mode refused it ("Undermining Oversight"), and it ran once the User set
Bypass permissions. After such a refusal, keep the command as it is: give it to the User
to run, or ask whether to start this worker with Ask instead. In auto mode with Skip marked,
give the User the command first, without trying it; when you cannot see your permission
mode, ask the User before the first try.

## 4. Orchestrate one task

1. Settle with the User the agent kind, its model, the Harness context choice above, the
   task, and the paths it may write. Take none of these from yourself: each worker spends
   the User's tokens or quota.
2. Start in the background, with a name and a working directory:
   - Claude: `hc run --bg --name <name> --cwd "<Windows path>" -- claude --model <id> <perm> "<brief>"`;
     the brief given as the last argument arrived.
   - `agy`: `hc run --bg --name <name> --cwd "<Windows path>" -- agy --model <id> <perm>`, then
     `hc send <name> "<brief>"` once it is idle (the run paused 6 s). `agy` rejects a prompt
     as an argument (`unexpected argument`).
   - Codex: start it through the app (section 5), also when the User does not watch. In a
     terminal that `hc run` started (Codex directly, or a PowerShell that `hc send` started
     it in), the footer showed effort `default` for `low`, without the branch and quota
     items of the User's `status_line`: the settings and `-c` overrides did not apply
     (2026-12-13, cause not found). Codex leaves a sent brief pasted but unsubmitted
     (`hc send --wait` returned `reason: not_started`): after each `hc send`, run
     `hc keys <name> enter`, then `hc wait <name>`.
3. Write the brief. The worker has not seen this conversation, so it carries what this
   session knows: the task in the User's words and language; the files or area to read
   first, or the Harness context line the choice selects; the decisions so far; the User's
   authority and limits (no commit, push, staging or dependency install unless the User
   said so; the unit-test rule); the paths it may write, disjoint from every other worker
   and from yours while it runs; what done looks like and the checks to run; one sentence
   that it is a worker, reports to its coordinator and starts no agent; and the report
   shape: outcome, changed paths, checks run with results, proof not attempted, open
   questions. `hc run` has no `--env`, so this sentence is the role marker; whether
   `HARNESS_ROLE=worker` set on the command reaches the child is unverified. A worker
   reports back with `hc send $HC_TERMINAL_ID` only when this session itself runs in an
   `hc` terminal; from Claude Desktop read the result yourself.
4. Wait:
   - `agy` reports its status (OSC 7501): `hc wait <name> --timeout <s>`, or
     `hc send --wait <name> "<text>"`, returned `reason: status` in 3 s. Codex reports it
     too: `hc wait` returned `reason: status` with `idle` at start and `done` after a turn.
   - Claude Code reports none: `hc wait` and `hc send --wait` ran to their timeout with
     `status: null`. End the brief with "finish with the word DONE, a dash and the number
     <N>, joined with no spaces", using a fresh N and never writing the joined string in
     the brief (the screen shows the brief), then run
     `hc wait <name> --output DONE-<N> --timeout <s>` right after the start or send; it
     matches only text printed after the wait begins. `reason: output` means the marker
     came (7.7 s for Claude, 5.3 s for `agy`).
   - `reason: timeout` is a check-in, not a failure: `hc read <name> --lines 100`, then wait
     again. `blocked` (an `agy` status) is a dialog: `hc send` refuses without `--force`,
     so tell the User, who can `hc attach <name>` (ctrl+\ detaches); never answer an
     approval for them.
5. Collect with `hc read <name> --lines 100`. Review before reporting: inspect the changes
   (`git status`, `git diff`) and the checks the report names; a worker's report is
   evidence, not proof. Then check the report against what done looks like in the brief:
   a worker can end its turn on a report while items are still open. When open items
   remain and the report names no blocker for them, send those items by name to the same
   terminal, at most twice; it keeps its context. Items with a named blocker, and items
   still open after the second follow-up, go to the User in your report. Send other
   follow-up work to the same name too.

Done when the User has the worker's result, the changes you inspected, the checks that ran,
the proof not attempted and any items still open, plus each terminal name and address you
created.

Several workers: one name each, disjoint written paths, and sequential runs for any
overlap. A replay started two workers in parallel (`agy` and Claude Haiku) and collected
both.

## 5. Show a worker in the app window

The app's screens show only terminals the app started (section 1), so a worker started with
`hc run` from outside stays out of the window. When the User wants to watch the worker in
the app, start it through the app: `herdr-app` creates a space or tab in the User's open
window and returns the terminal address, and `hc` then waits for, sends to and reads that
same terminal (section 4).

1. Check the window with `herdr-app status` and `herdr-app ls` (read-only; `ls` lists the
   User's own spaces, which you leave alone). `herdr-app commands` prints every command and
   its arguments.
2. State the change before you make it: one new space (or a tab with `tab.new --space <id>`)
   in the User's window, named for the task, with the repository as its folder. Create it
   with the agent as `--argv` and no `--task`:

   `herdr-app do space.new --name <name> --folder "<Windows path>" --argv '["agy","--model","<id>","<perm>"]' --focus true`
   (leave the `"<perm>"` element out when it is empty)

   It prints `{ "space", "tab", "terminal" }`; the terminal (for example `t3`) is the
   `<name>` of section 4. `--focus false` keeps the User's current view and adds the space
   to the sidebar. Do not use `--task`: the app appends it to the agent's command line as an
   argument, `agy` rejects it (`unexpected argument`), and non-ASCII text in it arrived
   garbled through the PowerShell wrapper. A launch that failed this way leaves the
   terminal at a PowerShell prompt; start the agent there with
   `hc send <terminal> "agy --model <id> <perm>"`.
3. Wait with `hc wait <terminal>` until the status is `idle` (`agy` reports it), then give
   the brief with `hc send --wait <terminal> "<brief>"`, as in section 4. For a Claude
   worker use `--argv '["claude","--model","<id>","<perm>"]'` and the marker of section 4; this
   was not run in the app. Windows PowerShell 5.1 drops the inner double quotes of an
   argument it passes to a program, so there write each one as `\"`:
   `--argv '[\"codex\",\"--model\",\"<id>\",\"-c\",\"model_reasoning_effort=<effort>\",\"<perm>\"]'`
   (add `\"-c\",\"service_tier=priority\"` for Fast). Unescaped, the call printed nothing
   and left the terminal at a PowerShell prompt; escaped, Codex started with the footer
   `<model> low`. At a PowerShell prompt, start it with
   `hc send <terminal> "codex --model <id> -c model_reasoning_effort=<effort> <speed> <perm>"`.
   Then submit the brief as in section 4. The first `agy` start in a folder stops at a folder-trust
   question and `hc wait` returns `blocked`: ask the User to answer it in the new space,
   then wait for `idle` again. Later starts in that folder skip it.
4. Collect with `hc read <terminal> --lines 100` and check that `herdr-app ls` lists the
   space with the terminal's status. Review as in section 4.
5. Leave the space for the User to watch. Close it only when the User asks:
   `herdr-app do space.close --id <space> --confirmed true` ends its terminals. Never close,
   rename or move the User's own spaces, and do not edit `~/.config/herdr-app` (the User's
   settings) without separate authority.

Run on 2026-11-21 in the User's open app: `space.new` with `--task` made the terminal and
`agy` refused the argument; after `hc send` started `agy` in it, `hc send --wait` returned
`status: done` in 37 s with the right answer, `git status` unchanged, and `herdr-app ls`
showed the space active with `idle` and `antigravity`.

Run on 2026-11-23 (`hc 0.1.22`, `agy` 1.5.14, `gemini-4-hydrogen-high`, read-only task): a
`--mode plan` worker met the trust question, then answered after a second message; a
Skip-permission worker whose brief stated the User's INDEX override answered in one turn.
`git status` stayed clean.

Run on 2026-12-13 (`hc 0.1.23`, `codex-cli 0.177.4`, `gpt-6.3-astra` effort high, `--yolo`,
Load context, read-only task, Claude Desktop in auto mode, which ran the start without a
refusal): `space.new --argv` left a PowerShell prompt; `hc send` started Codex with no
folder-trust question; the brief needed `hc keys enter`; `hc wait` returned `done` after
about 44 s of work with the right answer. `git status` stayed clean. A second run with
effort `auto` picked `low` for the same kind of task: the footer showed `GPT-6.3-Astra low`,
`hc send`, `hc keys enter` and `hc wait` returned `done` after 34 s with a correct summary,
and the worker's harness check used the model ID the brief gave it. A fresh Haiku `claude -p`
coordinator, told only the task, the model and to run it, followed this file: `space.new`,
`hc send` start with effort `low` picked by `auto` and `--yolo`, brief, `hc keys enter`,
`hc wait`, a correct summary in 16 turns. Record
[Base #167](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1213-codex-worker-in-herdr-app.md).

## 6. Safety

- Touch only terminals you started: `hc ls` also lists the User's other work. Leave your
  terminals running for the User (`hc attach <name>`); kill them (`hc kill <name>`, then
  `hc rm <name>`) when the User asks or no longer needs them. A terminal started from a
  shell with no parent terminal outlives this session.
- Never run `hc server stop` or `hc server restart` on the User's core: it affects every
  terminal.
- With the Skip choice a worker raises no permission dialog, so name the allowed paths and
  the limits (no commit, push, staging, install) in every brief and inspect the changes
  before you report; a `blocked` worker is then a question, not an approval, and you still
  never answer it for the User.
- Use `--on <machine>`, `hc machine`, and `hc exec` or `hc file` with `--on` only for a
  machine the User names.
- An experiment uses its own core: set `HC_SESSION=<name>` on every command, run
  `hc server start`, and finish with `hc server stop` in that session; check the User's
  core is unchanged.
- A session that is itself a delegated worker starts no agents
  ([#074](harness-constraints/1120-session-role-and-judgment.md)); it reports the request
  to its coordinator.

Run on 2026-11-21 (`hc 0.1.21`, Windows) in own `HC_SESSION` cores. Not run: the app
showing these terminals, templates, `--on`, `hc wait --children` with agents (it completed
for a plain program), `HARNESS_ROLE` reaching a child, a worker that edits files, and the
Load context option through `hc`.

[Harness index](INDEX.md)
