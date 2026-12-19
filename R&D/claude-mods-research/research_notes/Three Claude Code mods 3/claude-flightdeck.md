# claude-flightdeck (scasella/claude-flightdeck): product, risk and fit

Read 2026-12-07/08; commit 626cc0b46d417f81bbff9f5ba3b49abaf8912a85 (2026-11-18, "Merge pull request #37 from scasella/release/0.6.2", tag v0.6.2), shallow clone at `<session scratch>/src/claude-flightdeck`; sources: repo files (paths below are relative to that clone), api.github.com/repos/scasella/claude-flightdeck (+ /commits, /releases, /contributors, /issues, /tags, queried 2026-12-07; no 403). Nothing from the repo was installed or run.

## 1. Product and architecture

### Takeaway
Flightdeck is a Claude Code "mod" (the in-process mods API: a `hooks/register.tsx` module that imports only from `claude-code`), not a classic shell-hook plugin. It draws a pane of 7 panels (main, architect, gate, agents, loops, receipt, log) plus a status-line string. In the source it is observe-only: every hook awaits `next(e)` and returns the result unchanged. It has no network, file, process or model-call code. It adds no text to the model context (no tool definitions, no injected prompt); the only model-visible-looking addition is a registered `/flightdeck` command. It is not CLI-platform dependent (no bash, python or POSIX use), so Windows is not a code blocker; Windows was not tested.

### Cited Findings
- Description (self-reported): "A Claude Code mod that puts a live agent dashboard in your terminal: context and cost, an advisor timeline, every permission check, and your subagents as cards or swimlanes. Every number comes from a real session event, and nothing leaves your machine." (README.md:8)
- Panels and their event sources (README.md:62-70, self-reported; matches the `on(...)` list in hooks/register.tsx:258-659):
  - main: model, effort, permission mode, request count, context gauge with compactions, cost and the first two rate-limit windows with reset countdown, last-request time to first token. Sources: `turn.step`, `session.measure`, `session.compact`, `$.session.usage()`, `classic.UserPromptSubmit`, `agent.spawn`.
  - architect: consults of an agent type or server tool matching regex `advisor|architect` (default, plugin.json userConfig).
  - gate: one cell per permission check (allowed, classifier/you, pending, denied) from `tool.check` settled by `tool.call`.
  - agents: cards of subagents with task, type, live context and output tokens, steps, clock, `max_tokens` flag; swimlanes beyond `maxCards` (default 3).
  - loops, receipt (last turn duration, agents, edits, errors, cost added), log (last 60 lines, register.tsx:`say`).
