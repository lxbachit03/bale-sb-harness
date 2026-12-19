# Caveman (JuliusBrussee/caveman): maturity, license and risk

Read 2026-12-06. Sources: [GitHub API repo](https://api.github.com/repos/JuliusBrussee/caveman),
[releases](https://api.github.com/repos/JuliusBrussee/caveman/releases),
[contributors](https://api.github.com/repos/JuliusBrussee/caveman/contributors),
[advisories](https://api.github.com/repos/JuliusBrussee/caveman/security-advisories),
[npm registry](https://registry.npmjs.org/@caveman-ai/cli),
[npm downloads](https://api.npmjs.org/downloads/point/last-month/@caveman-ai/cli),
files at commit `c1b12c1`: [LICENSING](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/LICENSING.md),
[SECURITY](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/SECURITY.md),
[README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md).
The GitHub API answered without a 403.

## 1. Age, activity and maintainers

### Takeaway
The project is eight months old, very popular and very active. One person writes almost all
of it. Major versions moved from 2.7 to 5.1 in eleven weeks, so the product changes fast.

### Cited Findings
- **Created** 2026-04-04; last push 2026-12-05. — [API repo](https://api.github.com/repos/JuliusBrussee/caveman), read 2026-12-06
- **Popularity**: 125,186 stars, 7,349 forks, 273 watchers, 142 open issues and PRs. — same, 2026-12-06
- **Commits**: 2,078 on `main` (last page of `commits?per_page=1`). — [API commits](https://api.github.com/repos/JuliusBrussee/caveman/commits?per_page=1), 2026-12-06
- **Contributors**: 117 including anonymous; `JuliusBrussee` 1,519 commits, `claude` 196, `github-actions[bot]` 34, next human 23. — [API contributors](https://api.github.com/repos/JuliusBrussee/caveman/contributors), 2026-12-06
- **Release churn**: v2.7.0 2026-09-15, v3.0.0 2026-09-30, v4.0.0 2026-10-13, v5.0.0 2026-11-29, v5.1.0 2026-11-30, plus separate `bin-`, `middleware-`, `sdk-` tags. — [API releases](https://api.github.com/repos/JuliusBrussee/caveman/releases), 2026-12-06
- **npm CLI**: `@caveman-ai/cli` first published 2026-08-11, 20 versions, latest 5.1.0; 90,703 downloads 2026-11-06 to 2026-12-05, 22,203 in the last week. — [npm registry](https://registry.npmjs.org/@caveman-ai/cli), [npm downloads](https://api.npmjs.org/downloads/point/last-month/@caveman-ai/cli), 2026-12-06
- **Self-described maintenance**: "One person maintains this for free". — [README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md) "Privacy"

### Inferences
- Inference: bus factor is one (73% of commits by the owner). Pinning a version is required for any reuse; text copied today will drift from upstream within weeks.

### Gaps
- Star growth history was not checked independently; the "100,000 stars" milestone is self-reported in the README.

## 2. License and governance

### Takeaway
The whole repository is Apache-2.0 from 3.0.0. Earlier releases were split MIT and Business
Source License. The name and logo are trademarks of the owner. The hosted Cloud is closed.

### Cited Findings
- **License**: "Everything in this repository is licensed under the Apache License, Version 2.0, starting with Caveman 3.0.0." — [LICENSING](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/LICENSING.md); API reports `Apache-2.0`.
- **Before 3.0.0**: skill surfaces MIT, Engine-linked runtime BSL 1.1. — same file
- **Trademark**: "Caveman" and the rock logo are trademarks of Julius Brussee. — [README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md) "License"

### Inferences
- Inference: borrowing ideas or short rule text into Harness files is allowed under Apache-2.0 with attribution; using the name "Caveman" for a Harness file is best avoided.

### Gaps
- None material.

## 3. Security, data flow and supply chain

### Takeaway
The skill alone sends nothing. The CLI sends usage telemetry by default to a Supabase
endpoint, with the IP address. "Auto" sends the latest ask and attached context (such as
`CLAUDE.md`) to Caveman Cloud and may keep it on the free plan. The repository runs CodeQL,
Scorecard and supply-chain workflows; no security advisory is published.

### Cited Findings
- **Telemetry on by default**: "Telemetry is **on by default and opt-out**"; events go to a Supabase Edge Function. — [SECURITY](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/SECURITY.md) "CLI usage telemetry"
- **What telemetry holds**: commands, token counts, install ID, OS and IP; "Never your prompts, code, file paths". — [README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md) "Privacy" (self-reported)
- **Auto data**: sends "your latest ask (with whatever your agent attaches to it, such as CLAUDE.md, memory or @-mentioned files)"; "On the Free plan Caveman may keep it to improve routing." — same section
- **Skill is local**: "The skill runs on your machine and sends nothing", except `/caveman-compress`, which sends the file to the model provider. — same section
- **Security advisories**: none published (empty list). — [API advisories](https://api.github.com/repos/JuliusBrussee/caveman/security-advisories), 2026-12-06
- **CI security workflows**: `codeql.yml`, `scorecard.yml`, `supply-chain.yml`, `dependabot.yml` present. — clone file list at `c1b12c1`
- **Install integrity**: the detached curl path checks hook files against a SHA-256 manifest from the same tag, which "cannot detect a tag that was moved". — [INSTALL](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/INSTALL.md) "Privacy"
- **Unpinned commands in docs**: `npx @caveman-ai/cli@latest`, `curl ... | bash`, `irm ... | iex`. — [README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md) "Install"

### Inferences
- Inference: for a Harness that keeps the User's data private, the CLI default (telemetry on) and Auto (context to a third party) are disqualifying without explicit opt-outs.

### Gaps
- Telemetry code and the Supabase schema were not audited line by line.
