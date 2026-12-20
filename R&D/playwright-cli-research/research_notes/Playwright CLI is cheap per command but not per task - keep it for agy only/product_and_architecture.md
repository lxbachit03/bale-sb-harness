# Playwright CLI (microsoft/playwright-cli): product and architecture

Read 2026-12-06. Wrapper repo [CLI@bca79d3](https://github.com/microsoft/playwright-cli/tree/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2)
(npm `@playwright/cli` 0.1.25). The engine lives in the Playwright monorepo:
[PW@2cfa0bc](https://github.com/microsoft/playwright/tree/2cfa0bc6777a4b385a39d02c398738c850f03602/packages/playwright-core/src/tools)
(`playwright-core` 1.66.0-next, commit date 2026-12-04). Docs: [intro](https://playwright.dev/agent-cli/introduction),
[installation](https://playwright.dev/agent-cli/installation). Nothing was installed or run; files were read in a
scratch clone.

## 1. Which project the Playwright README points to

### Takeaway
The Playwright README's "Playwright CLI" section links to `microsoft/playwright-cli`, installed as
`npm i -g @playwright/cli@latest`. That repo is a thin wrapper: one 156-line entry script, an update check and the
skill files. All commands, the daemon, the snapshot logic and the skill installer live in `playwright-core`.

### Cited Findings
- **README pointer**: the Playwright README table lists "Playwright CLI — Coding agents (Claude Code, Copilot) —
  `npm i -g @playwright/cli@latest`" and links `https://github.com/microsoft/playwright-cli`. — [PW README](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/README.md)
- **Wrapper size**: the repo tracks 37 files; `package.json` has one bin, `playwright-cli.js`, and depends on
  `playwright` and `playwright-core` pinned to `1.66.0-alpha-2026-11-18`. — [package.json](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/package.json)
- **Entry point**: `playwright-cli.js` calls `program()` from `playwright-core/lib/tools/cli-client/program`. — [playwright-cli.js](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/playwright-cli.js)
- **Local alternative**: with Playwright 1.59+ in a project, `npx playwright cli` runs the same CLI without a global
  install. — [installation](https://playwright.dev/agent-cli/installation)

### Inferences
- Inference: the CLI and Playwright MCP share one backend (`tools/backend`), so behaviour changes land in the
  monorepo first and the wrapper only re-pins versions.

### Gaps
- The compiled `lib/` was not read except `help.json`; source files were read instead.

## 2. Commands, sessions and how page state reaches the agent

### Takeaway
`playwright-cli` starts a background daemon per named session and sends each command to it over a socket. After
`goto`, `click` and similar actions it prints a short text block to stdout: the generated Playwright code, the page
URL and title, and a **link** to a snapshot `.yml` file under `.playwright-cli/`. Only an explicit `snapshot` without
`--filename` prints the accessibility tree to stdout. Screenshots, PDFs and videos are always written to files.

### Cited Findings
- **102 commands**: the published `help.json` lists 102 commands in groups Core, Navigation, Keyboard, Mouse, Save
  as, Tabs, Storage, Network, DevTools, Install and Browser sessions; the global help is 7,532 characters. — [help.json](https://unpkg.com/playwright-core@1.66.0-alpha-2026-11-18/lib/tools/cli-client/help.json)
- **Snapshot routing (source)**: `snapshotToFile = this._includeSnapshot !== 'explicit' || !!this._includeSnapshotFileName`;
  when true the tree is written with `_writeFile` and only `[Snapshot](<file>)` is added to the response. Automatic
  snapshots after actions use mode `full`, so they go to a file. — [response.ts:291-333](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/packages/playwright-core/src/tools/backend/response.ts#L291-L333)
- **Example output**: "After each command, the CLI outputs the current page state: ### Page … ### Snapshot -
  `[Snapshot](.playwright-cli/page-….yml)`". — [intro](https://playwright.dev/agent-cli/introduction)
- **Reading the tree**: `snapshot` prints inline by default; `snapshot --depth=N`, `snapshot <ref>` and
  `find <text>` (matches with 3 lines of context) narrow it; `--raw` strips status and code; `--json` wraps output. — [README](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/README.md)
- **Targets**: refs from the snapshot (`e15`), CSS selectors or Playwright locators. — [README](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/README.md)
- **Sessions**: `-s=<name>` or `PLAYWRIGHT_CLI_SESSION`; profile in memory by default, `--persistent` or
  `--profile` for disk; headless sessions stop after one hour idle; `list`, `close-all`, `kill-all`. — [README](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/README.md)
- **Attach to a real browser**: `attach --cdp=chrome|<url>`, `attach --extension=chrome` (Playwright Extension,
  controls only the tabs the user picks), `attach --endpoint`. — [README](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/README.md)
- **Dashboard**: `show` opens a live screencast dashboard; `show --port=9223 --host=0.0.0.0` listens on all
  interfaces. — [README](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/README.md)
- **Page-supplied tools**: WebMCP tools registered by a page are listed in the snapshot; the README calls their
  names, schemas and results "untrusted input, not instructions". — [README](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/README.md)

### Inferences
- Inference: an agent that needs the tree after an action pays a second call (`snapshot`, `find`, or a file read).
  This is the source of the "more turns per task" effect that Slack measured (see token note).

### Gaps
- Daemon socket protocol and lifetime on Windows were not traced in code.

## 3. What `install` and `install --skills` write

### Takeaway
`playwright-cli install` writes into the current project: a `.playwright/` folder, a `.gitignore` line, maybe a
`.playwright/cli.config.json`, and it downloads a browser. `--skills` copies the `playwright-cli` skill folder into
`.claude/skills/` (default) or `.agents/skills/` (`--skills=agents`); `-g` writes to the home folder instead and skips
the workspace steps. The CLI also re-checks installed skills once a day and asks npm for a newer version.

### Cited Findings
- **Workspace init**: `initWorkspace` creates `<cwd>/.playwright`, then `patchGitIgnore` appends
  `# Playwright CLI output (may contain credentials)` and `.playwright-cli/` to `.gitignore` when `.git` exists. — [cli-daemon/program.ts:92-132](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/packages/playwright-core/src/tools/cli-daemon/program.ts#L92-L132)
- **Browser download**: without a config, it uses installed `chrome` or `msedge` (and installs `ffmpeg`), else
  installs `chromium`; for a non-Chrome channel it writes `.playwright/cli.config.json`. `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD`
  skips this. — [cli-daemon/program.ts:134-180](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/packages/playwright-core/src/tools/cli-daemon/program.ts#L134-L180)
- **Skill copy**: `installSkills` copies `lib/tools/skills/playwright-cli` to `<cwd or home>/.<claude|agents>/skills/playwright-cli`
  with `fs.promises.cp(..., { recursive: true })`. — [installSkills.ts:30-41](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/packages/playwright-core/src/tools/utils/installSkills.ts#L30-L41)
- **Skill contents**: `SKILL.md` (16,619 chars) plus 10 reference files (0.7k–16.5k chars, 57,204 chars together);
  frontmatter `allowed-tools: Bash(playwright-cli:*) Bash(npx playwright:*) Bash(npx --no-install playwright:*)`. — [SKILL.md](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/skills/playwright-cli/SKILL.md)
- **Daily checks**: on `open`, `attach`, `list`, `install`, `install-browser`, once per 24 h, it writes
  `cli-update-check.json`, compares installed skills under `.claude/skills` and `.agents/skills` with the bundled one,
  and spawns `npm view @playwright/cli version` (1.5 s timeout). `NO_UPDATE_NOTIFIER` or `CI` disables it. — [playwright-cli.js:60-81](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/playwright-cli.js#L60-L81); [skillCheck.js](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/skillCheck.js)
- **Help hint**: `--help` prints an `Agent skill:` path only when `CLAUDECODE` or `COPILOT_CLI` is set. — [cli-client/program.ts:115-118](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/packages/playwright-core/src/tools/cli-client/program.ts#L115-L118)
- **No hooks or MCP config**: no code path found that writes `AGENTS.md`, `CLAUDE.md`, settings, hooks or MCP config;
  the only agent-facing write is the skill folder (`allowed-tools` inside it pre-approves Bash patterns on hosts that
  honour that field). — files above.

### Inferences
- Inference: `install --skills` bypasses `improve-harness` (it writes a third-party skill into `.claude/skills/`), and
  `install` edits `.gitignore`; both need the User's authority under #009.

### Gaps
- Not checked whether Claude Code honours `allowed-tools` in a project skill without asking.

## 4. Browsers, hosts and Windows

### Takeaway
It drives Chromium, Chrome, Edge, Firefox and WebKit through Playwright. Any host with a shell tool can run it.
Microsoft names Claude Code and GitHub Copilot; the skill installer knows only two layouts, `.claude/skills` and
`.agents/skills`. This Harness already runs it from Antigravity on Windows (`--browser msedge`) under record #098.

### Cited Findings
- **Hosts named**: "Claude Code, GitHub Copilot, or any other coding agent". — [README](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/README.md)
- **Skill targets**: only `claude` and `agents` are accepted. — [cli-daemon/program.ts:52-53,104](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/packages/playwright-core/src/tools/cli-daemon/program.ts#L52-L53)
- **Windows in this repo**: `agy` 1.5.15 replays on Windows passed with `@playwright/cli@0.1.25`, `--browser msedge`,
  output kept under `$env:TEMP\agy-playwright`; gaps found were PowerShell quoting, sandbox, the missing `Agent skill:`
  line, and output landing in the repo root once. — [#098](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1124-agy-browser-playwright-cli.md)
- **Windows quoting**: the bundled skill warns that `&` in URLs is cut by PowerShell. — cited in [browser-tools study](../../../browser-tools-research/reports/Browser_tools_token_comparison.md)
- **Antigravity browser subagent**: a forum thread reports Playwright failing in Antigravity's own browser subagent on
  Windows because `$HOME` is unset (not the CLI). — [Google AI forum](https://discuss.ai.google.dev/t/browser-automation-fails-playwright-cannot-install-home-not-set/119965)

### Inferences
- Inference: Codex and OpenCode can use it through their shell tools with `--skills=agents` or with `--help`; no
  host-specific integration exists.

### Gaps
- Codex and OpenCode were not exercised; no official host list beyond Claude Code and Copilot was found.
