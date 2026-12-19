# Taste Skill (Leonxlnx/taste-skill): maturity, license and risk

Read 2026-12-06 at commit `952435f` (main). Sources: GitHub REST API, unauthenticated
([repo](https://api.github.com/repos/Leonxlnx/taste-skill),
[releases](https://api.github.com/repos/Leonxlnx/taste-skill/releases),
[contributors](https://api.github.com/repos/Leonxlnx/taste-skill/contributors),
[issues](https://api.github.com/repos/Leonxlnx/taste-skill/issues)),
[CHANGELOG](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/CHANGELOG.md),
[LICENSE](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/LICENSE),
[skills.sh page](https://skills.sh/leonxlnx/taste-skill/design-taste-frontend) and
[Agent Trust Hub audit](https://skills.sh/leonxlnx/taste-skill/design-taste-frontend/security/agent-trust-hub)
(both fetched 2026-12-06).

## 1. Age, activity and maintainers

### Takeaway
The repository is about 9.5 months old and very popular: 126,261 stars and 8,576 forks
on 2026-12-06. It is a one-maintainer project: Leonxlnx wrote 280 of about 326 counted
contributions. Releases are frequent and breaking: nine releases between 2026-10-13 and
2026-11-07, and a 2.5.0 rewrite that moved or removed most earlier skills.

### Cited Findings
- **Created** 2026-02-19; last push 2026-12-04; main's last commit 2026-11-26
  (`952435f`); 328 commits on main. — [API repo](https://api.github.com/repos/Leonxlnx/taste-skill), [API commits](https://api.github.com/repos/Leonxlnx/taste-skill/commits?per_page=1) (2026-12-06)
- **Popularity**: 126,261 stars, 8,576 forks, 301 watchers (API, 2026-12-06). skills.sh
  shows 870.2K installs and "First seen Feb 21, 2026" (self-reported by the registry;
  the page does not say whether installs are unique). — [API repo](https://api.github.com/repos/Leonxlnx/taste-skill), [skills.sh](https://skills.sh/leonxlnx/taste-skill/design-taste-frontend)
- **Contributors**: 27 entries; Leonxlnx 280, `cursoragent` 13, the next 5 or fewer each. — [API contributors](https://api.github.com/repos/Leonxlnx/taste-skill/contributors?anon=1) (2026-12-06)
- **Releases**: v2.0.0 (2026-10-13), v2.1.0 to v2.1.3 (2026-10-18 to 2026-10-19), v2.1.4
  (2026-10-20), v2.1.5 (2026-10-24), v2.5.0 (2026-11-04), v2.5.1 (2026-11-07). — [API releases](https://api.github.com/repos/Leonxlnx/taste-skill/releases) (2026-12-06)
- **Churn**: the README "Moved skills" table lists 11 former skills moved to
  `taste-skill-classics` (7) or `imagegen-skills` (4), one merged, one removed; issue #193 reports
  that 2.5.0 removed `references/research.md` that other skills still cited. — [README](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/README.md), [#193](https://github.com/Leonxlnx/taste-skill/issues/193)
- **Open issues**: 15 open issues and 125 PRs in total (search API, 2026-12-06). — [search](https://api.github.com/search/issues?q=repo:Leonxlnx/taste-skill+type:issue+state:open)
- **Unreleased work**: branches `v2.5.2`, `v2.5.3`, `v2.5.4` exist; `v2.5.4` (commit
  `cd3c24f`, 2026-12-04) has diverged from main, 68 commits ahead and 7 behind. — [API branches](https://api.github.com/repos/Leonxlnx/taste-skill/branches), [API compare](https://api.github.com/repos/Leonxlnx/taste-skill/compare/main...cd3c24f) (2026-12-06)

### Inferences
- Inference: bus factor is one; behaviour can change weekly and install names have
  already been reshuffled once.

### Gaps
- Install counts on skills.sh are not independently checked.

## 2. Tests, license and governance

### Takeaway
MIT license. CI checks only that frontmatter parses, text is clean UTF-8 and scripts parse
(`node --check`); it does not run the checkers. The README carries paid sponsor slots and
an affiliate link, and promotes a separate product, TasteCode.

### Cited Findings
- **License**: MIT, "Copyright (c) 2026 Leonxlnx". — [LICENSE](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/LICENSE)
- **CI**: one workflow, three steps: frontmatter parse (with `yaml@2.6.1`), text encoding,
  `node --check` on every script. — [check-skills.yml](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/.github/workflows/check-skills.yml)
- **Sponsorship**: the README sponsor table has an HTML comment "paid through
  ~2026-12-24" for one sponsor, and a Kimi affiliate link ("10% bonus API credits"). — [README](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/README.md)
- **Related product**: TasteCode, "Taste Skill as a desktop app", described on the site as
  free, open source and in beta. — [README](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/README.md), [site](https://www.tasteskill.dev/)

### Inferences
- Inference: no automated test proves that the checkers behave as described; the
  examples in the README are the only proof of output quality.

### Gaps
- Governance beyond the single maintainer (no CODEOWNERS, no SECURITY.md at `952435f`) is
  not documented. The maintainer says a SECURITY.md ships with the next release.

## 3. Security and supply chain

### Takeaway
At `952435f` an external review found that the local servers can serve files outside the
served folder and that headless Chrome opens an unauthenticated debugging port (#202).
The fix is on the unreleased `v2.5.4` branch, not on main. One registry audit rates an
older commit Fail/CRITICAL; the flagged file was removed in 2.5.0. Network access happens
for fonts, icons, photos and, during the Stop hook, any external resource the page links.

### Cited Findings
- **#202** (opened 2026-11-11, open on 2026-12-06): servers in `shoot.mjs`,
  `consistency.mjs`, `effects.mjs`, `moments.mjs`, `perf.mjs` follow symlinks out of the
  root, some use `startsWith(root)` without a separator; Chrome runs with
  `--remote-debugging-port=0`. The maintainer replied 2026-12-04 that `v2.5.4` binds one
  server to 127.0.0.1, refuses outside paths and uses `--remote-debugging-pipe`. — [#202](https://github.com/Leonxlnx/taste-skill/issues/202)
- **Local confirmation**: `shoot.mjs` line 321 spawns Chrome with
  `--remote-debugging-port=0` at `952435f`. — [shoot.mjs](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/scripts/shoot.mjs)
- **#211** (open): the README "understates network access during the Stop hook": the gate's
  Chrome loads any external stylesheet the page links. — [#211](https://github.com/Leonxlnx/taste-skill/issues/211)
- **#207** (open): scripts write fixed-name output files through symbolic links. — [#207](https://github.com/Leonxlnx/taste-skill/issues/207)
- **Agent Trust Hub** (Gen, analyzed 2026-11-02): Fail, CRITICAL; labels
  EXTERNAL_DOWNLOADS, COMMAND_EXECUTION, INDIRECT_PROMPT_INJECTION; flagged
  `library/sites.json` and two blacklisted URLs. skills.sh also lists Snyk: Warn. — [audit](https://skills.sh/leonxlnx/taste-skill/design-taste-frontend/security/agent-trust-hub), [skills.sh](https://skills.sh/leonxlnx/taste-skill/design-taste-frontend)
- **#233** (closed 2026-12-03): the maintainer states `library/sites.json` was removed in
  2.5.0 (commit `f2d1470`) and the audit ran on an older commit. At `952435f` the clone has
  no `library/sites.json` and no `scripts/lib/`. — [#233](https://github.com/Leonxlnx/taste-skill/issues/233); local listing
- **Hosts contacted by scripts** (grep of URLs in `scripts/*.mjs` at `952435f`):
  `fonts.googleapis.com`, `fonts.gstatic.com`, `cdn.jsdelivr.net`, `github.com`,
  `commons.wikimedia.org`, `upload.wikimedia.org`, `picsum.photos`; servers on
  `127.0.0.1`. — local grep; [scripts](https://github.com/Leonxlnx/taste-skill/tree/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/scripts)
- **Pinning**: `npx skills add` and the Codex marketplace entry (`"ref": "main"`) take main,
  not a tag. — [README](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/README.md), [.agents/plugins/marketplace.json](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/.agents/plugins/marketplace.json)
- **Tessl registry**: review, quality and evals pages show no data for `952435f`; the
  security scan says "Failed to scan" (fetched 2026-12-06). — [Tessl security](https://tessl.io/registry/skills/github/Leonxlnx/taste-skill/design-taste-frontend/security)

### Inferences
- Inference: the maintainer responds to security reports within weeks, but main still
  ships the #202 behaviour on 2026-12-06.
- Inference: the skill instructs the agent to run its own Node scripts; with a frontmatter
  Stop hook, code from an unpinned main runs at every stop after invocation.

### Gaps
- No CVE or GitHub security advisory exists (the advisories endpoint returned an empty
  list on 2026-12-06). The `v2.5.4` fix was not read line by line.
