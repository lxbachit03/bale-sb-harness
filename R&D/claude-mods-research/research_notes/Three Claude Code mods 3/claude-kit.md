# claude-kit (ku5ic/claude-kit): product, risk and fit

Read 2026-12-08 (clone and API calls 2026-12-07/08), commit `11a3e4907f0c4d6db05a837a2b62cc3e51fea0e2` (2026-12-07T13:10:31+01:00, release 0.14.1), sources: shallow clone at `<session scratch>/src/claude-kit` (nothing run), https://github.com/ku5ic/claude-kit, https://api.github.com/repos/ku5ic/claude-kit (+ /commits, /releases, /contributors, /issues). All API calls answered 200 (no 403). Paths below are in the clone at that commit. "Self-reported" = the repo's own README/docs/ADR text.

## 1. Product and architecture

### Takeaway
claude-kit is one Claude Code plugin named `kit` (marketplace `ku5ic`), not a set of separate mods. It is a Go binary run from bash hooks on 14 hook events, plus 102 skills, 7 agents and a TypeScript "mods" module (status/rows/stats). The "done-claim verifier" is real but narrower than the discovery pass said: the Haiku claim checker is OFF by default, and when on (strict preset) it checks plans, subagent reports, scratch reports and posts, NOT the chat reply that says "done". "Done" itself is enforced by the Stop hook running the project's own checks on edited files. It blocks (sends Claude back), it does not just warn. It has no Windows support.

