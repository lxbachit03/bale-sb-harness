# Vibe Check MCP (PV-Bhat/vibe-check-mcp-server): maturity, license and risk

Read 2026-12-05. Commit `ed8452f` (2026-08-20). Sources: [repo] (files at that commit), [gh-web] = https://github.com/PV-Bhat/vibe-check-mcp-server (web page read with curl, because the unauthenticated GitHub API answered 403 rate limit on 2026-12-05), [npm] = https://registry.npmjs.org/@pv-bhat/vibe-check-mcp , [npm-dl] = https://api.npmjs.org/downloads/point/last-month/@pv-bhat/vibe-check-mcp , git history from a blob-less clone.

## 1. Age, activity and maintainers

### Takeaway
About 20 months old, 507 stars, one main author. The project declared itself in maintenance mode in March 2026; the last commit is a dependency refresh on 2026-08-20.

### Cited Findings
- **Stars / forks / open issues / open PRs**: 507 / 67 / 2 / 10 (2026-12-05). — [gh-web](https://github.com/PV-Bhat/vibe-check-mcp-server)
- **First commit** 2025-03-22, **last commit** 2026-08-20, **282 commits** (git history, 2026-12-05). — [gh-web commits](https://github.com/PV-Bhat/vibe-check-mcp-server/commits/main)
- **Authors**: "Pruthvi" 156 + "Pruthvi B." 102 + "PV-Bhat" 8 = 266 of 282 commits (94%) from the owner; next contributors have 3 commits each, one of them "Claude". — git history
- **Maintenance mode**: "Active feature development has ended; only maintenance patches (security and bug fixes) are published." — [repo/README.md](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/README.md); v2.8.0 "Final maintenance release" 2026-03-30 — [repo/CHANGELOG.md](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/CHANGELOG.md)
- **Downloads**: 947 npm downloads from 2026-11-04 to 2026-12-03. — [npm-dl](https://api.npmjs.org/downloads/point/last-month/@pv-bhat/vibe-check-mcp)
- **Adoption claims (self-reported)**: "5k+ monthly calls on Smithery.ai", "PulseMCP Most Popular (This Week)" week of 13 Oct 2025. Not checked independently. — [repo/README.md](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/README.md)

### Inferences
- Inference: bus factor is one. Maintenance mode means the over-engineering behaviour will not improve upstream.

### Gaps
- Contributor and release counts via the GitHub API were not read (403); git history was used instead.

## 2. Releases and supply chain

### Takeaway
The npm package that the README's `npx` command runs is **2.7.6 from 2025-11-06**. Versions 2.8.0, 2.8.1 and 2.9.0, which carry all the documented security fixes, exist only as commits: there is no tag, GitHub release or npm version for them.

### Cited Findings
- **npm latest = 2.7.6**, 7 versions, last publish 2025-11-06, one maintainer `pv-bhat`. — [npm](https://registry.npmjs.org/@pv-bhat/vibe-check-mcp)
- **GitHub releases** end at v2.7.6 (2025-11-06); **tags** end at v2.7.6. — [gh-web releases](https://github.com/PV-Bhat/vibe-check-mcp-server/releases), `git tag`
- **Changelog says** v2.8.1 "ships all v2.8.0 fixes to npm" and v2.9.0 resolved "10 advisories (6 high)" plus 14 in v2.8.0, including MCP SDK 1.26.0 "(cross-client data-leak fix)". — [repo/CHANGELOG.md](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/CHANGELOG.md)
- **HTTP defaults before 2.9.0**: "CORS now defaults to loopback origins instead of `*`" and Host-header validation is new in 2.9.0. — [repo/README.md "What's New in v2.9.0"](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/README.md)
- **Repository security advisories**: none published (2026-12-05). — [gh-web advisories](https://github.com/PV-Bhat/vibe-check-mcp-server/security/advisories)
- **Dependencies** (repo 2.9.0): `@google/genai`, `@modelcontextprotocol/sdk`, `axios`, `express`, `openai`, `execa`, `cors`, `diff`, `dotenv`, `commander`, `semver`, all with caret ranges. — [repo/package.json](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/package.json)
- **Tests**: 24 test files under `tests/` (vitest), CI workflow `ci.yml`. Not run here. — [repo/tests](https://github.com/PV-Bhat/vibe-check-mcp-server/tree/ed8452f2d626011526b0c62f7be7d0a6f67794c1/tests)

### Inferences
- Inference: a user who follows the README gets 2.7.6, with the dependency versions and wildcard CORS that the changelog calls vulnerable. To get 2.9.0 one must build from source, which the `rnd` rules forbid here and which adds a build step to any adoption.
- Inference: `npx -y` without a pinned version re-resolves on every start; a future publish would run unreviewed code.

### Gaps
- Which advisories affect 2.7.6 in practice was not checked (no `npm audit` run; nothing installed).

## 3. License and governance

### Takeaway
MIT. Single owner controls repo, npm package and the CPI research.

### Cited Findings
- **License**: MIT. — [repo/LICENSE](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/LICENSE)
- **Author / initiative**: Pruthvi Bhat, MURST. — [repo/README.md "Author Credits"](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/README.md)

### Inferences
- Inference: the license allows copying the four fallback questions or category names with attribution; nothing else needs to be taken.

### Gaps
- None material.