- Data sources are the engine's hook events and `$.session.usage()`; it does not read the transcript JSONL and does not call the API. "makes **no** network requests, runs no processes, reads and writes no files, stores nothing across sessions, and calls no model" (README.md:114; SECURITY.md:3). I grepped hooks/*.ts(x) for fetch, http, fs, child_process, process., exec, spawn, Bun: no hit; the only import source is `claude-code` (register.tsx:1-2; rail.tsx:3; elapsed.tsx:3).
- Observe-only: README.md:102 "Every hook passes its event on unchanged: it never denies, rewrites or delays". Code check: `tool.check` returns `verdict` unchanged (register.tsx:480-499); `tool.call` returns `ran` (502-547); `turn.step` re-yields every chunk (`yield c`, 363-410); `agent.spawn`, `turn.complete`, `session.append`, `session.measure`, `session.compact` all `return next(e)`/`done`. Caveat: these hooks sit inside the request path (they `await next(e)` and do state writes around it), so a slow hook delays the call; CHANGELOG 0.6.2 itself reports a quadratic mask pattern that cost 1.6 s on 80,000 characters "inside the hooks a tool call waits on" (fixed in 0.6.2).
- Writes: only mod state atoms (`$.state`, ends with the session), status line (`$.ui.status`, register.tsx:161-174), a pane (`$.ui.*`), `$.ui.log` on a fault (register.tsx:~665), and the `/flightdeck` command (`$.command.register`, 259-263). No file, no settings write by the code. Config lives in `pluginConfigs["flightdeck@claude-flightdeck"].options` in user settings (README.md:129); the installer itself edits settings (marketplace + enabledPlugins), which is the Harness-relevant write.
- What it keeps in memory: tool name + path/command, first 70 chars of prompts, agent task and answer (400 chars), architect advice, all through `redact()` (hooks/core.ts:370-395; CHANGELOG 0.6.2 lists the masks). It reads the `/context` breakdown once per model via `$.session.usage({breakdown:'summary'})`, which includes memory-file paths, MCP tools, agents and skills names (README.md:111), but keeps only the compaction window.
- Local server / ports: none found in code (no listen, no http). A multi-session web view was proposed in PR #35 "Add a multi-session web view, plus secret-masking fixes" (2026-11-15, closed); only its masking fixes were ported (CHANGELOG 0.6.2); no server code is in HEAD.
- Windows: hooks/hooks.json is `{ "modules": ["./register.tsx"] }` (one TypeScript module, no shell command). CI runs only on ubuntu-latest (.github/workflows/ci.yml:25). README says it runs on "terminal, desktop app, VS Code, mobile" surfaces (README.md:92-96); no Windows statement either way. Requires Claude Code 2.1.289+ (README.md:20).
- Context load: plugin.json holds 12 userConfig options and one command. No skills, agents, MCP servers or tool definitions in the repo (22 tracked files; `git ls-files`).
- Not covered: cache state/TTL. grep for `cache`/`ttl` in hooks finds only token-usage fields (core.ts:523-528: cache read and creation tokens are added into per-agent "ctx"). README.md:121: per-agent figure is "ctx, not cost: the API has no per-agent cost". Cost shown is the whole-session cost from `$.session.usage().cost.usd` (register.tsx:~185 `costNow`).
- Install path (README.md:22-27): `/plugin marketplace add scasella/claude-flightdeck`, `/plugin install flightdeck@claude-flightdeck`. .claude-plugin/marketplace.json lists one plugin with `"source": "./"`.

### Inferences
- (Inference) Context-token cost to the model is about 0 tokens: the mod registers no tool, skill, agent or prompt text, and nothing in the code calls an append/system-prompt door. It does hook `session.append` (response door) but only reads and returns `next(e)`. A slash-command registration is probably not listed in the model's prompt; I did not verify this against the Claude Code mods docs. Needs a measured `/context` before and after install to confirm.
- (Inference) CPU/latency cost is the real cost: per tool call and per model step it does several `update` and `$.session.usage()` reads; the 0.6.2 quadratic-regex incident shows latency risk is real but small and now bounded.
- (Inference) Windows risk is low (pure TypeScript hook module, no shell), but the pane needs 144 columns to open by itself and the desktop app is described as a supported surface; the User's Windows desktop app and CLI are not named as tested.

### Gaps
- I did not run `claude plugin validate .` (rules forbid running anything from the repo), so "prints exactly what it hooks" is unchecked.
- Claude Code mods docs (claude.com/blog/claude-code-mods, code.claude.com/docs/en/plugins/mods/admin) were not read; the in-prompt cost of a mod's command registration is unverified.
- Not read line by line: the drawing functions (register.tsx ~700-1422) and tests; panel layout claims rely on README.
- No measurement of runtime latency overhead.

## 2. Maturity, license, risk

### Takeaway
Young (created 2026-10-02, about 9 weeks), fast-moving (9 tagged releases in 47 days), single-maintainer (63 of 67 contributions), 394 stars (2026-12-07), MIT, CI present, 64 tests. Last push 2026-11-19; nothing since except an open PR from 2026-12-02. Supply-chain: marketplace install of the repo head; version-pinning is possible only through the plugin version/tag, and I could not verify how Claude Code resolves it. API of the host (mods) is itself early-access.

