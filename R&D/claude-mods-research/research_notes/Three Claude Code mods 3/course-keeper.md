# course-keeper (chapati23/course-keeper): product, risk and fit

Read 2026-12-07 (shallow clone, nothing run) | commit `4609f7b822a0a8fb1318e2303296087c85b2af8b` (2026-12-07, dependabot bump, #47), plugin version 0.7.3 | sources: local clone `<session scratch>/src/course-keeper`, https://github.com/chapati23/course-keeper, GitHub API (api.github.com/repos/chapati23/course-keeper, /commits, /releases, /contributors, /issues, /tags; all answered 200, no 403).

## 1. Product and architecture

### Takeaway
Course Keeper is a Claude Code plugin written as a TypeScript "mod" module (not a shell hook). After each main-agent turn it forks the session's own model once, with no tools, and asks whether the turn broke a numbered rule in `VISION.md` or a standing instruction the User gave. A hit shows an alert card above the prompt. It never blocks, edits or stops the agent. Your discovery-pass claim is confirmed: per-turn check, alert on drift, model calls. One correction: the plugin does not make network calls of its own; every model call goes through Claude Code's `$.model` API, billed to the session credentials.

### Cited Findings
- Purpose and flow: "checks every turn ... against your project's rules"; check "asks the session's own model one question" ([README.md:7, :63](https://github.com/chapati23/course-keeper/blob/4609f7b822a0a8fb1318e2303296087c85b2af8b/README.md)). Self-reported.
- Without `VISION.md` it does nothing in that project ([README.md:53](https://github.com/chapati23/course-keeper/blob/4609f7b822a0a8fb1318e2303296087c85b2af8b/README.md)); `docs/reference.md:67` says the same for model calls.
- Registration: `hooks/hooks.json` is only `{"modules": ["./register.tsx"]}`. `hooks/register.tsx:1135` `register(on, options)` registers handlers for `session.start` (:1137, registers the `/course-keeper` command), `prompt.submit` (:1155), `turn.start` (:1176), `turn.complete` (:1182), `session.compact` (:1198), `command.run` for `course-keeper` (:1216), and `ui.render` for `AbovePrompt` (:1224). These are Claude Code plugin-module events, not PreToolUse/PostToolUse. There is no tool-call hook, so no Read/Grep or tool gating.
- Drift detection: `turn.complete` fires `void check($, 'turn')` only when `e.reason === 'answer'`, `!e.isAborted` and `e.agentId === undefined` (main agent only), not awaited (register.tsx:1182-1196). `check` calls `$.model.fork` (register.tsx:410) with `prompts/check.md`: "You have no tools here" ([prompts/check.md](https://github.com/chapati23/course-keeper/blob/4609f7b822a0a8fb1318e2303296087c85b2af8b/prompts/check.md)). Detection is an LLM judgement over the conversation, not file reads or diffs. README admits "A check reads only the conversation and the vision. It cannot read files or run commands, and it can be wrong" (README.md:116).
- Second model call: `prompt.submit` runs `notePrompt` for each person prompt of at least 12 characters, not starting with `/`, in a project with VISION.md. It calls `$.model.complete({ model: 'haiku', ... })` with `prompts/extract.md` (register.tsx:486-487; reference.md:68). This runs even when checks are off.
- Learn step: `/course-keeper learn` makes one fork, then up to 8 excerpt calls on the session model, each uncached (register.tsx:677, :815; reference.md:70, :76).
- Skipped sessions: `claude -p`, Agent SDK sessions, sessions driven by another session, subagents (README.md:115). Note the Harness search worker (`claude -p` or an interactive `claude --model haiku`) would be skipped or would need its own opt-in; the interactive TUI worker variant is a "person" session and would be checked if VISION.md exists in the worker's repo.
- Reads: `VISION.md` and optional `ANTI-PATTERNS.md` at the repo main-working-tree root (names configurable via `userConfig` `visionFile`/`antiPatternsFile`, `.claude-plugin/plugin.json`); symlinks leading outside the project are refused (reference.md:34). Also `${plugin.root}/prompts/*.md` and `plugin.json` (register.tsx:221, :889).
- Writes: "keeps the standing instructions and alerts of the last 20 sessions in its store, a file under your Claude Code configuration directory"; "never writes VISION.md" (README.md:106; reference.md:63, :72). Code uses `$.store.set/get/delete/keys` and `$.state` (register.tsx:105-209). It does not write settings.json or project files. Scope: install is user, project or local (README.md:22). `userConfig` values live in user settings and apply to all projects (reference.md:27).
- Context added per session: no tool definitions and no MCP server (no such field in plugin.json or hooks.json). The check prompt runs in a fork, not in the main thread. The only text that can enter the main context: a `/course-keeper` command listing in the slash-command menu (one name plus a one-line description, register.tsx:1139-1145), the "Tell the agent" note only on a click, and, at `/compact` only, extra summarizer instructions that keep standing instructions word for word (register.tsx:1198-1214).
- Size of what is sent per call: `prompts/check.md` 5,321 bytes, `extract.md` 1,049 bytes, `learn.md` 6,280 bytes (`wc -c`); at about 4 bytes per token, the check prompt is roughly 1.3k tokens plus the VISION text and the alert/instruction lists.
- Windows: the plugin is TypeScript run by Claude Code's own plugin runtime; `hooks/` holds `logic.ts`, `register.tsx` and tests, with no bash, python or POSIX calls. Paths go through `$.fs.read/stat` (register.tsx:221, :262). The words "Windows"/"win32" do not appear in the repo (grep, 0 files). `mise.toml`, `.github/ci`, and the `verify-course-keeper` skill use bash and mise; they are dev/CI tooling only. README says no plugin runs in WSL sessions (README.md:114).
- Install path: `/plugin install course-keeper --marketplace chapati23/course-keeper` (README.md:27); `marketplace.json` has `"source": "./"`, so the marketplace entry is the repo itself.
- Engine: requires Claude Code `>=2.1.323` (`plugin.json`); the plugin API is "early access and can change between releases" (README.md:112). This machine's `claude --version` printed 2.1.337 (checked 2026-12-07), so the version floor is met.
- Cost, from the docs: each check is a call on the session model that "reuses the session's prompt cache while that cache entry is still live"; after expiry or `/model` it "pays for the whole conversation again" (reference.md:76). The haiku call holds all of the User's prompt, so a long paste costs more.

### Inferences
- [Inference] Per-turn cost, cached: one extra input read of the whole conversation at cache-read price (about 10% of the base input price) plus about 1.5k to 2k uncached tokens (check prompt and VISION) plus a short output. Example, a 100k-token conversation: about 100k cache-read tokens plus about 2k fresh tokens per turn. Pre-check cost on the main session is roughly doubled cache reads; I did not measure it.
- [Inference] Cache lapse is the bad case: if the User pauses past the cache TTL, the next fork cannot hit cache and rewrites the full context at base input price. With a 100k conversation that is about one extra full-context pass for each idle gap. The fork shares the cache prefix only if the host builds the fork with an identical prefix (reference.md says it asks the API to do so; unverified here).
- [Inference] The haiku call per prompt is small: about 300 tokens of prompt plus the User's text; negligible in cost except for very large pastes.
- [Inference] Session-start context cost is about zero tokens in the main thread (command description only). The cost is per turn, not per session.
- [Inference] Windows should work because there are no POSIX dependencies in the runtime path, but nothing in the repo states or tests it. The repo's own end-to-end journeys use a desktop host script I did not run.

### Gaps
- I did not run the plugin, so the real number of model calls per turn, the cache-hit rate of the fork and the exact store path are unverified (the docs give no path; "a file under your Claude Code configuration directory").
- Whether this exact desktop app build exposes the plugin-module API (`modules` in hooks.json, `ui.render` AbovePrompt) was not tested.
- I did not read all 79 KB of `logic.ts` or the 222 tests; only the registration, check, notePrompt and compact paths.

## 2. Maturity, license, risk

### Takeaway
Very young, single-author, zero adoption: created 2026-11-20, 17 days old at read time, 0 stars, 0 forks, 0 releases, 0 tags, one human contributor. Quality signals in the repo are strong for its age (222 test cases, CI gate, secret scan, workflow linting, pinned actions), but nothing is versioned for a consumer: the marketplace tracks the default branch.

### Cited Findings
- Created 2026-11-20T09:22:30Z; last push 2026-12-07T10:01:11Z; default branch `main`; not archived ([API repo](https://api.github.com/repos/chapati23/course-keeper), read 2026-12-07).
- Stars 0, forks 0, open issues 0 (same API call). Issues and PRs: 45 items in total, of which 4 are issues and 41 are PRs ([API issues](https://api.github.com/repos/chapati23/course-keeper/issues?state=all&per_page=100)). The latest PR (#47) is a dependabot bump merged 2026-12-07.
- Commits: 39 listed (one page of 100, so total 39), the first on 2026-11-20 ("Add the glossary for course keeper") ([API commits](https://api.github.com/repos/chapati23/course-keeper/commits?per_page=100)).
- Contributors: `chapati23` 37 commits, `dependabot[bot]` 2 ([API contributors](https://api.github.com/repos/chapati23/course-keeper/contributors)).
- Releases: none (`[]`); tags: none (`[]`) ([releases](https://api.github.com/repos/chapati23/course-keeper/releases), [tags](https://api.github.com/repos/chapati23/course-keeper/tags)). `plugin.json` says `version 0.7.3`, but no tag marks it.
- License: MIT, "Copyright (c) 2026 the Course Keeper authors" (LICENSE:1-3; API `license.spdx_id` MIT). The plugin author field is a collective name, not a person.
- Tests: `hooks/logic.test.ts` (97 KB) and `hooks/register.test.tsx` (90 KB), 222 `test(`/`it(` lines by grep. Result unknown (not run).
- CI: `.github/workflows/ci.yml`, a classify-then-gate setup, gitleaks, actionlint, zizmor, markdownlint, pinned `actions.lock`, CODEOWNERS (`.github/CODEOWNERS`), dependabot, SECURITY.md with private reporting.
- Supply chain: `marketplace.json` plugin `source` is `"./"`; install by `chapati23/course-keeper` adds a git marketplace. [Inference] An update takes the branch head, not a tagged release; `claude plugin update` then pulls whatever is on `main`. The code runs inside Claude Code with the User's session credentials and can read the full conversation and `VISION.md`.
- Self-reported eval claims (not independently checked): "In a test on 2026-11-25, it ran twice on each of 8 turns that had been judged sound and raised no false alert" (README.md:116); check prompt header: on 4 failing turns the alert was raised 3 of 3 tries; on 8 sound turns, 2 tries each, 7 alerts: none false, 5 correct, 2 not judged (prompts/check.md header). Replays ran "on recorded sessions of one private project" (README.md:88). The ADR admits "How often the check is right is not measured yet (2026-11-20)" ([ADR 0001](https://github.com/chapati23/course-keeper/blob/4609f7b822a0a8fb1318e2303296087c85b2af8b/docs/adr/0001-alert-the-person-never-act-on-the-agent.md)).

### Inferences
- [Inference] The commit pace (39 in 17 days, one author, agent-assisted CI files "Seeded by ci-setup") suggests an active but single-maintainer experiment; bus factor 1.
- [Inference] The early-access plugin API is a stability risk: the maintainer's own text says it can change between Claude Code releases, so the plugin can break on a Claude Code update.
- [Inference] The risk of data leaving the machine is low beyond what Claude Code already sends: the extra calls go to the same provider under the same credentials. The plugin code itself makes no HTTP call in the paths I read (grep for fetch/http in register.tsx found none outside docs strings).

### Gaps
- No release or tag to pin. A pin would need a git commit SHA, and I did not check whether `claude plugin install` supports SHA pinning for a marketplace source.
- I did not audit all of `logic.ts` for network or file access; the grep covered `register.tsx` only. A full audit needs a full read of `logic.ts`.
- Star and adoption figures are 0 at read time; there is no external review to rely on.

## 3. Fit with this Harness

### Takeaway
Proposed verdict: **Borrow** (do not install now). The idea (check each turn against a User-owned vision file, alert, never block) maps well to `docs/raw-requirements/`, but the tool is a young single-author plugin that adds a model call every turn for a cost-sensitive User, expects a root `VISION.md` that this repo does not have, and tracks branch head. If the User wants a trial anyway, use the Pilot below.

### Cited Findings
- Overlap: Harness has no per-turn drift check; `docs/raw-requirements/` is the closest analog to VISION.md (a User-owned truth, agents must not edit it). Course Keeper also never writes VISION.md (reference.md:63), which matches the "agents must not edit" rule. The `harness-check` skill checks routing, not per-turn behavior.
- Write surface: a store file under the Claude Code config dir (last 20 sessions of alerts and instructions); no project file writes, no settings edits by the plugin itself. Install does change the User's Claude Code settings (enabledPlugins, userConfig, marketplace), so constraint #009 needs the User's yes per session ([#009](../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md) in this repo).
- Session retrieval impact: none. The handlers are `session.start`, `prompt.submit`, `turn.*`, `session.compact`, `command.run`, `ui.render`; there is no PreToolUse, so it cannot block or reroute Read/Grep or the session-start reads, and `search_worker_gate.py` is not affected. `prompt.submit` calls `next(e)` first and does not hold up a prompt.
- Interplay risk: the `prompt.submit` haiku call sees prompts, including the Harness's long start-of-session prompts, if a `VISION.md` exists (reference.md:68). Without a VISION.md the plugin does nothing, so the harm is limited to opt-in repos.
- Host coverage: Claude Code only (CLI, desktop app Code tab); VS Code shows no row; no Codex, OpenCode or Antigravity support; WSL sessions and cloud sessions not covered (README.md:113-115).
- Context load: about zero in the main thread at session start (command listing only); per-turn cost is outside the main context (a fork), but it spends tokens and cache reads every turn (see section 1).
- Data leaving the machine: only the same model provider; prompts to haiku and conversation copies to the session model. No third party seen in the paths read.
- Governance: record any adoption via `improve-harness`; the plugin keeps its own state outside the repo, so a Harness record would only need to name install scope, VISION file name and the off switch (`/course-keeper off`, `claude plugin disable course-keeper`; README.md:118-122). Workers: the plugin skips `claude -p` and subagent sessions, so it does not conflict with the Code Mode search worker rules (`research-subagents.md`), but a TUI worker run in a repo with a VISION.md would be checked.
- Existing mod pattern: the Harness already keeps one User mod (cache-watch@claude-mods), with install gated on the User's yes in `docs-harness/claude-instructions/mods/README.md`. Course Keeper is not the User's own mod, so it would not be listed there without a User decision.

### Inferences
- [Inference] Verdict Borrow because: (a) per-turn extra model call conflicts with the cost-sensitive preference; (b) no release/tag, branch-head tracking and early-access API raise upgrade and supply-chain risk for a 17-day-old repo; (c) the Harness has `docs/raw-requirements/` rather than a VISION.md, so the check would need a new file or a `visionFile` setting; and (d) the strongest ideas can be reused without the plugin.
- [Inference] Named ideas to borrow:
  1. Alert, never act: an ADR-style rule that a drift checker reports to the User and the User decides (ADR 0001); it matches the Harness `--findings` and "report drift, do not repair" pattern.
  2. Rules written as acts, not statements: "name the act that breaks the rule" with a replay test table (docs/writing-rules.md; README.md:81-88). This would sharpen rules in `docs/raw-requirements/` when the User writes them.
  3. A manual "check this turn against the requirements" command, run on demand instead of every turn: same prompt shape (`prompts/check.md`: no tools, one reply, `verdict: none` is the normal answer), zero cost until invoked.
  4. False-alarm memory with two-step confirm, and the compaction rule "keep standing instructions word for word" for the `/compact` prompt (`compact-before-task.md` already covers a similar need).
  5. Prompt-injection hygiene in the check prompt (material is data; the copy has no tools; do not repeat secrets).
- [Inference] If the User still wants the product, the least-cost Pilot is below.

### Pilot (only if the User says yes; bounded and reversible)
- Scope: one throwaway scratch repo outside `D:\repos\base-harness-repo` (for example under the scratchpad), local scope install, with a 3-rule VISION.md written for the test. No Harness repo file is touched.
- Steps: with the User's yes (#009), `claude plugin install course-keeper --marketplace chapati23/course-keeper` at local scope; record the commit SHA of the marketplace clone; run 10 turns, including 3 planned violations and 5 sound turns; read `/usage` before and after; then `claude plugin uninstall course-keeper` and remove the marketplace.
- Pass criterion: all 3 planned violations alert on the right rule number; 0 false alerts in the 5 sound turns; extra cost under 25% of the session's cost for the same 10 turns (from `/usage`, noting its figures are estimates); the plugin loads on this Windows host in the desktop app Code tab and the CLI; uninstall leaves `claude plugin list` without it. A fail on any item ends the pilot.
- Reversal: uninstall plus marketplace remove; delete the scratch repo; the store file lives under the Claude config dir and is removed by uninstall or by hand with the User's yes.

### Gaps
- Not verified: Windows runtime behavior, the real per-turn cost, the store path, and whether `userConfig` can point `visionFile` at a `docs/raw-requirements/` file (the path rule allows a relative path under the repo root, so likely yes; one file only, whereas raw-requirements is a folder).
- I did not read the User's docs/raw-requirements content, so the fit with its format (numbered rules) is not checked.
- A cost number in dollars needs the User's model, conversation size and idle pattern; not determinable from the source.
