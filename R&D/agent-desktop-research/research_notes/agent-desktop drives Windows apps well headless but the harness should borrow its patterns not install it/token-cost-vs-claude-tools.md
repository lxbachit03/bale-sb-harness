# agent-desktop (vercel-labs/agent-desktop): token cost compared with Claude's own tools

Read 2026-12-06. Version read: `v1.4.0` (`43d839c`). Sources: target source and docs examples (counted with scratch scripts), Anthropic docs (raw pages), and the Harness's own measured browser study. **Tokens ≈ chars / 4** wherever this note converts characters; that ratio is a rule of thumb, not a tokenizer count. Every figure carries one type: **measured** (someone ran it and counted), **counted** (characters counted from source or docs, then ÷4), **estimate** (derived by this study), **docs** (Anthropic's published figure), **self-reported** (the vendor's own claim).

## Fixed load per session

### Takeaway

As a full MCP server, agent-desktop costs about 10.6k tokens of tool definitions before the first call, more than twice the computer-use toolset. In Claude Code, which defers MCP tools from other servers until ToolSearch, that cost mostly disappears. Used as a CLI, its fixed cost is the skill text the agent chooses to read (about 4–6k tokens).

### Cited Findings

- **agent-desktop `tools/list`**: 75 tools, about 42,450 chars minified ≈ **10.6k tokens** [estimate, ±15%]. Built by a static script that mirrors `catalog.rs` over the clap source (name, description, every property with type, help, enum, default). Largest tools: `desktop_cursor_overlay_enable` 2,352 chars, `desktop_wait` 2,166, `desktop_find` 2,103, `desktop_snapshot` 1,546. Median about 474 chars. Not measured from a running server. — [src/mcp/catalog.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/mcp/catalog.rs); [src/cli/mod.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/cli/mod.rs)
- **MCP `instructions`**: 1,108 chars ≈ **277 tokens** [counted]. — [src/mcp/mod.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/mcp/mod.rs)
- **Skills via `skills get`**: `desktop` 16,091 chars ≈ **4.0k tokens**; `windows` 8,299 chars ≈ **2.1k tokens** [counted]. — [skills/](https://github.com/vercel-labs/agent-desktop/tree/v1.4.0/skills)
- **Claude computer use toolset**: `computer_toolset_20260801` adds "about 4,500 input tokens" (about 4,590 on Sonnet 5, about 4,520 on other models); disabling zoom removes about 410. Older `computer_20251124` / `20250124`: system-prompt overhead 466–499 tokens plus about 735 tokens per tool definition [docs]. — [Anthropic computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool)
- **Claude built-in browser (`mcp__Claude_Browser__*`)**: about 20 tool definitions load in full in this Claude Code desktop session (not deferred); rough size ≈ 17–19k chars ≈ **4.5k tokens** [estimate from the definitions visible in this session, not measured]. The Playwright CLI sibling study measures this host directly.
- **Deferred MCP tools in Claude Code**: in this session, the Claude desktop computer-use MCP (about 24 tools) and other servers' tools appear as names only until ToolSearch loads them [observed in this session, not measured]. Checkly reports the same for Claude Code. — [Checkly, 2026-07-30](https://www.checklyhq.com/blog/mcp-vs-cli-token-efficiency/)

### Inferences

- On hosts that load every MCP tool up front (likely Codex, OpenCode and Antigravity; not checked here), agent-desktop's ~10.6k tokens sit in every session that has it configured, desktop task or not. A global MCP entry pays this cost everywhere.
- In Claude Code, the 75 names alone are on the order of 1k tokens [estimate].

### Gaps

- No running MCP server was queried, so `tools/list` is a reconstruction. The real figure needs `agent-desktop mcp` and a `tools/list` call, which the brief did not allow.

## Cost per action

### Takeaway

agent-desktop's text output is small per action (about 50–250 tokens for an action envelope) and grows with the number of refs a snapshot returns (about 28 tokens per ref). A screenshot costs about 1,000–1,800 tokens. For one look at a medium window, a scoped snapshot is cheaper than a screenshot; a large unscoped snapshot (100+ refs) costs about as much as two screenshots.

### Cited Findings

| Item | Chars | ≈ Tokens | Type | Source |
| :-- | --: | --: | :-- | :-- |
| Skeleton snapshot (docs example) | 333 | 83 | counted | [json-output.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/json-output.mdx) |
| One ref node in a drill (two-node example ÷ 2) | ~110 | ~28 | counted | same |
| Click envelope with disposition (docs example) | 491 | 122 | counted | same |
| Contract fixture, full click result | 984 | 246 | counted | [tests/fixtures/contract/actions-click.json](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/tests/fixtures/contract/actions-click.json) |
| `wait` result | 214 | 53 | counted | json-output.mdx |
| Error envelope | 465 | 116 | counted | json-output.mdx |
| `find` result | 248–252 | 62 | counted | json-output.mdx |
| Window snapshot fixture (6 refs) | 1,323 | 330 | counted | [tests/fixtures/contract/observation-window.json](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/tests/fixtures/contract/observation-window.json) |
| 31-ref drill | ~3,400 | ~850 | estimate (31 × 110) | — |
| Start menu, 114 refs (agy's count) | ~12,500 | ~3,100 | estimate (114 × 110) | [agy study §4.2](../../../agent-desktop-windows-research.md) |
| MCP result carries the envelope twice (text + `structuredContent`) | ×1–2 | ×1–2 | counted from source; client handling not determined | [src/mcp/call.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/mcp/call.rs) |

- **Screenshot tokens**: "roughly 1,000–1,800 input tokens each" for computer use; image tokens = ⌈w/28⌉ × ⌈h/28⌉; recommended 1024×768 or 1280×720; the API rejects rather than downscales oversized images [docs]. — [computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool); [vision](https://platform.claude.com/docs/en/build-with-claude/vision)
- **Worked sizes**: 1024×768 → 37×28 = **1,036 tokens**; 1280×720 → 46×26 = **1,196 tokens** [estimate by the docs formula]. 1920×1080 → resized to 1456×819 = **1,560** (standard) or **2,691** (high-res, Claude 4.7+); cap 1,568 tokens standard and 4,784 high-res [docs]. — [vision](https://platform.claude.com/docs/en/build-with-claude/vision)
- **Built-in browser, measured in this Harness**: a 5-step local form task cost **~13.1k tokens** on average over 3 runs with the pane (text first plus `browser_batch`) versus ~16.0k for playwright-cli [measured, 2026-11-23]. A pane screenshot at `scale: 0.5` is about 160 tokens and an unfiltered `read_page` can reach about 12.5k tokens [estimates from that study]. — [Browser tools token comparison](../../../browser-tools-research/reports/Browser_tools_token_comparison.md)
- **Vendor claim**: jev-desktop exists to keep "a 150-element JSON tree" out of context [self-reported]. — [jev-desktop SKILL.md](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/skills/jev-desktop/SKILL.md)
- **Open PRs that would cut this**: [#746](https://github.com/vercel-labs/agent-desktop/pull/746) MCP compact mode; [#741](https://github.com/vercel-labs/agent-desktop/pull/741) incremental snapshot `--since`.

### Inferences

- Per desktop step (observe + act + verify), agent-desktop with scoped snapshots is about 0.5–1.5k tokens, against about 2–3.6k for computer use (two screenshots plus the action) [estimate]. The saving shrinks when snapshots are unscoped or when the MCP client keeps both copies of the envelope.
- The bigger cost lever is fixed load, not per-action size: one session with the full MCP set loaded spends ~10.6k tokens before acting, which equals about seven computer-use screenshots.

### Gaps

- No agent-desktop output was produced on this machine; all per-action sizes come from docs examples, not real Windows apps.
- Whether a given MCP client feeds both `content` and `structuredContent` to the model was not determined.
- No figure here is a full-task measurement for agent-desktop; only the browser-pane figure is measured.

## Summary table for the three-way comparison

| Tool | Fixed load | Per observation | Per action | Type |
| :-- | :-- | :-- | :-- | :-- |
| agent-desktop MCP (all 75 tools loaded) | ~10.6k + 277 instructions | snapshot 83 + ~28/ref | 53–246 envelope (×2 if client keeps both copies) | estimate / counted |
| agent-desktop MCP in Claude Code (deferred) | ~1k names until ToolSearch | same | same | estimate |
| agent-desktop CLI + skills | 4.0k (desktop) + 2.1k (windows) when read | same | same | counted |
| Claude computer use | ~4,500 toolset | 1,000–1,800 per screenshot (1,036 at 1024×768) | small text result + next screenshot | docs |
| Claude built-in browser | ~4.5k for ~20 tools | ~160 per 0.5 screenshot; `read_page` up to ~12.5k unfiltered | small text result | estimate; task total ~13.1k measured |
