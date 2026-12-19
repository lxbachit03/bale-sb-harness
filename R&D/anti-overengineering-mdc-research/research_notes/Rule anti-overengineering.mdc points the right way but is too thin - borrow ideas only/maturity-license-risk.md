# anti-overengineering.mdc (PatrickJS/awesome-cursorrules): maturity, license and risk

Read 2026-12-05. Sources: [repo API] = <https://api.github.com/repos/PatrickJS/awesome-cursorrules>;
[commits API] = <https://api.github.com/repos/PatrickJS/awesome-cursorrules/commits?path=rules/anti-overengineering.mdc>;
[moyu] = <https://github.com/uucz/moyu> (GitHub web page, not signed in, read by a fetch
agent on 2026-12-05 because the API answered 403 after 60 unauthenticated calls).

## 1. How mature is the rule and its host list?

### Takeaway
The list is large and popular; the rule is new and barely touched. It has existed since
2026-05-11 with two commits, both by the list's maintainer, and no tests, issues or
benchmarks of its own.

### Cited Findings
- **List**: 41,207 stars, 3,571 forks, 147 open issues and PRs, 254 watchers; created 2024-09-16; last push 2026-05-30; not archived. — [repo API], 2026-12-05
- **Rule history**: 2 commits (`5cadd52` 2026-05-11, `4467ad4` 2026-05-13), both by `PatrickJS`. No later edit in the ~7 months to 2026-12-05. — [commits API]
- **No evaluation** ships with the rule. The 47% figure in PR #218's description was removed in the salvage. — [PR218](https://github.com/PatrickJS/awesome-cursorrules/pull/218), [salvage](https://github.com/PatrickJS/awesome-cursorrules/commit/5cadd52ebda0b578846424c7d11877f06958d4cb)
- **Upstream Moyu**: 322 stars, 13 forks, 43 commits, MIT, no release shown. — [moyu], browser/web read 2026-12-05
- **Upstream benchmark (self-reported)**: README describes 1,460 runs (10 models × 5 conditions × 12 scenarios × 3 trials). It reports Haiku 4.5 diff reduction 49.4% and, pooled across models, a lines-of-code reduction that is **not statistically significant (p = 0.25)**; B-class (legitimately large) tasks show no difference (p = 0.81). — [moyu] README, self-reported
- **PR figures not on README**: "66% code reduction" (PR #209) and "47% across 8 models" (PR #218) do not appear on the current Moyu README. — [moyu], [PR209](https://github.com/PatrickJS/awesome-cursorrules/pull/209)

### Inferences
- Inference: no independent evidence shows that this 3-sentence rule changes agent
  behaviour. The upstream author's own pooled result is null on line count; the
  claimed value is in removing specific patterns (extra docstrings, try/except,
  isinstance checks).

### Gaps
- Contributor count of the list not read (API rate limit 403 at the time).
- The Moyu `benchmark/` folder was not opened; whether raw data and scripts are there is
  not determined.

## 2. License and governance

### Takeaway
The list is CC0-1.0. The rule text derives from MIT-licensed Moyu without an MIT notice
in the file. For a Borrow verdict this does not matter: the Harness would restate the
ideas in its own words.

### Cited Findings
- **License**: `CC0-1.0` (SPDX from the repo API). — [repo API], 2026-12-05
- **Upstream license**: MIT. — [moyu]
- **Attribution**: the rule file carries no author or source line; the salvage commit message names PR #218. — [rule](https://github.com/PatrickJS/awesome-cursorrules/blob/b044f956f021b6e8877f16781bcfc466a6a120e9/rules/anti-overengineering.mdc), [salvage]
- **Governance**: one maintainer (`PatrickJS`) merges and rewrites contributions; the rule's original contributor PRs were closed unmerged. — [commits API], PR #209/#211/#218

### Inferences
- Inference: copying the file verbatim into a repository would mix a CC0 label with
  MIT-derived text. Restating three short ideas raises no license issue.

## 3. Risk (data, supply chain, platform)

### Takeaway
Risk is near zero. The rule is plain text with no code, network calls, hooks or package.

### Cited Findings
- **No executable content**: the file is Markdown with YAML frontmatter only. — [rule]
- **Prompt-injection surface**: none beyond its own instructions, which address the agent directly ("When unsure, ask"). — [rule]
- **Windows**: not applicable; no scripts.

### Gaps
- None material.
