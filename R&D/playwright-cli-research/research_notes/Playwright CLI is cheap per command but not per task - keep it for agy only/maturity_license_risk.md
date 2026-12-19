# Playwright CLI (microsoft/playwright-cli): maturity, license and risk

Read 2026-12-06. Sources: [GitHub API repo](https://api.github.com/repos/microsoft/playwright-cli),
[releases](https://github.com/microsoft/playwright-cli/releases), [npm registry](https://registry.npmjs.org/@playwright/cli),
[npm downloads](https://api.npmjs.org/downloads/point/last-week/@playwright/cli), wrapper at
[CLI@bca79d3](https://github.com/microsoft/playwright-cli/tree/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2), engine at
[PW@2cfa0bc](https://github.com/microsoft/playwright/tree/2cfa0bc6777a4b385a39d02c398738c850f03602). The GitHub API
answered without 403.

## 1. Age, activity and maintainers

### Takeaway
The package is ten months old and still pre-1.0 (0.1.25), with a release every one to four weeks. It is
Microsoft-owned, maintained by the core Playwright team, and widely downloaded. The repo itself dates from 2020
because Microsoft reused an old repo name.

### Cited Findings
- **Repo figures (2026-12-06)**: 15,677 stars, 984 forks, 0 open issues, created 2020-06-19, last push 2026-11-30,
  not archived. — [GitHub API](https://api.github.com/repos/microsoft/playwright-cli)
- **npm package**: `@playwright/cli` first published 2026-01-26 (0.0.60); 34 versions; `latest` 0.1.25 published
  2026-11-18; `next` 0.1.18-alpha. — [npm registry](https://registry.npmjs.org/@playwright/cli)
- **Releases**: 28 GitHub releases from 2026-01-31 to 2026-11-18; 0.1.19 → 0.1.25 took 2026-09-01 → 2026-11-18.
  Tag names are uneven (`v0.180.0` on 2026-01-31, `0.1.7` without `v`). — [releases](https://github.com/microsoft/playwright-cli/releases)
- **Downloads**: 1,877,780 in the week 2026-11-29 to 2026-12-05 (Playwright MCP: 11,109,276). — [npm downloads CLI](https://api.npmjs.org/downloads/point/last-week/@playwright/cli); [npm downloads MCP](https://api.npmjs.org/downloads/point/last-week/@playwright/mcp)
- **Contributors**: 14 to the wrapper; top two are `pavelfeldman` (68 commits) and `yury-s` (41), both Playwright core
  maintainers. — [contributors API](https://api.github.com/repos/microsoft/playwright-cli/contributors)
- **Old name**: the unscoped npm `playwright-cli` (latest 0.262.0) is deprecated with "use @playwright/cli instead". — [npm playwright-cli](https://registry.npmjs.org/playwright-cli)
- **Engine churn**: `response.ts`, which shapes every CLI and MCP reply, had its 40 most recent commits
  between 2026-03-13 and 2026-11-18. — [commit history](https://github.com/microsoft/playwright/commits/main/packages/playwright-core/src/tools/backend/response.ts)

### Inferences
- Inference: 0 open issues with 15k stars suggests issues are filed in `microsoft/playwright`, not here.
- Inference: output format still changes month to month, so a Harness note that quotes CLI output can go stale.

### Gaps
- Issue routing was not confirmed on the GitHub settings page.

## 2. License, tests and supply chain

### Takeaway
Apache-2.0, published from GitHub Actions with npm provenance, Actions pinned by commit SHA. The risk is the
dependency track: every release pins a `playwright` **alpha** build, and the package downloads browsers and calls npm
on its own.

### Cited Findings
- **License**: Apache-2.0 in `LICENSE`, `package.json` and the GitHub API. — [package.json](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/package.json)
- **Alpha dependencies**: 0.1.25 depends on `playwright` and `playwright-core` `1.66.0-alpha-2026-11-18`. — [npm registry](https://registry.npmjs.org/@playwright/cli)
- **Provenance**: the 0.1.25 tarball carries an SLSA v1 provenance attestation; `publish.yml` publishes with OIDC
  (`id-token: write`), `actions/checkout` and `setup-node` pinned by SHA. — [npm registry](https://registry.npmjs.org/@playwright/cli); [publish.yml](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/.github/workflows/publish.yml)
- **Tests**: the wrapper has one `tests/integration.spec.ts` (update check against a fake npm registry); the engine has
  28 `tests/mcp/cli-*.spec.ts` files in the monorepo. — [integration.spec.ts](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/tests/integration.spec.ts); [PW tests/mcp](https://github.com/microsoft/playwright/tree/2cfa0bc6777a4b385a39d02c398738c850f03602/tests/mcp)
- **Security advisories**: the advisories API returned an empty list. — [advisories API](https://api.github.com/repos/microsoft/playwright-cli/security-advisories)
- **Network calls**: once a day `npm view @playwright/cli version`; browser downloads from Playwright's CDN on install
  or first use. — [playwright-cli.js](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/playwright-cli.js); [installation](https://playwright.dev/agent-cli/installation)
- **Sensitive output**: the `.gitignore` line it writes says `.playwright-cli/` "may contain credentials";
  `secrets` and `redactUrlParams` are "a convenience, not a security feature"; origin allow/block lists "do not serve
  as a security boundary". — [cli-daemon/program.ts:127](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/packages/playwright-core/src/tools/cli-daemon/program.ts#L127); [README](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/README.md)
- **Exposure**: `show --host=0.0.0.0` serves the remote-control dashboard on all interfaces. — [README](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/README.md)

### Inferences
- Inference: pinning `@playwright/cli@0.1.25` pins the alpha Playwright under it too, which is what #098 does.

### Gaps
- No independent security review of the CLI was found.

## 3. Relation to Playwright MCP, and which one Microsoft recommends

### Takeaway
Both are Microsoft products on the same `playwright-core` backend. Microsoft recommends the CLI for coding agents
that also work on code, and MCP for specialised agent loops that keep browser context. Since March 2026 MCP also
writes post-action snapshots to files, so the per-action difference is now smaller than Microsoft's table says.

### Cited Findings
- **Microsoft's split**: "If you are using **coding agents**, that is the best fit"; MCP "remains relevant for
  specialized agentic loops … where maintaining continuous browser context outweighs token cost concerns". — [CLI README](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/README.md); same text in [MCP README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
- **Official table** [self-reported]: CLI token cost "Lower — concise CLI output, skills loaded on demand"; MCP "Higher —
  tool schemas + snapshots in context"; CLI default headless, MCP default headed. — [intro](https://playwright.dev/agent-cli/introduction)
- **Shared backend**: both use `tools/backend/response.ts`; MCP tests read the snapshot from a file link with
  `parseResponse`. — [response.ts](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/packages/playwright-core/src/tools/backend/response.ts); [core.spec.ts](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/tests/mcp/core.spec.ts)
- **MCP switched to files**: PR #39768 (2026-03-19, "align MCP output mode") replaced the old `outputMode === 'file'`
  test with `_includeSnapshot !== 'explicit'`, so automatic snapshots after MCP actions are written to
  `.playwright-mcp/page-*.yml`; only `browser_snapshot` without `filename` stays inline. — [PR #39768](https://github.com/microsoft/playwright/pull/39768); [core.spec.ts test "should git-ignore the default output directory"](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/tests/mcp/core.spec.ts)
- **Maturity of MCP**: `microsoft/playwright-mcp` 40,603 stars, created 2025-03-21, npm `@playwright/mcp` 0.0.86
  (2026-11-18). — [GitHub API](https://api.github.com/repos/microsoft/playwright-mcp); [npm](https://registry.npmjs.org/@playwright/mcp)

### Inferences
- Inference: Microsoft's "Higher — … snapshots in context" row describes MCP before #39768; the remaining MCP
  overhead is mainly tool schemas, which Claude Code defers by default.

### Gaps
- The first `@playwright/mcp` version that shipped #39768 was not identified.
