# Claude Code mods wave 3: discovery and catalog

Read 2026-12-07. Main sources: GitHub web pages and api.github.com search endpoint (worked, no 403), claude.com mods launch post, awesome-claude-code-mods, web search. Repo facts come from README pages and the search API (created/pushed). Per-mod versions are mostly not published; "pushed" is the repo-level last push seen on 2026-12-07 and is not a per-mod commit date.

## 1. Where mods are published and the state of the mod API

### Takeaway
Mods are an official, GA-style feature since 2026-10-01 (Claude Code 2.1.287), not a niche. The ecosystem is huge: GitHub search shows about 2,900 repos matching "claude-mods" and an independent catalog counts 9,551 mods. Every candidate here ships as a Claude Code plugin marketplace repo. Wave 3 is therefore a sample chosen for relevance, not a complete list.

### Cited Findings
- Anthropic announced mods 2026-10-01: TypeScript functions that rewrite prompts, block/retry tool calls, approve permissions, redact output, add UI; shipped inside plugins; gallery is claude.ai/directory; mods are not sandboxed; built-in `sec-default` loads first on Team/Enterprise/managed settings; `/diff` is now a mod. (https://claude.com/blog/claude-code-mods, read 2026-12-07)
- Secondary coverage says the earlier "function hooks" early access ran in September behind an env var; one source says the repo still warns the API may change between releases. Sources conflict on dates (Sep 14 vs Oct 1). (web search results incl. https://thenewstack.io/anthropic-claude-code-mods-plugins/, read 2026-12-07; not opened directly)
- Independent catalog: 9,551 mods, scanned 2026-12-01, requires Claude Code 2.1.287+, "not an official Anthropic directory". (https://github.com/karanb192/awesome-claude-code-mods, 1,134 stars, read 2026-12-07)
- GitHub search "claude-mods" sorted by update: 2,894 results; topic `claude-code-mods`: 360 results. (https://api.github.com/search/repositories?q=claude-mods and ?q=topic:claude-code-mods, read 2026-12-07)
- Candidates in this note require Claude Code 2.1.287 to 2.1.332 (e.g. jquezada19 2.1.323+, agentic-dojo-kit 2.1.332+).
- Known repos from the prior study show no wave 3 updates: JohnnyVizz/claude-kit pushed 2026-10-12; nateherkai/claude-code-mods pushed 2026-10-02 (also holds Cache Keeper and Recording Mode, not on the exclusion list but dated October); jz-wilson/claude-mods pushed 2026-11-18 (before the 11-23 cutoff; README lists 12 mods incl. handoff, reflect, helper-desk, chat-inventory, replay-theater, cache-bar); Sagor31h2/claude-mods pushed 2026-11-15 (README lists input-router, subagent-model-selector besides effort-optimizer). (api.github.com repo: search, read 2026-12-07; README pages read 2026-12-07)
- cache-tax (karanb192) and lot-map (alexeyw) appear only as Featured entries in the awesome list; repo pages not opened. (https://github.com/karanb192/awesome-claude-code-mods, read 2026-12-07)
- Reception: only SEO-style guides found (kanaries, stationx, towardsdatascience); no Reddit or HN thread on mods located. Security study cited in coverage: 14 of 31 early public mods could execute host processes (secondary source).

### Inferences
- (Inference) With thousands of repos, quality is very uneven; stars are near zero for almost all new ones, so activity and README claims are weak signals.
- (Inference) Several mods overlap with prior-wave ones (cache warmers, handoff, context gauges); the genuinely new ground for harness work is plan/ticket/phase state, rule-drift checks and parallel-session coordination.

### Gaps
- No complete enumeration (9,551 mods); no per-mod version numbers or per-mod commit dates (READMEs do not show them); no source code was read, so "writes" are README claims only; no Reddit/HN/X reception found; mods.aidojo.si catalog not browsed; cache-tax, lot-map, usage-line, claude-side-chicks, herdr-aio not opened.

## 2. Catalog of new mods

### Takeaway
25 candidates below (23 with a README read, 2 from search metadata only). None is "updated" from the exclusion list. All are MIT unless noted. Highest harness fit: loopkeeper, course-keeper, tristanmuzzu session-map/plan-meter, jquezada19 ticket-phase/context-map, Kweiza flightdeck (coordination server), jonathansvedelius taskdeck/session-line.

### Cited Findings
Columns: C = created, P = repo last push (all read 2026-12-07 via api.github.com search or repo page). Harness relevance H/M/L.

| # | Name | Repo (https://github.com/...) | Ver | C / P | Stars | License | Author | What it shows or does | Writes / network / model calls (README claims) | Harness |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | loopkeeper (+7 add-ons: lk-agent-map, lk-token-budget, lk-handoff-guard, lk-attention, lk-where-am-i, lk-pr-watch, lk-secret-guard) | connectwithub/loopkeeper | n/s (CC 2.1.294+) | 10-12 / 12-07 | 1 | MIT per README (API: NOASSERTION) | connectwithub (unnamed) | Plan-keeping task loop (plan, validate, execute, verify, QA, ship) with approval gates, file budget, protected paths via hooks | `.claude/loopkeeper-review.jsonl`, decision log, `.claude/brain/` notes; reads git/gh; notify-send; no telemetry; model call per handoff / keep-warm press | H |
| 2 | course-keeper | chapati23/course-keeper | n/s (CC 2.1.323+) | 11-20 / 12-07 | 0 | MIT | chapati23 | Checks each turn against a project VISION.md, alert above prompt on rule deviation; never blocks | Stores standing instructions/alerts for last 20 sessions under config dir; model call per turn (session model) + haiku call per prompt >=12 chars | H |
| 3 | session-map, working-dot, plan-meter | tristanmuzzu/claude-mods | n/s (tested 2.1.319) | 11-07 / 12-06 | 0 | MIT | tristanmuzzu | Side pane: what Claude is doing, per-request cost, git state; sidebar working dot; context+plan limits line | Not stated | H |
| 4 | cache-status, context-map, usage-hp, ticket-phase, agents-panel, repo-diffs | jquezada19/claude-mods | n/s (CC 2.1.323+) | 10-19 / 12-07 | 0 | none listed | jquezada19 | Cache row, context gauge + pane, usage bars, 8-phase ticket bar (reads a user JSONL), running-agents pane, repo diffs pane | `~/.claude/metrics/cache-restarts.jsonl`; reads only for most; Recount button calls token-count API on press; gh/git polling; "no model call on its own" | H |
| 5 | session-line, taskdeck, passalong, env-preflight, aurora-backdrop | jonathansvedelius-maker/claude-mods | session-line 0.2.0, taskdeck 2.3.1, passalong 0.3.2, env-preflight 1.2.0, aurora-backdrop 0.5.0 | 12-02 / 12-07 | 0 | MIT | jonathansvedelius-maker | Context + task-list progress line; live deck of background work (subagents, shells) with context/cost per agent; handoff to fresh chat | Reads Claude's task folder in /tmp; pings 127.0.0.1 dev servers; handoffs in `~/.claude/handoffs`; "nothing phones home" | H |
| 6 | recap-box, roadmap-keeper, heartbeat, setup-check | duysqubix/claude-mods | n/s | 11-20 / 12-07 | 0 | MIT | duysqubix | Box with chat title, work stage, goal; reminders to update roadmap pages after commits/PRs; state frame; setup-repo drift line | Plugin store entries; README optional block edits `~/.claude/settings.json`; GitHub for installs | H |
| 7 | flightdeck (coordination layer) | Kweiza/flightdeck | plugin 0.62+ | 09-23 / 12-07 | 0 | MIT | Kweiza | Registers Claude Code and codex sessions with a self-hosted server: who claimed which paths, kanban board, landing lane, handoff skills | SessionStart/PostToolUse/SessionEnd hooks; `~/.flightdeck/*`; Docker + Postgres server; localhost HTTP; codex hooks.json; no model calls described | H (collision/worker state; heavy infra) |
| 8 | claude-kit (hooks that verify "done") | ku5ic/claude-kit | n/s | 10-01 / 12-07 | 2 | MIT | ku5ic | Rules as hooks on commands/edits/plans/subagent reports/stops; checks changes against project checks before "done"; 46-50 commands, `mods` dir, presets | `~/.claude/claude-kit.local.yml`, `.claude/scratch/`, `.claude/plans/`; Haiku run per repo, strict preset Haiku claim checker capped $1 | H |
| 9 | flightdeck (claude-flightdeck) | scasella/claude-flightdeck | n/s (CC 2.1.289+) | 10-02 / 11-19 | 394 | MIT | scasella | Live dashboard: context gauge, cost, permission-check cells, subagent cards/swimlanes, receipt, log | Observe-only hooks; session-memory only; config in `pluginConfigs` in settings.json; no network, no model calls (claims) | H (note: push 11-19, before cutoff) |
| 10 | modstage | qualixar/modstage | n/s (CC 2.1.287+) | 10-16 / 12-07 | 6 | MIT | Varun Pratap Bhardwaj (Qualixar) | Runs Codex/Grok/Antigravity/OpenCode etc. as steerable subagents inside Claude Code, approval inbox, file claims | `~/.modstage/`, `<folder>/.modstage/` (board, STATE.md), `~/.gemini/config/projects/` for Antigravity, tmp files; blocks Bash launch of tracked agent CLIs; localhost only; optional mesh mirror of file claims | H (multi-host worker state) |
| 11 | code-buddy (+ chat-sections, prompt-history mods) | yeschan119/code-buddy | n/s | 12-03 / 12-07 | 0 | MIT (API: Other) | yeschan119 | Always-on rules, 22 manuals, build-approval gate, risky-command guard, lesson memory; UI mods for sections/history | SessionStart/UserPromptSubmit/PreToolUse hooks; `~/.claude/code-buddy/gates/`, `.claude/lessons.md`, `~/.claude/rules/code-buddy-models.md`; ~8.8k tokens/session overhead (estimate) | M-H |
| 12 | dojo-dev-kit (panel-paquete mod) | linuxshark/agentic-dojo-kit | n/s (CC 2.1.332+) | 11-28 / 12-04 | 4 | MIT | linuxshark | Spanish kit for agent teams: plan to review to gate; side panel with phase/progress/alerts; hook blocks commit/push/deploy | Creates `.claude/dojo/`, adds up to 6 sections to CLAUDE.md, `.claude/estado-paquete.json`; panel off until project opts in | M-H |
| 13 | moka-harness (core, band-frame, agent-board, session-board, collision-guard hook, etc.) | varunmoka28/moka-harness | n/s | 11-15 / 12-07 | 0 | MIT (strict-guard Apache-2.0) | varunmoka28 | Marketplace of guard hooks, mods, working-style rules, pinned third-party plugins; multi-agent board mods | README: no plugin edits settings.json or CLAUDE.md; dispatch-router sends 4,000 chars of task text to api.typesafe.ai once a key is set | M-H (itself a harness-style repo) |
| 14 | ultramod (10 mods: usage HUD, receipt, undo guard, secrets, pinned rules, loop breaker, note-file check) | mertkayacs/ultramod | n/s (CC 2.1.287+) | 10-07 / 12-07 | 10 | MIT | Mert Kaya | HUD above prompt, per-answer receipt, rm -rf / reset guard with undo snapshots, pinned rules in system prompt | `~/.claude/pins.md`, project `.claude/pins.md`, git refs under `refs/worktree/ultramod/snapshots/`; no network, no model calls | M |
| 15 | triforce-mods (model-router, cache-keeper, session-capture, cerebro-panel, agy, mods-sync, context-weather, litedoc) | ChiefD425/triforce-mods | n/s | 12-06 / 12-07 | 4 | MIT | Fred Deichler | Effort router, handoff writers, sub-agent/swarm pane, Antigravity (agy) CLI dispatch, context line | `~/.claude/mods/model-router/`, handoff files, `~/.claude/mods/switches.json`; git pulls; runs agy | M (Antigravity link) |
| 16 | smarter-compact | ManyGlue0/smarter-compact | n/s (tested 2.1.310/2.1.333) | 12-03 / 12-03 | 3 | MIT | ManyGlue0 | Tools `context_status` and `compact_now` let Claude compact itself before idle cache expiry; toasts | Dev-mode writes types to `.claude-plugin/types/`; compaction = model call (inferred) | M |
| 17 | clawd-buddy-gauges | Vietanh2996/clawd-buddy-gauges | n/s | 11-25 / 12-03 | 8 | GPL-3.0 | Vietanh2996 | Pixel-crab band with CTX, 5H, 7D gauges, cache countdown, Compact button; desktop/VS Code only | Not stated | L-M |
| 18 | cmod (Claude Mod Manager) | heyJordanParker/cmod | n/s | 10-06 / 12-07 | 2 | MIT | heyJordanParker | Install/build/publish mods, sidebar session history, settings page, widgets; Herdr integration | Writes `~/.local/share/cmod/`, `~/.claude/keybindings.json`, user settings, enables marketplace auto-update; plain-text secrets file; `cmod serve` reaches other devices | M (touches Herdr, writes settings) |
| 19 | statusline (band) | mayoral/claude-mods | n/s | n/s | 0 | MIT | mayoral | Band above prompt: context bar, rate limits, git branch, lines changed, tokens, cost | Not stated | L-M |
| 20 | session-band (and savvy-flow skill) | JohnnyVizz/claude-kit | n/s | 10-04 / 10-12 | 469 | MIT | JohnnyVizz | Not wave 3 by date: listed only because the repo page shows session-band beyond savvy-progress | n/s | L (date out of window) |
| 21 | usage-line | sdcenter0/usage-line | n/s | 11-30 / 12-01 | 5 | MIT | sdcenter0 | Status row: context, plan usage, reset timers, git stats (search metadata only) | Not read | L |
| 22 | herdr-claude-context, herdr-claude-plan-usage, herdr-claude-accounts | gabriel-mend/* | n/s | 11-26 / 12-01 | 5 each | MIT | gabriel-mend | Herdr.app mods (topic `herdr-mod`), not Claude Code plugin mods; show context, plan usage, accounts (search metadata only) | Not read | M (Herdr app, per User glossary) |
| 23 | flaviomartil/personal-pin | flaviomartil/personal-pin | n/s | 12-05 / 12-07 | 10 | MIT | flaviomartil | Pins Artifacts and /rc to a designated account (search metadata only) | Not read | L |
| 24 | cache-tax | karanb192 (repo not opened) | n/s | n/s | n/s | n/s | karanb192 | Keeps prompt cache warm, estimates cold-send cost; Featured in awesome list | Warming spends tokens (catalog note) | L-M |
| 25 | lot-map | alexeyw (repo not opened) | n/s | n/s | n/s | n/s | alexeyw | Live map beside chat of tool calls, model requests, hooks as pulses; needs desktop/VS Code | Not read | M |

Row sources: README pages at the repo URLs above (read 2026-12-07); C/P/stars from https://api.github.com/search/repositories?q=claude-mods..., ?q=topic:claude-code-mods, ?q=claude+mod+context..., and the repo: query for known repos (all read 2026-12-07). Rows 24-25: https://github.com/karanb192/awesome-claude-code-mods (read 2026-12-07). Row 7 Kweiza was created 2026-09-23 (before 11-01) but pushed 12-07 with 307 commits.

Other noteworthy items seen, not catalogued: KROU4/claude-code-mod-showroom (preview catalog), timoncool/givememod (skill that builds mods, 9 stars), Singh-AP/awesome-claude-mods, YeonwooSung/my-claude-code-mods (770 stars, Apache-2.0), iamumeransari/claude-show-your-work (339 stars, image/video in terminal), amElnagdy/claude-arabic-bidi (75 stars, created 2026-11-30), torifo/skills-context-continuity (snapshot/restore sessions via hooks), ychampion/ystack, movsq/claude-side-chicks, zacdet/claude-mods (context theme + usage band).

### Inferences
- (Inference) "Updated" status: none of the 6 excluded repos got a major update after 11-23 per push dates; jz-wilson (11-18) is the nearest.
- (Inference) Rows 20, 22, 23 are weak candidates (date, host type, relevance).

### Gaps
- Versions are absent from nearly every README; per-mod last-commit dates unavailable (repo-level push only); star counts reflect 2026-12-07 snapshot; no source review, so write/network/model claims are unverified README claims; a few "n/s" fields.

## 3. Which candidates matter for harness development

### Takeaway
Top picks for a repo of agent instructions, skills, constraints and checks: (1) course-keeper, (2) loopkeeper, (3) jquezada19/claude-mods (ticket-phase + context-map), with tristanmuzzu/claude-mods and Kweiza/flightdeck next.

### Cited Findings
- course-keeper checks turns against a user-owned VISION.md and alerts without blocking; maps to "rule violations" display. (https://github.com/chapati23/course-keeper, 2026-12-07)
- loopkeeper enforces a plan-and-gates loop by hooks, with a file budget, protected paths and token budget add-on; maps to constraints, plan/task status, proof. (https://github.com/connectwithub/loopkeeper, 2026-12-07)
- jquezada19 ticket-phase reads a user-written JSONL (no writer shipped), context-map is read-only; maps to ticket/plan status and context load with low write footprint. (https://github.com/jquezada19/claude-mods, 2026-12-07)
- tristanmuzzu session-map/plan-meter and jonathansvedelius taskdeck/session-line show session/worker state and context load. (repo pages, 2026-12-07)
- Kweiza/flightdeck and moka-harness cover file-claim/collision and multi-agent boards (moka-harness includes a collision-guard hook name). (repo pages, 2026-12-07)

### Inferences
- (Inference) Prefer read-only, no-model-call mods (jquezada19, flightdeck by scasella, taskdeck) for cost-sensitive use; course-keeper and loopkeeper add model calls or hooks that gate tool calls.
- (Inference) Fit with this repo's Windows host is untested: triforce, modstage and loopkeeper add-ons use Linux tools (notify-send, tmp paths) or bash/python3.

### Gaps
- No replay or install was run; Windows compatibility not checked; harness fit judged from README only.
