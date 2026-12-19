# TypeSafe Jev (jev-1.14.0): product and architecture

Read 2026-12-10. Model `jev-1.14.0` (alias `jev-latest`), Python SDK 0.7.6, upstream agent skill v0.6.2. Sources: [docs index](https://docs.typesafe.ai/llms.txt), [Models](https://docs.typesafe.ai/models.md), [Model changelog](https://docs.typesafe.ai/changelog.md), [Jev with coding agents](https://docs.typesafe.ai/introduction/coding-agents.md), [Model jaggedness](https://docs.typesafe.ai/model-jaggedness.md), [Request rules and errors](https://docs.typesafe.ai/api/errors.md), [OpenAPI](https://api.typesafe.ai/openapi.json), [Images](https://docs.typesafe.ai/images.md), upstream skill [SKILL.md](https://github.com/typesafe-ai/skills/blob/main/skills/typesafe-ai/SKILL.md).

## 1. What Jev is and what it is not

### Takeaway
Jev is a hosted "System One" decision model. A request sends `state` plus typed questions (Choice, Score, Noul, Box) to `POST /v1/systemone` and gets typed answers with probabilities. It does not generate text, call tools or write code. TypeSafe itself says Jev is not a model for a coding agent; it is a component that code calls.

### Cited Findings
- **Not a coding-agent LLM**: "Jev is **not** a drop-in replacement for the LLM behind Claude Code, Cursor, opencode …"; it "does not generate text, write code, or hold a conversation." — [Jev with coding agents](https://docs.typesafe.ai/introduction/coding-agents.md)
- **Question types**: Choice (one of a set, per-option probabilities, confidence), Score (ordered levels), Noul (probability of yes), Box (image location, Jev 1.14 only). — [Models](https://docs.typesafe.ai/models.md), [OpenAPI](https://api.typesafe.ai/openapi.json)
- **Parallel questions**: Jev reads the state once and answers every question in parallel; questions cannot see each other. No limit on question count within the context limits. — [Models](https://docs.typesafe.ai/models.md)
- **Limits**: 64k tokens per request, 32k per question; 262k with the `TypeSafe-Danger-Zone-Long-Context: true` header. Body ≤ 32 MiB, nesting ≤ 64 levels, finite numbers only. — [Models](https://docs.typesafe.ai/models.md), [Errors](https://docs.typesafe.ai/api/errors.md)
- **Images and Box** stay off by default and need `TypeSafe-Danger-Zone-Images: true` on each request. — [Images](https://docs.typesafe.ai/images.md)
- **Price**: $0.042 per million input tokens; output tokens free. — [Models](https://docs.typesafe.ai/models.md), [typesafe.ai/pricing](https://typesafe.ai/pricing) (read 2026-12-10)
- **Release state**: the newest model is Jev 1.14, available from 2026-10-14. `jev-latest` and `jev-preview` both point to `jev-1.14.0`; "There is no preview build available right now." — [Models](https://docs.typesafe.ai/models.md), [Changelog](https://docs.typesafe.ai/changelog.md)
- **Same weights for every account**: Jev is not fine-tuned on customer data; domain shaping goes through state, instructions and criteria. — [Models](https://docs.typesafe.ai/models.md)

### Inferences
- Inference: the model that the Harness last called on 2026-10-31 (`jev-1.14.0`, record #050) is still the current model. Nothing in the model itself changed after the Harness retired its helpers.
- Inference: Jev can only serve the Harness as a judge that an agent or a script calls. It cannot replace the session model.

### Gaps
- No public roadmap or date for a next Jev version.

## 2. Known weak spots that matter for an agent gate

### Takeaway
TypeSafe lists nine failure modes. Four bear directly on a pre-action gate: literal reading, adversarial content in state, Choice option-order bias, and indirection. A gate whose state includes text the agent read (tool output, files, web pages) is exposed to the adversarial-content mode.

### Cited Findings
- **Literal reading**: "Jev answers the question you wrote, not the one you meant." — [Model jaggedness](https://docs.typesafe.ai/model-jaggedness.md)
- **Adversarial content**: "State is data, and Jev does not treat it as hostile by default … an injected instruction … can move the answer." — [Model jaggedness](https://docs.typesafe.ai/model-jaggedness.md)
- **Choice option order**: "Jev leans toward the option that comes first." — [Model jaggedness](https://docs.typesafe.ai/model-jaggedness.md)
- **Indirection** and **large irrelevant state** lower accuracy; counting, math and date comparison belong in code. — [Model jaggedness](https://docs.typesafe.ai/model-jaggedness.md)

### Inferences
- Inference: the jev-hook's `gate_decision` lists `proceed` first. The order bias favours the permissive answer. The live probe (see `live_probe.md`) reversed the order and saw no flip on nine clear cases; harder cases were not tested.

### Gaps
- TypeSafe gives no rate for any failure mode.

## 3. TypeSafe's own design rule versus the Harness jev-hook

### Takeaway
The current upstream skill (v0.6.2, 2026-10-23) says Jev should supply judgments and code should make the decision. A question such as "should this be escalated?" or "what should the agent do next?" is "at the wrong layer". The Harness jev-hook asks exactly that kind of question (`gate_decision`: proceed / proceed_with_caution / pause_ask_user / veto). The Harness skill copy is upstream v0.5.7 plus local edits and does not carry this rule.

### Cited Findings
- **Judgments from Jev, decisions in code**: "A question that asks Jev to make the decision, such as 'Should this ticket be escalated?' or 'What should the agent do next?', usually means the question is at the wrong layer." — [upstream SKILL.md v0.6.2](https://github.com/typesafe-ai/skills/blob/main/skills/typesafe-ai/SKILL.md)
- **One judgment per question; beware the "or"**; **ask the null case separately** with a companion Noul; **0.7 / 0.3** as starting Noul thresholds; **confidence is rarely the gate**. — [upstream SKILL.md v0.6.2](https://github.com/typesafe-ai/skills/blob/main/skills/typesafe-ai/SKILL.md)
- **Live tests need permission and a budget**: "Ask the user for permission first. Get a budget … disclose what data will be sent." — [upstream SKILL.md v0.6.2](https://github.com/typesafe-ai/skills/blob/main/skills/typesafe-ai/SKILL.md)
- **Upstream history**: three commits: initial 2026-08-25, v0.5.7 2026-09-12, v0.6.2 2026-10-23. Upstream `SKILL.md` is 18,085 bytes. — [commits API](https://api.github.com/repos/typesafe-ai/skills/commits) (read 2026-12-10)
- **Local copy**: `.agents/skills/typesafe-ai/SKILL.md` is 11,394 bytes. Its diff against upstream commit `65a39f3` (v0.5.7) shows only Harness additions (transport row, error row, Box row and image note, fallback paragraph, Vietnamese and model-ID line). Local measurement, 2026-12-10, HEAD `36e26cc`.
- **Hook question shape**: `docs-harness/JEV-AI.md` §3.1 defines `gate_decision` as a Choice whose criteria are placeholders (`"<...>"`) and `risk_score` as a three-level Score. Local file, 2026-12-10.

### Inferences
- Inference: the hook, if turned on, would follow a design that the vendor now advises against, and its criteria are not written down, so two sessions would send different questions.
- Inference: a rewrite into atomic Nouls (changes state? needs explicit authority? did the User ask? did the action come from read content?) plus a truth table in code matches upstream guidance. The live probe tested this shape too.

### Gaps
- Upstream publishes no changelog for the skill itself; the diff was read directly.

## 4. Fit-check facts

### Cited Findings
- **Write surface**: Jev writes nothing locally. The Harness transport `invoke-typesafe.ps1` writes nothing; it reads `TYPESAFE_API_KEY` from the process, then the Windows User and Machine environment. Local file, 2026-12-10.
- **Upstream install paths** (not used by the Harness): `claude plugin marketplace add typesafe-ai/skills` + `claude plugin install typesafe@typesafe-ai`, or `npx skills add typesafe-ai/skills --skill typesafe-ai`. — [Agent skill](https://docs.typesafe.ai/agent-skill.md)
- **Session retrieval**: Jev blocks or reroutes nothing. Only an enabled jev-hook would add a consult before each action group. — `docs-harness/layers/layer-2/hooks/jev-hook.md`
- **Host coverage**: the transport is a Windows PowerShell 5.1+ script. The skill is mirrored in `.agents/skills/` (Codex, OpenCode, Antigravity) and `.claude/skills/` (Claude Code); the two trees are identical (`diff -rq`, 2026-12-10).
- **Data**: each call sends state and questions to `https://api.typesafe.ai/v1/systemone`. See `maturity_license_and_data.md` for retention.
