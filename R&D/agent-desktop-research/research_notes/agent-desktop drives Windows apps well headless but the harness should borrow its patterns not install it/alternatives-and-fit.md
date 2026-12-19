# agent-desktop (vercel-labs/agent-desktop): alternatives and fit

Read 2026-12-06. Version read: `v1.4.0` (`43d839c`). Sources: GitHub REST API for the alternatives, their READMEs, Anthropic docs, this repository at commit `d1a2d93` (2026-12-06), and two read-only checks of this machine.

## Harness baseline (2026-12-06, commit `d1a2d93`)

### Cited Findings

- **Tracked files**: 844 (`git ls-files`): 680 `.md`, 46 `.html`, 42 `.yaml`, 35 `.py`, 17 without extension, 10 `.sh`, 9 `.json`, 3 `.ps1`. — local command
- **Skills**: 64 tracked `SKILL.md` files, 32 under `.claude/skills/` and 32 mirrored under `.agents/skills/`. — local command
- **Overlap**: the only tracked skills near this job are the host tool guides `utilizing-tools-claude`, `-codex`, `-opencode`, `-agy` and `-orca-ade`. No tracked skill drives desktop apps. The session-level skills `computer-use` (drives windows through `orca computer`) and `anthropic-skills:computer-use` (Claude desktop computer use) are not tracked in this repo. — local command; this session's skill list
- **MCP config**: no `.mcp.json` or other MCP config is tracked; only `.claude/settings.json`. — local command
- **Prior studies**: [agent-desktop-windows-research.md](../../../agent-desktop-windows-research.md) (agy, 2026-11-22) and [Browser tools token comparison](../../../browser-tools-research/reports/Browser_tools_token_comparison.md) (measured, 2026-11-23).
- **This machine**: `agent-desktop` 1.3.1 is installed globally under `C:\nvm4w\nodejs\node_modules` (version read from its `package.json`), and Antigravity's global `mcp_config.json` still has an `agent-desktop` entry with `args: ["mcp", "--headed"]`. — read-only local checks, 2026-12-06

## Alternatives

### Takeaway

On Windows, the realistic choices are Claude's own computer use (screenshots, Claude hosts only), agent-desktop (UIA tree, any MCP host or CLI), and Windows-MCP (UIA plus screenshots plus shell, file and registry tools). UFO is an agent framework, not a tool. terminator has gone quiet, and no pywinauto MCP is mature.

### Cited Findings

