# Vibe Check MCP (PV-Bhat/vibe-check-mcp-server): product and architecture

Read 2026-12-05 at commit `ed8452f` (2026-08-20, repo version 2.9.0). Sources: [repo] = https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1 ; files read from a `git clone --depth 1` in the session scratch folder. No install, build or run.

## 1. What it does and how

### Takeaway
A Node/TypeScript MCP server with five tools. The main tool, `vibe_check`, takes text the calling agent writes (goal, plan, user prompt, progress, uncertainties, task context) and sends it with a fixed "meta-mentor" system prompt to a second LLM. It returns that LLM's free text as the tool result. Nothing is enforced: the agent decides when to call it and whether to follow the answer.

### Cited Findings
- **Tools**: `vibe_check`, `vibe_learn`, `update_constitution`, `reset_constitution`, `check_constitution`. — [repo/src/index.ts:79-226](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L79-L226)
- **`vibe_check` description**: "Metacognitive questioning tool that identifies assumptions and breaks tunnel vision to prevent cascading errors". Inputs: `goal`, `plan` (required), `modelOverride`, `userPrompt`, `progress`, `uncertainties`, `taskContext`, `sessionId`. No `phase` field. — [repo/src/index.ts:82-140](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L82-L140), [repo/src/tools/vibeCheck.ts:5-17](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/tools/vibeCheck.ts#L5-L17)
- **System prompt** (the whole "interrupt" logic): a meta-mentor that should be "Gentle & Validating", "Sharp about problems", and choose between questions, guidance, validation or "a soft go-ahead with reminders of best practices". It contains no rule on YAGNI, minimal diff, scope or unrequested work. — [repo/src/utils/llm.ts:67](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L67)
- **Output**: the raw LLM text, passed through unchanged (`formatVibeCheckOutput` returns `result.questions`). No risk score, no traits, no block signal. — [repo/src/index.ts:535-537](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L535-L537)
- **Fallback** when the LLM call fails: four fixed questions, including "Is there a simpler approach that would meet the user's needs?". — [repo/src/utils/llm.ts:156-165](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L156-L165)
- **README claims** "Phase-aware prompts", "surfaces traits, uncertainty, and risk scores" and a "~10–20%" interrupt dosage (self-reported). The roadmap lists "Structured output … `{ advice, riskScore, traits }`" as future work, so it is not shipped. — [repo/README.md](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/README.md)
- **No server `instructions`**: the server declares only `capabilities: { tools: {} }`. The README tells the user to put "Call vibe_check after planning and before major actions" into the agent's system prompt. — [repo/src/index.ts:74-77](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L74-L77), [repo/README.md "Agent Prompting Essentials"](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/README.md)
- **Constitution**: in-memory per-session rule list (max 50, 1-hour TTL), appended to the prompt. README documents `rules`, code takes a single `rule`. — [repo/src/tools/constitution.ts:8-45](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/tools/constitution.ts#L8-L45), [repo/src/utils/llm.ts:74-75](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L74-L75), [repo/src/index.ts:282-297](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L282-L297)
- **`vibe_learn`** categories include "Complex Solution Bias", "Feature Creep", "Premature Implementation", "Overtooling"; the code marks them DEPRECATED. — [repo/src/utils/storage.ts:31-44](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/storage.ts#L31-L44)
- **Size**: `src/` is 1,814 lines of TypeScript (`wc -l`, 2026-12-05).

### Inferences
- Inference: "Chain-Pattern Interrupt" in this code is one LLM call with a generic coaching prompt. The phase awareness, risk scoring and dosage control in the README are not in the code.
- Inference: the tool sees only what the agent chooses to write into `plan` and `taskContext`. It has no file or repository access.

### Gaps
- Behaviour of the mentor LLM on real plans was not observed (static study; no server started).

## 2. What it installs or writes

### Takeaway
Run by `npx -y @pv-bhat/vibe-check-mcp start --stdio` or over HTTP on port 2091. Its CLI can write MCP entries into client configs, and the server writes history to the home folder.

### Cited Findings
- **Home-folder writes**: `~/.vibe-check/history.json` stores every `vibe_check` input and output (last 10 per session id), written in plain JSON on each call. `~/.vibe-check/vibe-log.json` stores `vibe_learn` entries. — [repo/src/utils/state.ts:8-58](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/state.ts#L8-L58), [repo/src/utils/storage.ts:6-7](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/storage.ts#L6-L7)
- **API keys**: read from the environment, the project `.env` in the working folder, or `~/.vibe-check/.env`; `install --local` writes `.env` into the working folder (mode 0600). — [repo/src/cli/env.ts:49-201](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/env.ts#L49-L201)
- **Client installers**: `install --client claude|claude-code|cursor|windsurf|vscode` merge an entry tagged `"managedBy": "vibe-check-mcp-cli"` with `.bak` backups. The `claude-code` adapter targets `%APPDATA%\Claude\claude_code_config.json` on Windows. — [repo/src/cli/clients/claude-code.ts:15-45](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/clients/claude-code.ts#L15-L45)
- **Hosts named**: Claude Desktop, Cursor, Windsurf, VS Code, plus any MCP client over stdio or streamable HTTP. — [repo/README.md](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/README.md)

### Inferences
- Inference: Claude Code reads MCP servers from `.mcp.json` or `~/.claude.json` (`claude mcp add`), not from `claude_code_config.json`, so the `claude-code` installer probably writes a file Claude Code ignores. Not verified by running it.
- Inference: to make the agent call the tool, the User must edit `CLAUDE.md`/`AGENTS.md` or another always-loaded rule file. That is a Harness write surface.

### Gaps
- Codex, OpenCode and Antigravity are not named. They all accept stdio MCP servers in general; per-host behaviour was not tested.
