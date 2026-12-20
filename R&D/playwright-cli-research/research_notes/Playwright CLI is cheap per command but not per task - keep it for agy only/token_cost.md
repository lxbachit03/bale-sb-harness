# Playwright CLI (microsoft/playwright-cli): token cost vs Claude's built-in browser and Playwright MCP

Read and measured 2026-12-06. CLI 0.1.25 ([CLI@bca79d3](https://github.com/microsoft/playwright-cli/tree/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2)),
engine [PW@2cfa0bc](https://github.com/microsoft/playwright/tree/2cfa0bc6777a4b385a39d02c398738c850f03602), MCP README at
[MCP@1c32920](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md).
Claude's built-in browser = the `mcp__Claude_Browser__*` tools of the Claude desktop app (Code tab, Windows 11,
Opus 5.5), measured in this session.

Labels: **[measured]** counted by someone, who is named; **[self-reported]** the vendor's own claim;
**[independent]** a third party's measurement; **[estimated]** computed here. Text tokens are estimated as
characters / 4. Image tokens are estimated as width × height / 750 (Anthropic's documented approximation; the 28 px
tile formula `⌈w/28⌉ × ⌈h/28⌉` gives 638 for 800×600). Playwright CLI and Playwright MCP were not run (task limit).

## 1. Fixed load per session

### Takeaway
All three cost a few thousand tokens before the first page, but they pay it at different times. The built-in browser
pays about 4–5k tokens up front in this desktop session because its 20 tools are loaded, not deferred. Playwright CLI
pays about 25 tokens for the skill listing, then about 4.2k when the skill is invoked (or about 1.9k if the agent
reads `--help` instead). Playwright MCP's 25 default tools document to about 3.8k tokens of text, but Claude Code
defers MCP tools by default, so a session that never browses pays only the tool names.

### Cited Findings
| Tool | What loads | When | Characters | ≈ Tokens | Label |
| :--- | :--- | :--- | ---: | ---: | :--- |
| Claude built-in browser | 20 `mcp__Claude_Browser__*` tool definitions | session start (listed as loaded, not deferred, in this session) | ~18,500 | ~4,600 | [estimated] summed by eye from the session's tool list, no file to count |
| Claude built-in browser | `<browsers>` + `<built_in_browser>` system text | session start | ~2,600 | ~650 | [estimated], same method |
| Claude built-in browser | `built-in-browser` skill body | first browser use | ~5,300 | ~1,300 | [estimated], same method |
| Playwright CLI | skill name + description in the skill listing | session start, if installed | 95 | ~25 | [measured] from [SKILL.md](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/skills/playwright-cli/SKILL.md) frontmatter |
| Playwright CLI | `SKILL.md` body | when invoked | 16,619 | ~4,150 | [measured] from the file |
| Playwright CLI | 10 reference files | each on demand | 688–16,505 (57,204 total) | 170–4,130 | [measured] from the files |
| Playwright CLI | `playwright-cli --help` (skill-less mode) | when the agent runs it | 7,532 | ~1,900 | [measured] from published [help.json](https://unpkg.com/playwright-core@1.66.0-alpha-2026-11-18/lib/tools/cli-client/help.json) |
| Playwright MCP | 25 default tools (core + tabs) | session start, or on demand when deferred | 15,368 (README text) | ~3,850 | [measured] README text only; the JSON schemas sent to the model are larger |

- **MCP tool search**: Claude Code loads MCP tools on demand by default; only names and server instructions load
  first [self-reported, Anthropic]. — [Claude Code MCP docs](https://code.claude.com/docs/en/mcp), as cited in the
  [browser-tools study](../../../browser-tools-research/reports/Browser_tools_token_comparison.md)
- **Community MCP schema figures** [independent, older]: 48 Playwright MCP tools took 5.9k tokens; about 26 tools
  about 3.6k tokens. — [Checkly](https://www.checklyhq.com/blog/mcp-vs-cli-token-efficiency/); [morphllm](https://morphllm.com/playwright-mcp)
- **Harness measurement** [measured, Harness 2026-11-23]: the CLI skill was 16,122 characters (~4k tokens) and "must be
  re-read in every new session". — [browser-tools study](../../../browser-tools-research/reports/Browser_tools_token_comparison.md)

### Inferences
- Inference: in a Claude Code session that browses once, CLI (skill ~4.2k) and the built-in browser (~4.6k tools) have
  about the same fixed cost; the CLI wins only when browsing is rare (25 tokens if never invoked) or when the agent
  uses `--help` instead of the skill.

### Gaps
- The built-in browser's tool definitions could not be counted from a file; the figure is an eyeball sum (±25%).
- Playwright MCP's actual JSON schema size was not counted.

## 2. Cost per action: Claude's built-in browser, measured

### Takeaway
On the built-in browser, actions are cheap and observation is where tokens go. `navigate` and a `click` by ref
return about 340–500 characters with no page state. Reading the page costs from 65 tokens (`find`) to 12.6k tokens
(`read_page` with filter all on GitHub, which hit the 50,000-character cap). `get_page_text` was 3–4× cheaper than
`read_page` all on both pages. One 800×600 screenshot is about 640 image tokens plus about 100 text tokens.

### Cited Findings
Measured 2026-12-06 in this session; characters are the text of each tool result, counted from the session
transcript; each result includes a ~250-character "Tab Context" footer. Viewport 1024×768.

| Page | Call | Characters returned | ≈ Text tokens | Image | ≈ Total tokens |
| :--- | :--- | ---: | ---: | :--- | ---: |
| playwright.dev | `preview_start` (open tab at URL) | 498 | 125 | — | 125 |
| playwright.dev | `read_page` filter `all` | 8,843 | 2,211 | — | 2,211 |
| playwright.dev | `read_page` filter `interactive` | 1,334 | 334 | — | 334 |
| playwright.dev | `get_page_text` | 3,150 | 788 | — | 788 |
| playwright.dev | `find` "Get started" (1 match) | 259 | 65 | — | 65 |
| playwright.dev | `computer` screenshot | 371 | 93 | 800×600 ≈ 640 | ~733 |
| github.com/microsoft/playwright | `navigate` | 336 | 84 | — | 84 |
| github.com/microsoft/playwright | `read_page` filter `all` | 50,423 (tree 62,564, cut at 50,000) | 12,606 | — | 12,606 |
| github.com/microsoft/playwright | `read_page` filter `interactive` | 8,234 | 2,059 | — | 2,059 |
| github.com/microsoft/playwright | `get_page_text` | 11,007 | 2,752 | — | 2,752 |
| github.com/microsoft/playwright | `find` "Releases" (7 matches) | 694 | 174 | — | 174 |
| github.com/microsoft/playwright | `computer` screenshot | 481 | 120 | 800×600 ≈ 640 | ~760 |
| github.com/microsoft/playwright | `computer` left_click by ref | 360 | 90 | — | 90 |

- **Large-result handling** [measured]: the GitHub `read_page` all result (52.2 KB) exceeded Claude Code's inline
  limit; the harness saved it to a file and the model received a 2,258-character preview plus the path. Without that
  spill the model would receive ~12.6k tokens.
- **Screenshot size** [measured]: the pane returned 800×600 at default scale, the same as record #096. — [#096](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1123-browser-screenshot-scale.md)
- **Interactive filter** [measured]: on playwright.dev it returned 18 elements (header and hero only); on GitHub it
  returned the file list, topics and sidebar links too.

### Inferences
- Inference: the cheapest order on real pages is `find` → `get_page_text` → `read_page` interactive → screenshot →
  `read_page` all; on GitHub `read_page` all costs about 16× a screenshot.

### Gaps
- `scale: 0.5` screenshots were not re-measured (record #096 gives 400×300, ≈160 tokens).
- One run per call; page content changes over time.

## 3. Cost per action: Playwright CLI and Playwright MCP

### Takeaway
Per action, the CLI prints a short block (code, URL, title, snapshot file link), about 100–300 characters on a small
page; the tree costs tokens only when the agent asks for it. Since PR #39768 (2026-03-19) Playwright MCP does the same
for automatic snapshots, so the per-action gap between CLI and MCP is now mostly the agent's habit of re-reading the
tree, not the tool's output. Neither was run here.

### Cited Findings
- **CLI output per command** [measured, Harness 2026-11-23, local test page]: 10 CLI commands printed 4,596
  characters in total; fill/check/click 100–290 characters each; one `snapshot` of that small page 1.5–1.6k
  characters. — [browser-tools study](../../../browser-tools-research/reports/Browser_tools_token_comparison.md)
- **CLI and MCP share the routing** [source]: automatic snapshots go to a file; `snapshot`/`browser_snapshot`
  without a filename returns the tree inline. — [response.ts:291-333](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/packages/playwright-core/src/tools/backend/response.ts#L291-L333); [PR #39768](https://github.com/microsoft/playwright/pull/39768)
- **Screenshots**: the CLI writes PNG files (default 1280×720 in the Harness run, ≈1,196 image tokens if read)
  [measured, Harness]; MCP returns the image inline unless `imageResponses` is `omit`. — [browser-tools study](../../../browser-tools-research/reports/Browser_tools_token_comparison.md); [response.ts:223-229](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/packages/playwright-core/src/tools/backend/response.ts#L223-L229)

### Inferences
- Inference: for the same page, CLI `snapshot` and MCP `browser_snapshot` return the same YAML tree, so the per-read
  cost is equal; the built-in browser's `read_page` uses a different format and was not compared byte for byte.

### Gaps
- CLI `snapshot` size on playwright.dev and GitHub is not measured (running the CLI was out of scope). It is the main
  missing number for a three-way per-action table.

## 4. Savings claims and independent benchmarks

### Takeaway
Microsoft's savings claim is qualitative ("Lower", "Token-efficient"); the often-quoted "4×" (114k vs 27k tokens)
has no traceable Microsoft source. Independent measurements since mid-2026 find CLI and MCP about equal per task
(Checkly), CLI worse on long flows (Slack), and CLI 22% dearer than the built-in browser on a short task in this
Harness. The strongest independent signal is that the agent harness costs more than the browser tool.

### Cited Findings
- **Microsoft** [self-reported]: "Token-efficient. Does not force page data into LLM"; CLI "more token-efficient …
  avoid loading large tool schemas and verbose accessibility trees". — [CLI README](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/README.md); [intro](https://playwright.dev/agent-cli/introduction)
- **114k vs 27k** [claimed by third parties]: traced to a February 2026 test-lab.ai benchmark; a later re-run on
  `@playwright/mcp` 0.0.78 vs `@playwright/cli` 0.1.17 calls it historical. Primary source not confirmed. — [Better Stack](https://betterstack.com/community/guides/ai/playwright-cli-vs-mcp-browser/); [DEV](https://dev.to/aswani25/playwright-cli-vs-playwright-mcp-which-should-you-use-with-claude-code-1olh)
- **Checkly** [independent, 2026-07-30]: same 6-step task, 3 runs each, Claude Code: final context 48–50k (MCP) vs
  45–48k (CLI). — [Checkly](https://www.checklyhq.com/blog/mcp-vs-cli-token-efficiency/)
- **Slack Engineering** [independent, 2026-06-11]: 200+ `claude -p` runs; on a long flow CLI ~85 turns and ~6M tokens
  vs MCP ~40 turns and ~3.5–3.8M (models not fully matched). — [Slack](https://slack.engineering/agentic-testing-where-agents-fit-in-the-e2e-testing-stack/)
- **This Harness** [measured, 2026-11-23, 3 runs each, small local page]: built-in browser ~13.1k task tokens vs CLI
  ~16.0k; the gap ≈ the CLI skill read. — [browser-tools study](../../../browser-tools-research/reports/Browser_tools_token_comparison.md)
- **web-agent-bench** [independent, 2 stars, claude-sonnet-4-6, 5 reps, ~300 tasks]: the same `agent-browser` CLI
  cost 2.7k tokens per step in a thin API loop and 35k inside Claude Code; Playwright MCP "carries the full
  accessibility snapshot plus tool schemas on every call". Playwright CLI was not in the bench. — [web-agent-bench](https://github.com/nsosio/web-agent-bench)

### Inferences
- Inference: in Claude Code, the system prompt and context re-sent each turn dominate; tools that add turns (CLI
  action + separate snapshot) can lose even when each output is smaller.

### Gaps
- No benchmark compares Playwright CLI with Claude's built-in browser on a large real page.
