# TypeSafe Jev: alternatives and fit for this Harness

Read and measured 2026-12-10 at `36e26cc`. Local sources: `docs-harness/JEV-AI.md`, `docs-harness/layers/layer-2/hooks/jev-hook.md`, `.agents/skills/typesafe-ai/`, `docs/raw-requirements/jev-ai/jev-ai.json`, records `harness-improvements/1031-jev-integration-reliability.md` (#049), `1031-retire-jev-helpers.md` (#050), `1031-retire-jev-skill-router.md` (#051), `1115-jev-trigger-and-fixture-cleanup.md` (#065).

## 1. How the Harness got to its current Jev footprint

### Takeaway
The Harness tried a wide Jev integration in September–October 2026 and has cut it back three times at the User's request. What is left is one transport script, a manifest, the skill, and a dormant hook. Jev runs only when the User asks.

### Cited Findings
- **Built**: skill `typesafe-ai` (commit `b12d405`), Jev helper and skill router (`2f2b7d5`), four "best practice" helpers (`c361f7f`), the layer-2 jev-hook gate (`fb3d6a8`), the manifest `JEV-AI.md` and `enhance-jev` skill (`1f7c868`). — `git log`, 2026-12-10
- **#050 (2026-10-31)**: retired the authority-precheck, ticket-triage and domain-freshness helpers; "The User selected disabling automatic `jev-hook` consultation." A live synthetic Noul call then took 483 ms on `jev-1.14.0`.
- **#051 (2026-10-31)**: retired the Jev skill router; native skill selection is used instead.
- **#065 (2026-11-15)**: "consult Jev only when the User asks for it"; deleted the router fixtures and the offline reliability check. Open item: "a fresh session showing that an agent no longer consults Jev unprompted" was not run.
- **Current footprint**: `JEV-AI.md` 4,915 bytes; `jev-hook.md` 3,650 bytes (checkbox unchecked); `SKILL.md` 11,394 bytes; `invoke-typesafe.ps1` 11,083 bytes, 282 lines; each mirrored under `.claude/skills/` and identical.

### Inferences
- Inference: each cut removed a Jev use whose value over the agent's own judgment was not shown. Nothing in the model or docs since then (model unchanged since 2026-10-14) answers that gap.

## 2. The User's raw requirements still ask for on-request Jev

### Takeaway
`docs/raw-requirements/jev-ai/jev-ai.json` requires a `JEV-AI.md`, use of the `typesafe-ai` skill, Jev as an assistant "khi tôi gọi 'Jev'", the transport script, and on-screen logging. Requirement 4 asks for a hook that triggers automatically when the User calls Jev and not otherwise; the current hook is a checkbox that, when checked, gates every action group. That mismatch was reported in #050 and is still open.

### Cited Findings
- **Yêu cầu 3**: "Jev như trợ lý của harness repo, khi tôi gọi "Jev" thì AI agent sẽ cùng với Jev để đưa ra các quyết định."
- **Yêu cầu 4**: "… tạo 1 folder "hooks" để auto trigger nếu user gọi "Jev", nếu user không gọi "Jev" thì không trigger. Đặt tên hook này là "jev-hook.md""
- **Yêu cầu 6**: "mỗi khi gọi API của Jev thì phải logging trên màn hình response cho user"
- **#050 Risks**: proposes replacing requirement 4 "with an optional, checkbox-controlled hook and on-demand Jev usage".
- **Ownership**: agents never edit `docs/raw-requirements/`; "The requirement wins until the User decides otherwise." — `docs/raw-requirements/README.md`

### Inferences
- Inference: removing Jev (Reject) would break requirements 1–3, 5 and 6 unless the User changes them. Turning the hook on for every action (Adopt) goes beyond requirement 4, which asks for a trigger only when the User names Jev.

## 3. Alternatives for the jobs Jev could do here

### Takeaway
For the gate job, the session model already applies #009 from its loaded context, and deterministic hooks already enforce the rules that matter most. Jev would be a second opinion on the agent's own description of its action. For judgments the User explicitly hands to Jev, Jev is the cheapest and fastest option available.

### Cited Findings
- **Session model + #009** (current): task authority is loaded at every session start (INDEX step 1). Cost: zero extra calls.
- **Deterministic PreToolUse hook**: the Harness already runs one (`.claude/hooks/search_worker_gate.py`, matcher `Grep|Glob|Bash|PowerShell`; `--check` gave `STATUS: current` on 2026-12-10). A rule hook sees the real tool input, adds no model call, and cannot be argued with by content.
- **Claude Code permission modes**: the host asks the User before risky tool calls; outside the Harness's files.
- **A second LLM judge** (Haiku subagent or `claude -p`): more expensive and slower than Jev. In the vendor's self-reported consistency test, `claude-haiku-5-5` and `claude-opus-5-5` at high reasoning changed decisions more often than Jev on borderline cases (Jev 4.0% average, LLM conditions 6.6%–20.9%). — [Self-consistency: choices](https://docs.typesafe.ai/cookbooks/consistency_choice_cookbook.md)
- **Jev inside a script-level hook** (not built): a PreToolUse script could call Jev on the real tool input without the agent's context cost. It would send every command and path to TypeSafe on a self-serve plan without zero data retention, and add 0.4–1.3 s per call (live probe). — [Legal](https://docs.typesafe.ai/legal.md), `live_probe.md`

## 4. Fit checks

### Cited Findings
- **Overlap**: #009 (task authority), #058 (unit-test authority), the raw-requirements rule and the search-worker gate cover every case in the live probe. Jev adds a typed, calibrated second opinion and a cheap on-request judge; upstream's design rules ("judgments from Jev, decisions in code", atomic Nouls, companion Noul, 0.7 / 0.3 thresholds) are missing from the local skill.
- **Write surface**: the transport writes nothing. Re-enabling or changing the hook edits `jev-hook.md` and `JEV-AI.md`, which goes through `improve-harness`. Jev never writes `AGENTS.md`, `CLAUDE.md`, settings or MCP config.
- **Session retrieval**: with the hook unchecked, nothing changes. Checked, the hook exempts session-start reads but gates every other Read, Grep and Glob behind a consult.
- **Host coverage**: the transport needs PowerShell; its registry lookup works only on Windows. The skill is present for Claude Code (`.claude/skills/`) and for Codex, OpenCode and Antigravity (`.agents/skills/`). The hook is agent-followed Markdown, so every host behaves the same and none enforces it.
- **Context load now**: the skill description is 662 characters (about 165 tokens) in each Claude Code skill listing; `JEV-AI.md` and the skill body load only on demand; the unchecked hook costs one checklist read at start. Checked, the hook would add about 700 tokens and one tool call per action group (`live_probe.md`).
- **Data and supply chain**: no package installed; raw HTTPS to `api.typesafe.ai`; data retained on self-serve plans; aliases move (`jev-latest`), so a pinned ID is needed for tuned thresholds. — [Models](https://docs.typesafe.ai/models.md)
- **License and governance**: closed hosted model, single vendor, MCA terms; skill and SDKs MIT.

### Inferences
- Inference: the best use for this Harness is what it has now, on request, with question design brought up to upstream v0.6.2. An always-on gate pays context, latency and a data flow for a second opinion that the probe did not show to differ from the first.

### Gaps
- No measurement of how often the session model misjudges an action that Jev would catch. Partly answered by `hard_case_pilot.md`: on 20 hard cases Jev caught nothing that Opus or Haiku missed, and missed 3 cases they got right.
- #065's fresh-session check (no unprompted Jev use) is still unrun.