### Cited Findings
Parts of the kit (self-reported counts, verified by listing the clone):
- Hooks: `hooks/hooks.json:2-104` registers PreToolUse (`*`, Bash, Edit|Write|MultiEdit|NotebookEdit, Read|Grep, SubagentHandback, ExitPlanMode, `mcp__.*`), PostToolUse (Edit/Write, Bash, Read|Skill, ExitPlanMode), PermissionDenied, SessionStart (startup|resume|compact|clear, 45 s timeout), PreCompact, UserPromptExpansion, UserPromptSubmit, Stop (300 s), SubagentStop, SubagentStart. Every entry calls `${CLAUDE_PLUGIN_ROOT}/bin/kit hook <name>`.
- Skills: 102 `skills/*/SKILL.md` (99 without `user-invocable: false`): stack pattern skills, `audit-*` (15), `code-*` (10), `write-*` (11), `pr-*`, `meta-*`, `kit-rules`. README says 46 commands and 7 agents (https://github.com/ku5ic/claude-kit/blob/11a3e49/README.md, "Commands" table; self-reported). Agents in `agents/`: auditor, claim-checker, debugger, gatherer (haiku), plan-critic, researcher, tester.
- Mods: `mods/index.ts` registers precedence, session, stats, subagent-rows (userConfig toggles in `.claude-plugin/plugin.json`). Optional status line (off by default, `docs/configuration.md`).

Done-claim verifier, in order of what runs:
1. Stop hook `stop-dispatch` (`hooks/hooks.json:81-85`) -> `StopChecks` (`go/internal/hooks/stop.go:35-50`): when the turn created or edited files, it runs the project's own file-scoped checks (from pre-commit, husky, lefthook, CI configs) on just those files and blocks the stop on failure; a question-only turn costs nothing; one retry per failing check. If the turn ticked a plan's last step, it also blocks until `/code-review` ran since the last edit (`docs/guards.md`, `stop-checks` rule `plan-done`).
2. Claim verifier (`go/internal/claims/claims.go`): `Verify` (line 163) first settles bare references (`file:line`, path, SHA, backticked symbol) in the repo with no model (`refs.go:63`), flags findings whose "Evidence" names a read the session never ran, then sends the remaining declarative statements to `claude -p` (argv built at `claims.go:297-306`: `--restricted --permission-mode dontAsk`, read-only tools Read/Grep/Glob/WebSearch/WebFetch/ToolSearch plus `bin/kit read` for git/gh/glab, `--no-session-persistence`, `--max-budget-usd`, `--json-schema`, `--model haiku`).
3. Triggers (`go/internal/hooks/claims.go`, `docs/guards.md` row "verify-claims"): ExitPlanMode (plan), SubagentHandback / SubagentStop (subagent report, except plan-critic's and claim-checker's), a skill's report written to scratch, an MCP post, what `gh`/`glab` posts. Each statement is checked once per session; a confirmed one citing a file keeps its verdict across sessions while HEAD and the file are unchanged (ledger, `claimsledger.go`).
4. Input to the Haiku call: the session transcript as evidence (user prompts whole; tool calls and results, per-input cap 4000 B, per-result 20000 B, total `evidenceCap = 300000` B, oldest dropped first, items naming tokens from the text kept first) plus the text, max 40000 B (`claims.go:62-67`, `evidence.go:10-18`). Not the git diff. System prompt = `agents/claim-checker.md` body. Output: JSON `{ok, unsupported:[{claim, check}]}` (`claims.go:312-314`). Claim rules: memory of library/CLI behaviour is UNSUPPORTED; an earlier assistant reply is not evidence (`agents/claim-checker.md:16-18`).
5. Blocks or warns: blocks. The hook sends the text back once per plan/report ("send it again"; a post once per destination), then it goes through (`docs/guards.md`). A failed run sends the text back once for Claude to self-check and pauses the verifier one hour (cooldown, `claims.go:179-215`). A flagged statement seen again goes through and is scored in `claims.jsonl`.
6. Default state: `kit.yml:74-78` sets `claims: {model: haiku, timeout: 0, budget_usd: 1}`; `timeout: 0` = off. `presets/strict.yml` sets `claims.timeout: 240`. ADR 14 (`docs/adr/0014-...md`): with it off, "the claims hook checks nothing by default" and even the no-model chat-reply reference pass is off. ADR 8 (`docs/adr/0008-...md`): "Chat replies aren't checked at Stop, because a block there showed the user the reply twice"; a per-prompt instruction covers chat instead.
7. Cost per check: capped at $1 and 240 s per run (`kit.yml:74-78`, README "What it costs", self-reported). Actual cost per check is not published; cost is logged per run (`claudecli.Usage` -> `claims.jsonl`, `claudecli.go:100-112`). A typical cost cannot be determined from the source. Gap-fill (separate, ON by default) is a Haiku run capped at $0.50 per batch, cached per repo (`docs/configuration.md:27`; `go/internal/gapfill/ask.go:118`).

Reads and writes:
- Reads: the session transcript, repo files, the project's CI/hook configs, `~/.claude/settings.json` (`pluginConfigs`, `docs/configuration.md:47`), `~/.claude/claude-kit.local.yml` overlay.
- Writes: `~/.claude/logs/*.jsonl` (guards.jsonl, claims.jsonl; line cap 10000, `kit.yml:102`), a cache dir with per-session markers/ledgers (`go/internal/cache`), `.claude/scratch/` in the repo (kit steers temp files there; pruned after 30 days), downloaded binary under the plugin's `bin/`. It also runs formatters/fixers on edited files (`format.go`, README "Files formatted by your own fixers"). The kit does not edit settings.json itself; Claude Code saves `/config` rows under `pluginConfigs`.
- Network and model calls: binary + `.sha256` download from github.com releases (`bin/kit:120-135`, curl, https only, sha256 compared before exec); `claude -p` calls (gap-fill Haiku once per repo per config set; verifier only if enabled); verifier may use WebSearch/WebFetch (`agents/claim-checker.md:4`). `kit.yml` hardcodes `curl|wget` writes only into scratch.
- Added context per session (estimate, see Inferences): `kit-rules` SKILL.md 2,591 B whose text says "Read every file in this table as soon as this skill loads"; reference files total 41,086 B with SKILL.md (measured via `wc -c`); 102 skill descriptions = 14,547 chars measured; 7 agent descriptions 1,899 chars; plus `<repo-context>` block at SessionStart (`go/internal/hooks/context.go:42-130`), a system-prompt section and a per-prompt reminder (precedence mod, `plugin.json` `precedence: true`), a reply-length line per prompt, kit hook context on SubagentStart.
- Windows: README line 19: "no Windows support". README requirements: "macOS or Linux", needs `git`, bash, `curl`. `go/build.sh:26` targets darwin/linux x arm64/amd64 only. Release assets (api, 2026-12-07): darwin and linux binaries (7.5-8.3 MB each), their `.sha256`, and a chat zip. `bin/kit:15-18` maps only darwin* and linux* (else `os=$OSTYPE`), so Git Bash would look for `kit-0.14.1-msys-amd64`, which no release ships; `docs/guards.md:39`: on an unsupported platform "every guard is off" (fails open). No python3 dependency; bash is the dependency.

### Inferences (labelled)
- INFERENCE: forced context of the rules chain is about 41 KB = roughly 10k tokens (at ~4 bytes/token) in every session and every subagent, plus about 3.6k tokens of skill descriptions (14,547 chars / 4) in the skill listing, plus unmeasured per-prompt reminders. A fair estimate is 12-15k tokens of fixed load at start, then tens to a few hundred tokens per prompt. Not measured by a real session.
- INFERENCE: per-check cost for Haiku with up to 300 KB evidence (~75k tokens) could be a few cents to the $1 cap; a typical plan check likely stays well below the cap. Unverified.
- INFERENCE: the discovery pass's phrase "verifies done claims" is accurate only for the Stop gate (checks ran) and the strict-preset text verifier (plans/reports/posts); a bare "done" in chat gets no model check.

### Gaps
- No real session was run (rules forbid it), so token load and Haiku cost are estimates.
- Per-check cost distribution is not published anywhere I found.
- Whether Claude Code honors `modules` (TypeScript mods) in this Windows desktop build was not checked.

## 2. Maturity, license, risk

### Takeaway
Very young, single-maintainer, fast-moving: created 2026-10-01, 38 commits and 21 releases in about 10 weeks, 2 stars, 0 forks, 1 contributor, one open (Dependabot) issue. Strong test culture for its age (unit + e2e Go tests, CI lint/vet/deadcode). MIT. Supply-chain risk: installs track `main`; it downloads and executes a binary at session start.

### Cited Findings
- Created 2026-10-01T08:16:22Z; last push 2026-12-07T14:13:17Z; default branch `main`; not archived (api.github.com/repos/ku5ic/claude-kit, read 2026-12-07).
- Stars 2, forks 0, watchers 0, open issues 1 (same API call). The one open issue is #14, Dependabot "bump go.yaml.in/yaml/v3 from 3.0.5 to 3.0.6", opened 2026-11-05 (api .../issues?state=open).
- Commits: 38 (Link header `last` page 38 with per_page=1, 2026-12-07); contributors: 1, `ku5ic`, 38 contributions (api .../contributors). Shallow clone shows `git rev-list --count HEAD` = 1.
- Releases: 21 (api .../releases?per_page=100), latest v0.14.1 published 2026-12-07T12:15:09Z; v0.14.0 2026-12-03; v0.13.1 2026-11-24; v0.13.0 2026-11-22; v0.12.1 2026-11-17. Pre-1.0 and breaking changes happen per minor (ADRs per release in `docs/adr/`, 16 records).
- License: MIT, "Copyright (c) 2026 Sinisa Kusic" (`LICENSE`); API spdx `MIT`.
- Tests: `go/e2e/*_test.go` (about 30 files) and `go/internal/**/_test.go`, plus `mods/**/index.test.ts`; CI (`.github/workflows/ci.yml`) runs golangci-lint, `go vet`, deadcode, build, tests with ast-grep and ripgrep installed; the bashguard has replay and false-positive test data (`go/internal/bashguard/testdata/false-positives.jsonl`). Total 1,022 files in the clone.
- Self-reported security posture: `SECURITY.md` lists known gaps and says on 2026-11-11, 199 probe commands gave 105 blocks, 29 asks, 65 passes (self-reported). It also lists "The release workflow's actions on version tags, not commit pins."
- Supply chain: `.claude-plugin/marketplace.json` has `"source": "./"` with no ref/sha, so the marketplace entry points at the repo's default branch. `.github/workflows/release.yml` comment: "Installs track main, so until this finishes a freshly updated client finds no binary". `plugin.json` carries `"version": "0.14.1"` and `engines.claude-code >=2.1.323`. Binary is fetched from GitHub releases and checked against a `.sha256` in the same release (`bin/kit:120-135`); that proves integrity against truncation, not provenance (same host publishes both). Go deps: `mvdan.cc/sh/v3`, `go-toml/v2`, `go.yaml.in/yaml/v3`, `Masterminds/semver/v3` (`go/go.mod`); Dependabot weekly for gomod and actions (`.github/dependabot.yml`).
- The kit's own guard text says a kit bug fails open, and a missing binary turns every guard off (`docs/guards.md:39`).

### Inferences (labelled)
- INFERENCE: the version field in `plugin.json` likely makes Claude Code update only when the version string changes (per Claude Code plugin docs; not re-verified here), so branch-head tracking is bounded by the maintainer bumping the version. Either way the maintainer controls what runs on the User's machine on every update, with arbitrary-code hooks on 14 events, a 300 s timeout class, and a downloaded executable.
- INFERENCE: 2 stars and 1 contributor means no independent review and a high bus-factor risk; pace (21 releases in ~10 weeks) means rules and behaviour will keep shifting.

### Gaps
- No third-party audit or user reports found; star count too small to infer adoption.
- Not checked whether release binaries are reproducible from the source (nothing was built).
- GitHub release signing/attestations not examined beyond the `.sha256` assets.

## 3. Fit with this Harness

### Takeaway
Proposed verdict: **Reject installing; Borrow named ideas.** The kit cannot run on this Windows 11 host (fails open, so nothing useful), and where it could run it would collide with the Harness's own session retrieval, its constraint #075 and the search-worker gate. A few mechanisms are worth copying into existing Harness files.

### Cited Findings (facts) and fit analysis
- Host coverage: kit is Claude Code only ("The plugin runs in Claude Code only", README Requirements). The Harness supports Claude Code, Codex, OpenCode, Antigravity. Windows: not supported (README:19; `go/build.sh:26`; `bin/kit:15-18`).
- Session retrieval impact: `gate-dispatch` runs `rules-gate` on `PreToolUse` matcher `*` (`hooks/hooks.json:4-7`, `go/cmd/kit/hook.go:82`). `RulesGate` denies every tool call until `kit-rules` is loaded by the Skill tool or a Read of its SKILL.md (`go/internal/hooks/rulesgate.go:19-37`, `docs/guards.md` "rules-gate"); a compaction re-arms it. So the first Read of `docs-harness/INDEX.md` would be denied and rerouted to loading the kit skill first, and `harness_check.py --quick` (Bash) would be denied too. Session retrieval in `docs-harness/INDEX.md` steps 1-7 would be delayed by one deny turn per session and per compaction, and subagent/worker sessions too (subagents load it at SubagentStart).
- `Read|Grep` matcher also runs `guard-dispatch` (`hooks/hooks.json:16-19`): it blocks credential-file reads and nudges pattern skills. It overlaps with `.claude/hooks/search_worker_gate.py` (PreToolUse), which gates repo-wide search to a worker; two PreToolUse hooks on the same tools would both fire. The kit's `skills-nudge`/`adr-nudge` add text on first Read of mapped files.
- Overlap with constraint #075 (`docs-harness/harness-constraints/1120-work-shape-proof-completion.md`): the kit's Stop gate ("done means the checks ran after the last edit", `skills/kit-rules/SKILL.md`; `StopChecks`) and the strict verifier overlap proof and self-review before reporting done. The kit's proof is mechanical (project check commands, bare-reference resolution), the Harness's is procedural (inspect routes, metadata, links, diff; disclose unattempted proof). The Harness's `harness_check.py` already checks alignment.
- Write surface: kit writes `~/.claude/logs/`, a cache dir, `.claude/scratch/`, runs formatters on edited files, and downloads a binary into the plugin dir. Mod install changes Claude Code settings (marketplace add + plugin install; `/config` rows saved in `~/.claude/settings.json`): needs the User's yes per session (constraint #009, `docs-harness/claude-instructions/mods/README.md`). Its `guard-edit` also asks before the agent edits "a Claude Code settings file" or kit overlay, which touches how improve-harness could edit host files.
- Context load: about 12-15k tokens forced at start (estimate, Section 1) against a repo that already loads many Harness docs and has 66 SKILL.md files; the User is cost-sensitive. Added rule text also asserts "kit rules outrank harness defaults" (precedence, `plugin.json` `precedence: true`), a system-prompt section that can compete with AGENTS.md and INDEX.md instructions unless toggled off.
- Data leaving the machine: `claude -p` calls go to Anthropic via the User's own login (same provider already used), gap-fill sends CI/hook command text to Haiku once per repo, strict verifier sends session transcript excerpts up to 300 KB per check; the verifier may call WebSearch/WebFetch; binary download from github.com. No third-party telemetry found in the files read (not exhaustively searched; `golang.org/x/telemetry` is an indirect Go dep, `go.mod`).
- Per-turn model cost: with defaults, no extra model call per turn (verifier off); with strict, one Haiku run per new plan/report/post (cap $1 each) and per-turn bash hook about 25 ms (README, self-reported). Per-prompt hooks add reminder text every prompt.
- Governance: improve-harness requires a record and a fresh replay before "effective"; the kit's own rules (`kit-rules`, 8 reference files) would be a second, unrecorded rule source changing agent behaviour. Constraint #009 requires the User's yes to install; `claude plugin uninstall kit` is itself a listed known gap in the kit's guard (`SECURITY.md`).

### Inferences (labelled)
- INFERENCE: Pilot is not cheap to bound here: on Windows it would fail open with no effect, so a pilot would need WSL or macOS/Linux, a different host from the Harness baseline. A pilot would test the kit, not the Harness.
- INFERENCE: the rules-gate's deny-until-load behaviour is the biggest direct conflict with Harness session retrieval and the search-worker model; it could be disabled via `disabled_rules` but then the kit's core mechanism is off.
- INFERENCE: with defaults off, the verifier adds no value and costs no model calls; only the strict preset delivers the "verify claims" idea, and that preset also turns on guard_skills and weakened-check blocks that change agent behaviour broadly.

### Borrow: named ideas and target Harness files (if the User approves via improve-harness with a record and fresh replay)
1. No-model bare-reference check: resolve `file:line`, path, SHA and backticked symbols in a report before any model reads it (`go/internal/claims/refs.go:63`). Target: `harness_check.py --findings` (already checks improve-harness review findings; extend with the same reference resolution), owned by `.agents/skills/harness-check/`.
2. "Evidence names a read the session never ran" flag (`claims.go` `ungrounded`): a finding that cites evidence the session did not touch is sent back. Target: improve-harness review step and constraint #075 self-review wording in `docs-harness/harness-constraints/1120-work-shape-proof-completion.md` ("disclose unattempted proof").
3. "Done means the checks ran after the last edit": a rule that proof must come after the last edit. Target: #075 (`1120-work-shape-proof-completion.md`).
4. `shadow_rules`: log what a hook would have blocked and let the call through, to try a rule before it costs a turn. Target: `docs-harness/layers/layer-2/hooks/search-worker-gate/` docs and `.claude/hooks/search_worker_gate.py` for a shadow mode before enabling the block.
5. Fail-open with a cooldown and a "kit crash shown once" note for model-backed checks. Target: the same hook docs, as a design rule for any new hook.

### Gaps
- No replay of the kit on a supported host was run, so every context, latency and cost figure about live behaviour is a source-based estimate.
- Not checked: how Claude Code on Windows resolves `${CLAUDE_PLUGIN_ROOT}` with Git Bash (moot, since no binary ships for msys).
- Whether `.claude/hooks/search_worker_gate.py` and the kit's `guard-dispatch` would double-fire or conflict was inferred from the hook matchers, not tested.
- The exact current Claude Code behaviour for `version` pinning in marketplace plugins was not re-verified against its docs.
