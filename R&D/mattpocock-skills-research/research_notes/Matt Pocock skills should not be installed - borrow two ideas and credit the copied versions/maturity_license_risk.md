# Matt Pocock's skills (mattpocock/skills): maturity, license and risk

Read 2026-12-05. Commit `4536c43243015826ff5a107fa6379f3f2419ae6c`. Sources: [api] =
https://api.github.com/repos/mattpocock/skills; [rel] =
https://api.github.com/repos/mattpocock/skills/releases; [B] =
`https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c`.

## 1. Age, activity and governance

### Takeaway
The repository is ten months old, very popular and actively released. One person owns
it and curates it closely: new-skill proposals are closed, and issues must show an
observed failure.

### Cited Findings
- **Figures (2026-12-05)**: created 2026-02-03; last push 2026-12-05; 339,989 stars;
  28,799 forks; 247 open issues; 1,716 watchers; license MIT. — [api]
- **Releases**: v1.3.2 (2026-10-29), v1.3.1 and v1.3.0 (2026-10-04), v1.2.3
  (2026-08-06), v1.2.2 (2026-08-05). — [rel]
- **Contributors**: about 10 by the GitHub contributors endpoint (`per_page=1&anon=1`,
  last page 10). —
  [contributors](https://api.github.com/repos/mattpocock/skills/contributors?per_page=1&anon=1)
- **Churn**: 29 pending changesets (counted from the `.changeset/` listing, excluding
  `README.md` and `config.json`) at the pinned commit, including new in-progress
  skills (`software-factory`, `perfect-docs`). —
  [B/.changeset](https://github.com/mattpocock/skills/tree/4536c43243015826ff5a107fa6379f3f2419ae6c/.changeset)
- **Governance**: "This repo is the set of skills I use every day. It is curated";
  "New skills: proposals and contributions are closed". —
  [B/SCOPE.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/SCOPE.md)
- **Funnel**: the README and plugin homepage point to a newsletter ("~60,000 other
  devs", self-reported). — [B/README.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/README.md)

### Inferences
- Inference: the skills change often (four minor releases in six months, many
  changesets). An auto-updating plugin would change agent behaviour in this Harness
  without a Harness review.

### Gaps
- Star growth history and download counts were not checked.

## 2. Tests and checks

### Takeaway
The repo checks structure, not behaviour. CI checks frontmatter and the plugin version.
No evals of skill behaviour are shipped.

### Cited Findings
- **Scripts**: `check-frontmatter`, `check-plugin-version`, `changeset`; dev
  dependencies only `@changesets/*` and `yaml`. —
  [B/package.json](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/package.json)
- **Workflows**: `check.yml`, `release.yml`, `needs-info.yml`, `triage-label.yml`. —
  [B/.github/workflows](https://github.com/mattpocock/skills/tree/4536c43243015826ff5a107fa6379f3f2419ae6c/.github/workflows)

### Inferences
- Inference: quality rests on the author's daily use and the issue bar, not on replay
  tests like the Harness's own evals.

### Gaps
- The contents of `check.yml` were not read in detail.

## 3. License, security and supply chain

### Takeaway
MIT, no published advisories, no runtime code in the promoted skills apart from two
template shell scripts. The real supply-chain risks are auto-update and the `npx`
installer, not the skill text. MIT asks that copies keep the copyright notice.

### Cited Findings
- **License**: MIT, "Copyright (c) 2026 Matt Pocock"; "The above copyright notice and
  this permission notice shall be included in all copies or substantial portions of
  the Software." — [B/LICENSE](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/LICENSE)
- **Advisories**: the security-advisories endpoint returned an empty list on
  2026-12-05. — [advisories](https://api.github.com/repos/mattpocock/skills/security-advisories)
- **Shipped scripts**: `diagnosing-bugs/scripts/hitl-loop.template.sh` and
  `wizard/template.sh` are templates the agent adapts; `misc/git-guardrails-claude-code`
  has a hook script but is not in the plugin. — [B/skills](https://github.com/mattpocock/skills/tree/4536c43243015826ff5a107fa6379f3f2419ae6c/skills)
- **Install surfaces**: `npx skills@latest` (runs the latest `skills` npm package) and
  auto-updating plugins on Claude Code, Codex and Copilot. — [B/README.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/README.md)
- **Data leaving the machine**: the skills themselves send nothing; `to-spec`,
  `to-tickets`, `triage` and `wayfinder` publish to GitHub or GitLab through `gh` or
  `glab` once set up. — [B/skills/engineering/setup-matt-pocock-skills/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/setup-matt-pocock-skills/SKILL.md)

### Inferences
- Inference: borrowing text is low risk; installing brings unreviewed future changes
  and outward publishing paths.

### Gaps
- The `skills` npm package was not audited; it was out of scope because nothing is
  installed.