### Cited Findings
- Repo (api.github.com/repos/scasella/claude-flightdeck, 2026-12-07): created 2026-10-02T17:23:13Z; pushed 2026-11-19T00:45:25Z; stars 394; forks 64; open_issues_count 2 (both are PRs, #33 "Close the pane from its own button" 2026-11-09 and #38 "Use plain English for dashboard copy" 2026-12-02); license MIT (SPDX); not archived; size 9315 KB (mostly docs/media).
- Commits: 68 returned by /commits?per_page=100 (full history; 100 not reached), first 7a98c71 "Flightdeck 0.3.0" 2026-10-02, HEAD 626cc0b 2026-11-19T00:45:15Z.
- Contributors: scasella 63, Alendro305 1, bhpdev1 1, prabhuSub 1, vihrea1337 1 (api /contributors, 2026-12-07).
- Releases: 9 (v0.3.0 2026-10-02 through v0.6.2 2026-11-19T00:45:33Z), tags v0.3.0..v0.6.2. Tag v0.6.2 is an annotated tag (object type `tag`, 5421ac9). plugin.json version `0.6.2` (.claude-plugin/plugin.json:3). Release target_commitish is `main`.
- Tests: tests/flightdeck.test.ts 1506 lines; 64 test declarations by grep (README.md:175 claims 65). CI (.github/workflows/ci.yml): `claude plugin validate .`, `claude plugin test .`, and `tsc` on Claude Code 2.1.289 and 2.1.309, `permissions: contents: read`, `actions/checkout@v7` and `setup-node@v7` pinned by tag, not SHA. TypeScript 7.0.2 pinned.
- Issues: 37 issues+PRs in total (api /issues?state=all, 2026-12-07). Real issues, all closed: #5 VS Code extension pane never renders; #6 pane width option; #9 context readout ignores autoCompactWindow; #8 resumed subagent stays done; #23 three hooks never run under the built-in guard (Team/Enterprise login); #28 0.6.0 pane disappears after a prompt (traced by a user to 0.5.1's `mono`, fixed 0.6.1). Each was fixed within days (CHANGELOG.md).
- Supply chain: install is `/plugin marketplace add scasella/claude-flightdeck` then `/plugin install flightdeck@claude-flightdeck` (README.md:22-27); marketplace.json `source: "./"` means the plugin is the repo itself. No lockfile and no runtime dependencies (22 files; only `claude-code` import).
- Security policy: SECURITY.md (5 lines) asks for private reports via GitHub; redaction patterns are tested (CHANGELOG 0.6.2: external contributor @ai94iq added more masks, #35).
- License text: standard MIT, "Copyright (c) 2026 Stephen Casella" (LICENSE:1-3).
- Reception: listed on statuslin.es (issue #7 "Flightdeck is listed on statuslin.es", 2026-10-18; badge README.md:6, self-reported); 394 stars and 64 forks; README cites claude-hud, zoetrope, ccusage as related (README.md:179-186). No independent review found (not searched beyond the repo).

### Inferences
- (Inference) Tracking: a marketplace add of a GitHub repo follows its default branch; whether Claude Code updates the installed copy only when `plugin.json` version changes, or on every head commit, is not established here. A pin to tag v0.6.2 (commit 626cc0b) would remove the drift, if the marketplace add accepts a ref; this was not verified.
- (Inference) The single maintainer plus rapid releases and an early-access host API means expect breakage on Claude Code upgrades (precedent: #28, 2.1.289/2.1.299 floors).
- (Inference) Open PR count of 2 and no open issues suggests the maintainer is responsive, but 19 days without a push (2026-11-19 to 2026-12-08) and a 2026-12-02 PR unmerged suggests slowing activity.

### Gaps
- No search outside the repo for blogs, HN or Reddit mentions; no independent review found.
- Not verified: how Claude Code resolves marketplace version/ref (pinning), and whether `plugin install` runs any code at install.
- The `Is there any possibalely add some feature?` issue and others were not read in detail.
- Stars/forks are the only popularity figures; no download counts.

## 3. Fit with this Harness

### Takeaway
Useful as a read-only monitor of native subagents (Agent tool) and permission checks, but it does not see the Harness's Haiku Code Mode workers (separate `claude` processes), does not show prompt-cache TTL, and its context gauge duplicates `/context` and the status line. Proposed verdict: **Borrow** (ideas), with an optional bounded Pilot only if the User wants a subagent view. Not Adopt: duplicates, a young single-maintainer mod, and a settings write needing the User's yes.

### Cited Findings
- Overlap with cache-watch (cache-watch.md:1-8): cache-watch shows cache state, TTL, cached tokens, keep/expired cost and a pre-expiry toast. Flightdeck has no cache TTL or expiry code (grep, section 1). Cost: both show cost; Flightdeck shows session cost and rate-limit windows; cache-watch shows next-request cost estimates. The two do not collide on files; both would add bands/panes above the prompt/pane area (not tested together).
- Overlap with `/usage` and `/context`: Flightdeck's context gauge, cost and rate-limit readings come from the same `$.session.usage()` the built-in commands use (README.md:111-112, register.tsx:`session.measure`). The unique parts are the live permission-gate strip, subagent cards/swimlanes with per-agent ctx/output tokens, and the turn receipt.
- Write surface: install edits the User's Claude Code settings (marketplace + enabledPlugins + optional pluginConfigs), which under #009 (docs-harness/harness-constraints/0822-user-authority-operation-gate.md) needs the User's yes for that action and per session; `docs-harness/claude-instructions/mods/README.md:9-12` says the same for mods. No repo files are written by the mod itself.
- Session retrieval impact: the mod loads no repo files and adds no instruction text, so INDEX session retrieval (steps 1-7) is unchanged; however `mods/README.md` session-start check would offer it if it were marked `[x]` there, which is a Harness change via improve-harness.
- Host coverage: Claude Code only (CLI, desktop, VS Code per README). Codex, OpenCode and Antigravity (the other 3 supported hosts) get nothing.
- Data leaving the machine: none claimed or found in code (no network); self-reported "nothing leaves your machine" (README.md:8) confirmed by grep. State holds redacted tool inputs in memory only.
- Governance: single maintainer, MIT, no lock on version; its hook code runs inside the User's sessions with access to tool inputs, prompts and answers (redacted before storage, but raw to the code).
- Harness workers: per `docs-harness/claude-instructions/research-subagents.md:23-40` the Haiku Code Mode worker is a separate `claude --model haiku` process (Terminal panel TUI per question, or `claude -p`, or Herdr), not an Agent-tool subagent.

### Inferences
- (Inference) The coordinator session's Flightdeck would NOT show a Haiku Code Mode worker: the worker is its own process with its own session and its own hook events; Flightdeck hooks `agent.spawn`/`turn.step` only for subagents inside the session that loaded it. A user-scope install would load Flightdeck inside each worker too, each with an empty dashboard; the worker's pane would only show its own context and cost. When the Harness uses the setting `Haiku Explore subagents` (the unchecked mode in research-subagents.md) the coordinator's Flightdeck would show them as cards.
- (Inference) For session-start context load: Flightdeck's value is a live ctx % gauge, which `/context` and the status line already give; it does not measure always-loaded Harness context (the >=25% cut goal) beyond what `/context` shows. It would not help to measure that goal.
- (Inference) Cost-sensitive User: the mod itself costs no tokens, but adds hook latency and a 66-column pane (needs a terminal of 144+ columns), and its per-agent figure is context, not cost.
- (Inference) Verdict Borrow: the ideas worth keeping are (1) a permission-gate summary per tool family, which could be mirrored cheaply from `search_worker_gate.py` denials; (2) per-subagent card of ctx and output tokens; (3) honest labelling of inferred vs measured readings (README.md:116-125); (4) a compaction-window-aware context gauge; (5) the redaction-before-store rule, linear-time (core.ts:370-395).

### Proposed verdict and test
- Verdict: **Borrow**. Reason: functional overlap with `/context`, `/usage` and cache-watch, no view of Code Mode workers, a settings-writing install of a head-tracking third-party plugin, and no Harness gap it uniquely fills.
- Optional bounded reversible Pilot, only if the User asks and says yes per #009: in one disposable session (not user scope), run `claude --plugin-dir <a pinned clone of tag v0.6.2>` with cache-watch unchanged (no settings edit, nothing persistent, close the session to remove). Run one task that spawns 3+ Explore/Haiku subagents. Pass criterion: (a) the cards show all 3 subagents with ctx and token counts matching `/context`/`/usage` within a few percent; (b) a `/context` taken before and after load shows 0 added tokens for always-loaded context; (c) no change to `git status` of the repo, or `~/.claude/settings.json`; (d) tool-call latency is not visibly worse. Fail on any of these.

### Gaps
- Not tested: Windows desktop app + CLI behaviour, interaction with cache-watch's band, with the `search_worker_gate.py` PreToolUse hook (a denied search would show as a "gate" denial), or terminal width of the User's setup.
- Not verified that `--plugin-dir` of a clone does not call any install-time script (code was read, no such script found; `hooks.json` lists only the module).
- No Harness-record check was made for any prior decision on Flightdeck (not searched in harness-improvements/ or R&D/ because the task is read-only and scoped to the external repo).
