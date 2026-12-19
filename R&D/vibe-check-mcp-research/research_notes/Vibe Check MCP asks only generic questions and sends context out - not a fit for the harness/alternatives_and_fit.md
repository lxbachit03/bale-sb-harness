# Vibe Check MCP (PV-Bhat/vibe-check-mcp-server): alternatives and fit for this Harness

Read 2026-12-05. Harness baseline measured in `D:\repos\base-harness-repo` on 2026-12-05 (`git ls-files`, Code Mode search worker session `1ba324c7`). Target at commit `ed8452f`.

## 1. Harness baseline

### Takeaway
The Harness is a Markdown rule set (650 tracked files, 542 of them Markdown) with 23 skills mirrored in `.claude/skills` and `.agents/skills`. It has no MCP server configured. It already has a "smallest coherent change" rule, a unit-test authority rule, a same-vendor advisor option for coding sessions, and a working PreToolUse gate pattern.

### Cited Findings
- **Tracked files**: 650; Markdown 542, HTML 46, Python 25, YAML 22, JSON 9, PowerShell 3, PDF 1 (`git ls-files`, 2026-12-05).
- **SKILL.md files**: 46 = 23 in `.claude/skills` + 23 byte-identical copies in `.agents/skills` (worker, 2026-12-05).
- **MCP config**: no `.mcp.json` and no `mcpServers` entry in tracked files (worker, 2026-12-05).
- **Over-engineering rules**: `1120-work-shape-proof-completion.md:35` ("smallest coherent change"), `1115-unit-test-authority.md:17-18` (no unit tests without authority), `1120-session-role-and-judgment.md:41-42` ("create only the structure the change needs"), `goal-griller/SKILL.md:130-131` ("Do not expand scope without pausing"). No explicit rule against unrequested features, abstractions or refactors (worker, 2026-12-05).
- **Second-opinion mechanism already present**: coding sub-sessions may consult an Opus 5.5 advisor ("- [x] Advisor on"). — `docs-harness/claude-instructions/coding-sub-session.md`
- **Enforcement pattern already present**: `search_worker_gate.py` is a PreToolUse hook that denies calls and names the next step. — `.claude/hooks/search_worker_gate.py`, `docs-harness/layers/layer-2/hooks/search-worker-gate/README.md`
- **Hosts**: Claude Code, Codex, OpenCode, Antigravity (instruction folders `claude-instructions/`, `agy-instructions/`, skills `utilizing-tools-{claude,codex,opencode,agy}`).

### Inferences
- Inference: Vibe Check would be the first MCP server of the Harness, a new class of dependency (Node runtime, npm, API keys).

### Gaps
- Token cost of the existing over-engineering rules was not measured separately.

## 2. Closest alternatives

### Takeaway
For this Harness, the cheapest alternative is a sharper written rule in the existing constraint, plus the existing advisor option when a second opinion is wanted. Other tools studied in the same batch target the same problem with rules or skills instead of a second LLM.

### Cited Findings
- **Written rule in the Harness** (zero calls, every session): see section 1.
- **Same-vendor advisor**: `coding-sub-session.md` advisor (Opus 5.5) keeps the context inside Anthropic, unlike Vibe Check's Gemini default. — `docs-harness/claude-instructions/coding-sub-session.md`
- **Sequential Thinking MCP server** (reference server in `modelcontextprotocol/servers`): structured self-reflection by the same model, no second LLM, no data to another vendor. — https://github.com/modelcontextprotocol/servers/tree/main/src/sequentialthinking
- **Sibling studies in this batch** (2026-12-05): Superpowers, verdict Borrow ("YAGNI ruthlessly" not found in v7.0.2) — `R&D/superpowers-research/` (shared hand-over note); also running: andrej-karpathy-skills, code-simplifier, ponytail, agent-skills, anti-overengineering-mdc, boring-engineering (folders under `R&D/`, untracked).

### Inferences
- Inference: a rule or skill acts in every session and costs only context tokens; Vibe Check costs a tool call, an external LLM call and latency per check, and acts only when called.

### Gaps
- The other batch verdicts were not final when this note was written.

## 3. Fit checks (rnd step 4)

### Takeaway
Every fit check is negative or neutral. Nothing in the target is unique for this Harness except a short list of four questions.

### Cited Findings
- **Overlap**: covered by `#075` "smallest coherent change", `#058` unit-test authority, advisor option. Adds: an external second opinion on demand.
- **Write surface**: needs an MCP entry (`.mcp.json` or user config) and a rule in `CLAUDE.md`/`AGENTS.md` telling the agent to call it (no server `instructions`). Its CLI writes client configs and `.env`. — [repo/src/index.ts:74-77](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L74-L77), [repo/src/cli/env.ts:199](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/env.ts#L199)
- **Session retrieval**: does not block or reroute Read, Grep or session-start reads (it has no hooks).
- **Host coverage**: generic stdio MCP; Claude Desktop, Cursor, Windsurf, VS Code have installers; the `claude-code` installer path looks wrong (inference); Codex, OpenCode, Antigravity: not documented.
- **Context load**: five tool schemas, about 5.3 KB of source text in `src/index.ts:79-226`, roughly 1.3k tokens by a chars/4 estimate, in every session that loads the server. Not measured on a live client.
- **Data and supply chain**: agent text to Google AI Studio by default (or OpenAI, OpenRouter, Anthropic); plain-JSON history in `~/.vibe-check/`; npm latest 2.7.6 lags the repo's 2.9.0 security fixes; `npx -y` unpinned. Windows: runs on Node ≥ 20; Docker helper is bash.
- **License and governance**: MIT; one owner (94% of commits); maintenance mode since 2026-03-30.

### Inferences
- Inference: verdict Reject. A Borrow would take only the four fallback questions, which the Harness can write itself.

### Gaps
- Live context-token figure and real host behaviour were not measured (static study, no server started).
