# Superpowers (obra/superpowers): maturity, license and risk

Read 2026-12-05 at commit `22f0b463` (v7.0.2). Figures come from the
unauthenticated GitHub REST API ([api-repo], [api-releases],
[api-contributors], [api-advisories], [api-search]) and from files at the pinned
commit ([LICENSE], [AGENTS], [server], [README]). The `gh` CLI was not
installed, so the API was read with `curl`.

## 1. Age, activity and popularity

### Takeaway
The project is 14 months old, very active and extremely popular. The roughly
330k-star figure that the earlier worker could not verify is correct: the API
gives 332,904 stars on 2026-12-05.

### Cited Findings
- **Created** 2025-10-09; **last push** 2026-11-28; not archived; default
  branch `main`. — [api-repo], 2026-12-05
- **Stars 332,904; forks 29,833; watchers 1,211.** — [api-repo], 2026-12-05
- **Commits**: 687 on `main`, 1,047 on `dev` (from the API `Link` header page
  count with `per_page=1`). `dev` head `d4b6d3be`, 2026-11-24. — [api-commits-main],
  [api-commits-dev], 2026-12-05
- **Releases**: 17 GitHub releases, 39 tags. Recent: v7.0.2 2026-11-03, v7.0.1
  2026-10-21, v7.0.0 2026-10-10, v6.4.2 2026-09-25, v6.4.1 2026-09-19, v6.3.0
  2026-08-12. — [api-releases], 2026-12-05
- **Release notes**: `RELEASE-NOTES.md` is 120,808 bytes. — [pin]

### Inferences
- Inference: about one major version every three to four months. Skill text
  changes often, so any borrowed text must be re-read against a pinned commit.

### Gaps
- No download or install counts; the README says skills give creators no usage
  feedback. — [README]

## 2. Maintainers and governance

### Takeaway
One person dominates. Jesse Vincent (`obra`) made 529 of the listed
contributions; the next is 79. A company, Prime Radiant, sells commercial
support. Outside contributions face a very strict gate.

### Cited Findings
- **Contributors**: 44 including anonymous (Link header). Top: obra 529,
  arittr 79, clkao 8, then 3 or fewer each. — [api-contributors], 2026-12-05
- **Owner type**: personal account (`User`), not an organization. — [api-repo]
- **Company**: "built by Jesse Vincent and the rest of the folks at Prime
  Radiant"; commercial services via `sales@primeradiant.com`. — [README]
- **Contribution gate** (self-reported): "This repo has a 94% PR rejection
  rate." New skills are generally not accepted; "compliance" rewrites to
  Anthropic's skill guidance are refused without eval evidence. — [AGENTS]
- **Measured PR outcome**: 240 merged PRs, 996 closed without merge, 173 open,
  216 open issues (GitHub search API, 2026-12-05). Of closed PRs, 80.6% were
  not merged. — [api-search]

### Inferences
- Inference: the 94% claim and the 80.6% measure differ in method (the project
  may count PRs merged by hand into `dev` as rejected, or count differently).
  Both show a strict gate.
- Inference: bus factor is about one. Direction follows one maintainer's
  testing, which the maintainer defends: in issue #832 a 69% line cut was closed
  the same day, with the reply that the tables "are based on extensive testing
  and real world use." — [issue-832]

### Gaps
- The exact meaning of "94%" is not documented.

## 3. License, tests and security

### Takeaway
MIT license. Zero runtime dependencies by policy. There are 79 test files, but
skill behaviour is tested in a separate evals repository. No security
advisories are published. One opt-out telemetry call exists.

### Cited Findings
- **License**: MIT (`LICENSE`, API `spdx_id: MIT`). — [LICENSE], [api-repo]
- **Dependencies**: "Superpowers is a zero-dependency plugin by design." — [AGENTS]
- **Tests**: 79 files under `tests/` per host (antigravity, codex, opencode,
  hooks, skill-size, brainstorm-server …). Skill-behaviour evals live in
  `prime-radiant-inc/superpowers-evals`, cloned into `evals/`. — [pin], [README]
- **Security advisories**: the API returned an empty list. — [api-advisories],
  2026-12-05
- **Telemetry**: the brainstorming visual companion loads
  `https://primeradiant.com/brand/superpowers-visual-brainstorming-logo.png?v=<version>`.
  It is off when `SUPERPOWERS_DISABLE_TELEMETRY`, `DISABLE_TELEMETRY` or
  `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` is set. — [server], [README]
- **Local server**: binds `127.0.0.1` by default (`BRAINSTORM_HOST` overrides)
  with a token in the URL. — [server]

### Inferences
- Inference: data leaves the machine only through the optional logo request,
  which sends the version number. The skills themselves send nothing.
- Inference: supply-chain risk sits in unpinned installs. OpenCode installs
  from `git+https://github.com/obra/superpowers.git` with no tag, so every
  session can pick up new prompt text. The Claude official marketplace pins a
  commit.

### Gaps
- The evals repository and its results were not read.
- Hook behaviour on Windows was read, not run.

## 4. Reception and independent checks

### Takeaway
Reception is broad but mostly opinion. No independent benchmark of v7 was
found. Reviewers agree it suits multi-hour feature work and adds friction to
small fixes.

### Cited Findings
- **Opinion, 2026-08-12**: "Throwaway scripts and one-file prototypes get
  nothing out of it"; it fits "a multi-hour feature in a codebase that already
  has tests." — [botmonster]
- **Issue #832, 2026-03-19**: a user proposed a 69% line cut (3,150 → 977
  lines) and argued that line count drives per-invocation token cost. The
  maintainer closed it the same day. — [issue-832]
- **Search-engine summaries** mention a 500-task Codex test, a 14% token cut in
  a 12-session A/B, and a "~50% fewer tokens" release claim for v6.0. None of
  these could be checked: the Towards AI article returned HTTP 403. — [towardsai]

### Inferences
- Inference: the effect of v7 on cost or quality is not established
  independently for this Harness's models.

### Gaps
- Paywalled and 403 pages were not read. No benchmark was run.

[pin]: https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7
[LICENSE]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/LICENSE
[AGENTS]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/AGENTS.md
[README]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/README.md
[server]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/scripts/server.cjs
[api-repo]: https://api.github.com/repos/obra/superpowers
[api-releases]: https://api.github.com/repos/obra/superpowers/releases
[api-contributors]: https://api.github.com/repos/obra/superpowers/contributors?anon=1
[api-commits-main]: https://api.github.com/repos/obra/superpowers/commits?sha=main
[api-commits-dev]: https://api.github.com/repos/obra/superpowers/commits?sha=dev
[api-advisories]: https://api.github.com/repos/obra/superpowers/security-advisories
[api-search]: https://api.github.com/search/issues?q=repo:obra/superpowers+type:pr+is:merged
[issue-832]: https://github.com/obra/superpowers/issues/832
[botmonster]: https://botmonster.com/coding/superpowers-skills-framework-for-coding-agents/
[towardsai]: https://pub.towardsai.net/what-is-superpowers-where-it-is-a-must-and-where-it-is-not-8c540af07ffa
