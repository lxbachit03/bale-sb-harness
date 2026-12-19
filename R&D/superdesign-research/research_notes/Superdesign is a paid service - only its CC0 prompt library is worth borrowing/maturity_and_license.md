# Superdesign (superdesigndev): maturity, license and risk

Read 2026-11-28. Clones at superdesign 49e2b9d (2026-06-29), superdesign-skill f9f05cd (2026-08-21), superdesign-prompts 6c60906 (2026-08-03). Sources: [GH-ext](https://github.com/superdesigndev/superdesign), [GH-skill](https://github.com/superdesigndev/superdesign-skill), [GH-prompts](https://github.com/superdesigndev/superdesign-prompts), [npm-cli](https://registry.npmjs.org/@superdesign/cli), [OVSX](https://open-vsx.org/api/iganbold/superdesign), [VSM](https://marketplace.visualstudio.com/items?itemName=iganbold.superdesign), [everydev](https://www.everydev.ai/developers/superdesign). The GitHub REST API was rate-limited (unauthenticated, `gh` not installed), so repo figures come from the GitHub web pages via a summarizing fetch tool (WebFetch).

## 1. Activity: is the open-source agent still maintained?

### Takeaway
No. The `superdesign` IDE extension repo says it is "no longer actively maintained" and that the product is now a web app. Active work is in the closed-source platform and the `superdesign-skill` plugin repo (last commit 2026-08-21). The CLI the skill depends on is on npm (latest 0.14.0, last published 2026-08-31).

### Cited Findings
- **superdesign (extension)**: 7.7k stars, 788 forks, 67 open issues, 8 open PRs, 152 commits, 50 watchers (2026-11-28). Last commit 2026-06-29 (merge of PR #100). Its README banner calls it the "original" 2025 extension, "kept here for history", "no longer actively maintained". — [GH-ext](https://github.com/superdesigndev/superdesign)
- **superdesign-skill**: 1.1k stars, 89 forks, 5 open issues, 1 open PR, 140 commits, MIT (2026-11-28). Last commit 2026-08-21 (merge of PR #45). CHANGELOG at 0.6.0 (presentation workflow). Its README says the skill and superdesign.dev "are the current, maintained product". — [GH-skill](https://github.com/superdesigndev/superdesign-skill)
- **superdesign-prompts**: 89 stars, 19 forks, 34 open PRs, 49 commits, no releases (2026-11-28). Last commit 2026-08-03 is a bot commit (`github-actions[bot]`, "auto-sync README"); a weekly cron workflow syncs it from the live library. — [GH-prompts](https://github.com/superdesigndev/superdesign-prompts)
- **Extension installs**: VS Code Marketplace 22,123 installs, about 3.5 stars from 3 ratings, version 0.0.13, marked deprecated with a pointer to the `SuperdesignDev` publisher (2026-11-28). Open VSX: 13,147 downloads, 1 review at 5.0, version 0.0.13 published 2025-10-28. The repo `package.json` is 0.0.14 under publisher `SuperdesignDev`; `SuperdesignDev/superdesign` is not found on Open VSX. — [VSM](https://marketplace.visualstudio.com/items?itemName=iganbold.superdesign), [OVSX](https://open-vsx.org/api/iganbold/superdesign)
- **npm `@superdesign/cli`**: 46,711 downloads in the last month (2026-10-29 to 2026-11-27); 46 versions; created 2026-01-20; latest 0.14.0, beta 0.12.0-beta.1; MIT; 4 maintainers (stonex, unclecode, 3pointdev, jasonzhoudesign). Package `superdesign` does not exist on npm. — [downloads](https://api.npmjs.org/downloads/point/last-month/@superdesign/cli), [npm-cli](https://registry.npmjs.org/@superdesign/cli)
- **Skill depends on the CLI**: INSTALL.md has the agent run `npm install -g @superdesign/cli@latest` and `superdesign login`; AGENTS.md says the skill invokes `npx --yes @superdesign/cli@latest`. — local clone `superdesign-skill/INSTALL.md`, `AGENTS.md`

### Inferences
- Inference: work moved to the hosted product. The skill is a thin client for it, so its health depends on the closed backend, not on the repo.
- Inference: 7.7k stars measure the 2025 launch, not current use. CLI downloads (about 47k a month) are a better current signal, but npm counts include CI and agent re-installs.
- Inference: the skill CHANGELOG and the 2026-08-31 npm publish show activity until at least late August 2026; nothing newer was seen.

### Gaps
- Contributor concentration, repo created dates and release lists: not read (API rate limit; shallow clones hold one commit). The `superdesign-platform` repo named in npm metadata was not checked for visibility.
- Commit activity after 2026-08-21 in the skill repo was not read directly.

## 2. License and governance

### Takeaway
`superdesign` (the extension) is AGPLv3 for most files plus a separate commercial "Enterprise" license for files marked `/* @license Enterprise */`; GitHub reports NOASSERTION because the LICENSE mixes the two. The skill is MIT; the prompts repo is MIT for code and CC0 for prompt content. The company is Superdesign Dev Pty Ltd (Australia), a two-person seed-stage startup per a directory; no YC link was found.

### Cited Findings
- **superdesign LICENSE**: "mostly licensed under AGPLv3"; files marked `/* @license Enterprise */` are under a commercial license. Those files may be used in production only with an Enterprise subscription; development and testing use is permitted without one; copying, publishing, distributing, sublicensing or selling is forbidden without a commercial agreement; modifications stay with the licensor. Copyright 2025 "AI Jason, JackJack". — local clone `superdesign/LICENSE`
- **Enterprise-marked files**: a grep of `superdesign/src` for the marker found none (2026-11-28). — local clone
- **superdesign-skill LICENSE**: MIT, "Copyright (c) 2026 Superdesign (superdesign.dev)". `package.json` author "Superdesign dev, Inc." (support@superdesign.dev). — local clone `superdesign-skill/LICENSE`, `package.json`
- **superdesign-prompts**: MIT for code and structure; `LICENSE-DATA` dedicates prompt content (`prompts/**/README.md`, title/description/prompt fields in `prompts.json`) to the public domain under CC0 1.0. — [GH-prompts](https://github.com/superdesigndev/superdesign-prompts), local clone `LICENSE-DATA`
- **`@superdesign/cli`**: MIT on npm, but its repository is `superdesigndev/superdesign-platform` (packages/cli); the skill repo does not contain the CLI source. — [npm-cli](https://registry.npmjs.org/@superdesign/cli)
- **Company (third-party directory, unverified)**: SUPERDESIGN DEV PTY LTD, incorporated 2025-09-04, Sydney; 2 employees; founder and CEO Jason Zhou (Zilin Zhou, "AI Jason"); $250,000 accelerator/seed (early 2026) from TinyFish Accelerator and Mango Capital; TinyFish partnership March 2026. Pricing listed as Free, Pro $12-$20/month, Private. — [everydev](https://www.everydev.ai/developers/superdesign)
- **YC**: a web search of YC design-tools listings found no Superdesign entry (2026-11-28). — web search
- **Website terms**: `/terms`, `/privacy`, `/pricing` return a JavaScript-rendered shell; the text (data use, output ownership, training) could not be read. — [terms](https://www.superdesign.dev/terms)
- **Open-core shape**: open parts are the skill, prompts and the archived extension; design generation and the canvas are hosted and require `superdesign login`. — local clone `superdesign-skill/INSTALL.md`

### Inferences
- Inference: copying skill text (MIT) is allowed with the notice; prompts are unrestricted (CC0). The AGPL extension matters only if its code is reused.
- Inference: the real dependency risk is the hosted service and its terms, which were not read.
- Inference: the everydev funding figures are a directory entry and should be treated as unverified.

### Gaps
- Website terms of service and privacy policy text (JS-rendered; no browser session used).
- Funding and company registration not confirmed against primary sources.

## 3. Quality and security

### Takeaway
Quality signals are modest: the extension has test scripts but its only CI workflow is a publish job; the skill repo has no CI or tests; the CLI has a `node --test` script. The CLI depends on `posthog-node` (likely telemetry) and needs a browser login. No security policy or advisories were seen.

### Cited Findings
- **Extension tests**: `package.json` has `vscode-test` plus `test:llm`, `test:core`, `test:read`, `test:write-edit`, `test:ls-grep-glob`. The only workflow is `publish.yml` (tag-triggered publish to VS Code Marketplace and Open VSX using stored tokens); no CI test run. — local clone `superdesign/package.json`, `.github/workflows/publish.yml`
- **Skill repo**: no `.github`, test or SECURITY files in the clone. — local clone listing, 2026-11-28
- **Prompts repo**: one workflow, a weekly sync with `contents: write`. — local clone `.github/workflows/sync.yml`
- **CLI**: scripts `dev`, `build`, `test` (`node --test test/*.test.mjs`); no install or postinstall script; dependencies ora, open, axios, dotenv, commander, posthog-node. — [npm-cli](https://registry.npmjs.org/@superdesign/cli)
- **Telemetry**: `posthog-node` is a CLI dependency; what is sent was not inspected (CLI source not read, nothing run). The extension source has no analytics code (grep). — [npm-cli](https://registry.npmjs.org/@superdesign/cli)
- **Security policy and advisories**: no SECURITY file on the extension repo page; advisories endpoint not queried (rate limit). — [GH-ext](https://github.com/superdesigndev/superdesign)
- **Agent-directed instructions (reported, not followed)**: INSTALL.md tells an AI agent to "Do EVERY step below in order, automatically": install the skill (`npx skills add ... -y`), `npm install -g @superdesign/cli@latest`, `superdesign login`, run `init`, generate a design. The skill calls `npx --yes @superdesign/cli@latest` (unpinned). — local clone `superdesign-skill/INSTALL.md`, `AGENTS.md`
- **Windows**: no mention of Windows or PowerShell in the skill README, INSTALL or AGENTS. CLI needs Node 18+. Windows behavior not tested. — grep of local clone, [npm-cli](https://registry.npmjs.org/@superdesign/cli)

### Inferences
- Inference: unpinned `npx --yes ...@latest` plus a hosted login means supply-chain and data-flow risk; adoption would need a pinned CLI version and a review of what `init` sends (it scans the repo and writes `.superdesign/init/`).
- Inference: the skill does not work offline or without an account.

### Gaps
- CLI source not read; telemetry content, what `init` uploads, and Windows behavior are unverified.
- GitHub security advisories not queried.

## 4. External reception

### Takeaway
Reception is thin and mostly from the 2025 launch. No independent hands-on review or evaluation of the current skill or web app was found.

### Cited Findings
- **Show HN, 2025-06-25**: 24 points, 8 comments, mostly short praise; the founder said the Claude Code SDK it used was "quite expensive & slow" and v0.005 produced static HTML only. — [HN](https://news.ycombinator.com/item?id=44376003)
- **Geeky Gadgets, 2025-07-25**: promotional, no hands-on test, no limitations named. — [article](https://www.geeky-gadgets.com/superdesign-open-source-ai-design-agent/)
- **Directory listing**: no user reviews or discussions on everydev. — [everydev](https://www.everydev.ai/developers/superdesign)
- **Marketplace ratings**: about 3.5 stars from 3 ratings (VS Code); 5.0 from 1 review (Open VSX). — [VSM](https://marketplace.visualstudio.com/items?itemName=iganbold.superdesign), [OVSX](https://open-vsx.org/api/iganbold/superdesign)
- **Web search 2026-11-28**: only product descriptions and directory listings; no critical review. — web search

### Inferences
- Inference: stars and installs are the only evidence of use; output quality of the current hosted product has no independent check.

### Gaps
- Reddit, X, YouTube and the content of the 67 open GitHub issues were not read.