| Option | Approach | Stars / license / last push | Notes for this Harness |
| :-- | :-- | :-- | :-- |
| **Claude computer use** (Claude desktop app, `mcp__computer-use__*`) | Screenshots + clicks + keys | Anthropic product | Works on any app the user grants. Browsers are read-only and terminals click-only by tier. Screenshot 1,000–1,800 tokens; toolset ~4,500 tokens [docs]. Claude hosts only. — [computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) |
| **agent-desktop** | UIA tree, refs, JSON envelope; MCP, CLI, C FFI | 28,279 / Apache-2.0 / 2026-12-04 | Headless default; per-process `--headed`; unsigned exe; 75 tools ≈ 10.6k tokens if all loaded [estimate]. — [repo](https://github.com/vercel-labs/agent-desktop) |
| **CursorTouch/Windows-MCP** | UIA tree + screenshots, Python via `uvx` | 12,542 / MIT / 2026-12-05 | About 21 tools, including `PowerShell`, `FileSystem`, `Registry`, `Process`, `Clipboard`. Anonymous PostHog telemetry is on by default (`ANONYMIZED_TELEMETRY=true`). `--tools` filters the set. Its README notes Claude Code's tool-output caps. "2M+ users" is self-reported. — [repo](https://github.com/CursorTouch/Windows-MCP) |
| **microsoft/UFO** | Multi-agent Windows framework (UIA + vision) | 10,268 / MIT / 2026-10-30 | A whole agent with its own LLM loop, not a tool for Claude or Codex. — [repo](https://github.com/microsoft/UFO) |
| **mediar-ai/terminator** | "Playwright for Windows computer use": a11y + DOM + pixels | 1,676 / MIT / 2026-06-02 | No push for six months; MCP via `npx -y terminator-mcp-agent@latest` (unpinned). — [repo](https://github.com/mediar-ai/terminator) |
| **pywinauto MCPs** | pywinauto wrappers | 0 stars each | Single-author repos (e.g. [DaisukeHori/pywinauto-mcp](https://github.com/DaisukeHori/pywinauto-mcp)); not mature. |

Star and push figures from the GitHub REST API, 2026-12-06.

### Inferences

- Windows-MCP has the wider reach (shell, files, registry) and telemetry on by default. For a Harness that gates config and writes, that reach is a cost, not a benefit; the Harness agents already have shell and file tools.
- agent-desktop is the narrowest of the tree-based options: it only reads and drives UI, refuses foreground-stealing routes by default, and sends nothing off the machine (with jev-desktop off).

### Gaps

- None of the alternatives was installed or run. No side-by-side reliability figures exist.

## Fit per host

### Cited Findings

- **Claude Code / Claude desktop**: Claude desktop already ships computer use; Claude Code defers MCP tools from other servers until ToolSearch [observed in this session]. agent-desktop would add a tree-based path that is cheaper per step than screenshots (see the token note).
- **Codex**: [#562](https://github.com/vercel-labs/agent-desktop/issues/562): `EnumWindows` fails inside the Codex sandbox but works in PowerShell. v1.4.0 has no change for it; HEAD only adds diagnostics ([#786](https://github.com/vercel-labs/agent-desktop/pull/786)). The fix is to run outside the sandbox.
- **Antigravity**: the agy study saw the CLI fail inside the `exebox-*` desktop and the MCP server work from the global config. — [agy study §3.2–3.3](../../../agent-desktop-windows-research.md)
- **OpenCode**: not determined. No issue or doc about OpenCode was found; its MCP client and sandbox were not checked.

### Inferences

- On hosts that run commands in an isolated desktop or sandbox (Codex, Antigravity), only an MCP server started by the host process reaches `WinSta0\Default`. That pushes users toward exactly the global MCP entry that carries the risk below.

## Risk of a global `--headed` MCP config

### Cited Findings

- `--headed` is fixed per server process; a tool call cannot turn it off. — [src/mcp/mod.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/mcp/mod.rs); [guides/mcp.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/guides/mcp.mdx)
- The vendor says to treat the server "like a shell for the signed-in user"; `desktop_launch` starts any program on PATH. — [guides/mcp.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/guides/mcp.mdx)
- The vendor's skill says not to add `--headed` unless the user asks and "Never retry a refusal headed". — [agent-desktop-windows SKILL.md](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/skills/agent-desktop-windows/SKILL.md)
- Open PRs [#587](https://github.com/vercel-labs/agent-desktop/pull/587) (read-only server) and [#746](https://github.com/vercel-labs/agent-desktop/pull/746) (per-call headed opt-in) would narrow this; neither is merged.

### Inferences

- A global headed entry gives every Antigravity session, on every project, real mouse and key input on the user's desktop, plus program launch. The policy that makes headless safe (refuse, do not escalate) is switched off for the whole process.
- It also adds the full tool set (~10.6k tokens [estimate]) to every Antigravity session that loads MCP tools up front.
- The entry on this machine runs v1.3.1, which lacks v1.4.0's stricter headed table (for example `focus-window`, `clipboard-set` and minimized `restore` are headless there).

## Fit checks for this Harness

| Check | Finding |
| :-- | :-- |
| Overlap | No tracked skill drives desktop apps. Claude computer use covers Claude hosts. agent-desktop would be the only cross-host option. |
| Write surface | Postinstall rewrites npm shims in ancestor folders; the suggested `npx skills add` writes skill files; an MCP entry is host config. Each needs the User's authority (`0822-user-authority-operation-gate.md`). |
| Session retrieval | No effect: it adds no hooks and does not reroute Read or Grep. |
| Host coverage | Claude Code: works as CLI or deferred MCP. Codex: blocked inside the sandbox (#562). Antigravity: CLI blocked in `exebox`, MCP works. OpenCode: not determined. |
| Context load | ~10.6k tokens for all 75 tools when loaded up front [estimate]; ~1k names when deferred [estimate]; skills 4.0k + 2.1k when read [counted]. |
| Data and supply chain | No HTTP client in the binary; jev-desktop sends UI text to `api.typesafe.ai`. Unsigned exe, Sigstore provenance, npm attestations, 6 releases in 5 weeks. |
| License and governance | Apache-2.0; under `vercel-labs`; one maintainer wrote ~73% of commits. |
