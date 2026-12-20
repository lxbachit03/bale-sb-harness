# Playwright CLI (microsoft/playwright-cli): alternatives and fit for this Harness

Read 2026-12-06. Harness baseline from a Code Mode search worker run on HEAD `d1a2d93` (2026-12-06). Registry and
GitHub API figures read the same day.

## 1. Closest alternatives

### Takeaway
Five tools do the same job. Two are Microsoft's own (CLI and MCP, one engine). Vercel's `agent-browser` is the
CLI-shaped rival with more stars and downloads. Chrome DevTools MCP is the debugging-heavy option and needs Google
Chrome. Claude's built-in browser pane and Claude in Chrome are host-native and need no install. None is cheapest on
every axis.

### Cited Findings
| Tool | Shape | License | Version (date) | Stars | npm downloads/week | Source |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| Playwright CLI | shell CLI + skill | Apache-2.0 | 0.1.25 (2026-11-18) | 15,677 | 1,877,780 | [repo](https://github.com/microsoft/playwright-cli); [npm](https://registry.npmjs.org/@playwright/cli) |
| Playwright MCP | MCP server | Apache-2.0 | 0.0.86 (2026-11-18) | 40,603 | 11,109,276 | [repo](https://github.com/microsoft/playwright-mcp); [npm](https://registry.npmjs.org/@playwright/mcp) |
| Vercel `agent-browser` | shell CLI + skill | Apache-2.0 | 0.45.0 (2026-11-25) | 55,726 | 3,184,036 | [repo](https://github.com/vercel-labs/agent-browser); [npm](https://registry.npmjs.org/agent-browser) |
| Chrome DevTools MCP | MCP server (also CLI) | Apache-2.0 | 1.15.0 (2026-12-02) | 61,231 | 3,195,645 | [repo](https://github.com/ChromeDevTools/chrome-devtools-mcp); [npm](https://registry.npmjs.org/chrome-devtools-mcp) |
| Claude built-in browser | host tools (desktop app) | Anthropic product | ships with the app | — | — | this session's tool list |
| Claude in Chrome | host tools + extension | Anthropic product | ships with Claude Code | — | — | [docs](https://code.claude.com/docs/en/chrome) |

- **Ages**: `agent-browser` repo created 2026-01-11; Chrome DevTools MCP 2025-09-11; Playwright MCP 2025-03-21;
  `@playwright/cli` first published 2026-01-26. — GitHub API and npm registry, links above.
- **Per-step cost** [independent, web-agent-bench, 2 stars, claude-sonnet-4-6]: `agent-browser` cost 2.7k tokens per
  step in a thin API loop and 35k inside Claude Code; Playwright CLI was not benchmarked. — [web-agent-bench](https://github.com/nsosio/web-agent-bench)
- **Harness comparison** [measured, Harness 2026-11-23]: built-in browser ~13.1k task tokens / 22.9 s vs Playwright
  CLI ~16.0k / 28.1 s on a small local page, 3 runs each. — [browser-tools study](../../../browser-tools-research/reports/Browser_tools_token_comparison.md)
- **Chrome DevTools MCP needs Chrome**: record #096 notes "Chrome is not installed here"; the agy skill routes away
  from the Chrome DevTools route for that reason. — [#096](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1123-browser-screenshot-scale.md); [utilizing-tools-agy SKILL.md:80-81](../../../../.claude/skills/utilizing-tools-agy/SKILL.md)
- **Claude in Chrome on this machine**: officially Chrome only; Brave support contradicts itself; Edge is the
  documented path; a cloud bridge carries the connection. — [browser-tools study](../../../browser-tools-research/reports/Browser_tools_token_comparison.md)

### Inferences
- Inference: `agent-browser` is the only alternative that competes on the CLI's own ground (shell + skill); a
  separate `/rnd` would be needed to rank it against Playwright CLI, since no benchmark covers both.

### Gaps
- `agent-browser`'s skill size and output format were not read for this study.

## 2. Per-host fit

### Takeaway
Each Harness host already has a browser route, and only Antigravity uses Playwright CLI. Claude Code has the built-in
pane (measured cheaper than the CLI on a short task). Codex has its own browser control skill. OpenCode has no
browser route in the Harness and was not exercised.

### Cited Findings
| Host | Current Harness route | Playwright CLI role | Source |
| :--- | :--- | :--- | :--- |
| Claude Code (desktop app) | built-in browser pane, text tools first, screenshots at `scale: 0.5` | none | [utilizing-tools-claude SKILL.md:59,71-80](../../../../.claude/skills/utilizing-tools-claude/SKILL.md) |
| Codex | "the browser control skill" for local or in-app targets | none | [utilizing-tools-codex SKILL.md:73](../../../../.claude/skills/utilizing-tools-codex/SKILL.md) |
| Antigravity (agy) | `playwright-cli` 0.1.25 through `run_command`, `--browser msedge`, output under `$env:TEMP\agy-playwright` | primary browser tool | [utilizing-tools-agy SKILL.md:74,80-95](../../../../.claude/skills/utilizing-tools-agy/SKILL.md); [#098](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1124-agy-browser-playwright-cli.md) |
| OpenCode | not determined: no browser route found | could run it through the shell | worker search, HEAD `d1a2d93` |

- **#098 replay gaps** [measured, Harness]: the browser closed when the `run_command` shell exited; PowerShell strips
  quotes inside single-quoted arguments; `BypassSandbox` was needed; the `--help` line naming the skill appears only
  when `CLAUDECODE` or `COPILOT_CLI` is set; output once landed in the repo root. — [#098](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1124-agy-browser-playwright-cli.md)
- **Help line is host-gated** [source]: `cli-client/program.ts:115-118` prints the skill path only under those two
  variables. — [program.ts](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/packages/playwright-core/src/tools/cli-client/program.ts#L115-L118)

### Inferences
- Inference: the version pinned by #098 (0.1.25) is still `latest` on 2026-12-06, so the agy route needs no update.

### Gaps
- OpenCode and Codex were not exercised with Playwright CLI.

## 3. Overlap with existing Harness work

### Takeaway
This study mostly confirms and extends the 2026-11-23 browser-tools study and records #096/#098. What is new: the
source evidence that MCP adopted the CLI's file-based snapshots in March 2026, the measured built-in browser costs on
two real pages, and the exact write surface of `install` and `--skills`.

### Cited Findings
- **Baseline** [measured, worker 2026-12-06]: 844 tracked files (680 md, 46 html, 42 yaml, 35 py, 16 no extension,
  10 sh, 9 json, 3 ps1); 64 `SKILL.md` (32 under `.agents/skills`, 32 under `.claude/skills`); no `.mcp.json` and
  no MCP server configured in the repo.
- **Browser mentions outside R&D**: `docs/tools/antigravity/README.md:120`, `docs/tools/claude/README.md:245,802`,
  records `1123-browser-observe-text-first.md`, `1123-browser-screenshot-scale.md` (#096),
  `1124-agy-browser-playwright-cli.md` (#098), `harness-improvements/README.md:115`. — worker search
- **Other skills that touch browsers**: `goal-griller` :104-105, `matt-diagnosing-bugs` :29, `utilizing-tools-orca-ade`. — worker search
- **Prior study verdict**: [Browser tools token comparison](../../../browser-tools-research/reports/Browser_tools_token_comparison.md)
  measured pane vs CLI and fed #096/#098.

### Inferences
- Inference: a new `improve-harness` change is not justified by this study; the useful follow-up is a bounded
  re-measure of pane vs CLI on a large real page, because all CLI token figures in the Harness come from a small
  local page.

### Gaps
- The worker search is text-based; a skill that drives a browser without naming it would be missed.
