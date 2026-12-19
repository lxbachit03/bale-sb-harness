# code-simplifier (anthropics/claude-plugins-official): maturity, license and risk

Read 2026-12-05. Marketplace commit `0222014ee4c005916dd3662a736fa3d0409b89ab`.
Sources: [repo API] = <https://api.github.com/repos/anthropics/claude-plugins-official>;
[commits API] = <https://api.github.com/repos/anthropics/claude-plugins-official/commits?path=plugins/code-simplifier>;
[issues search] = <https://api.github.com/search/issues?q=repo:anthropics/claude-plugins-official+code-simplifier>.
All API reads were unauthenticated on 2026-12-05 and returned data (no 403).

## 1. Age, activity and ownership

### Takeaway
The plugin is a small Anthropic-owned prompt, added on 2026-01-09 and almost unchanged
since. The marketplace repository is large and busy, but its star count measures the
marketplace, not this plugin. No install count for the plugin was found.

### Cited Findings
- **Marketplace repo**: 49,168 stars, 5,203 forks, 1,357 open issues and PRs, 276 watchers,
  created 2025-11-20, last push 2026-12-05T02:20:47Z (2026-12-05). — [repo API](https://api.github.com/repos/anthropics/claude-plugins-official)
- **Plugin history**: two commits touch `plugins/code-simplifier`: `ceb9b72b` "Add
  code-simplifier plugin" by Boris Cherny, 2026-01-09; `aecd4c85` "Add Apache 2.0 LICENSE
  files to all internal plugins", 2026-02-20. The prompt text has not changed since
  2026-01-09. — [commits API](https://api.github.com/repos/anthropics/claude-plugins-official/commits?path=plugins/code-simplifier)
- **Twin copy**: `plugins/pr-review-toolkit/agents/code-simplifier.md` has the same body;
  only its description differs (a long description with three `<example>` blocks). — `diff` on the clone, 2026-12-05
- **Version**: `1.0.0`, never bumped. — [manifest](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/plugins/code-simplifier/.claude-plugin/plugin.json)

### Inferences
- Inference: the aggregator star figure from the 2026-12-05 web-research worker (if it
  quoted ~49k) belongs to the whole marketplace. The plugin has no stars of its own.

### Gaps
- Install or usage counts are not published in the repository or API.

## 2. Tests, known defects and license

### Takeaway
The plugin has no tests and no verification step. Open issues report four behavior
defects that are still in the text: JS/TS-only standards, edits to string literals,
rewrites of Markdown prompts, and an unverified "functionality unchanged" claim. The
license is Apache-2.0.

### Cited Findings
- **Issue search**: 33 results for `code-simplifier` on 2026-12-05. — [issues search](https://api.github.com/search/issues?q=repo:anthropics/claude-plugins-official+code-simplifier)
- **#204 (open, 2026-01-12, 7 reactions)**: the prompt hard-codes ES-module and React
  standards "that don't apply to all projects", for example a Rust project. — [#204](https://github.com/anthropics/claude-plugins-official/issues/204)
- **#208 (open, 2026-01-12)**: in a Python script, the agent edited multi-line LLM prompt
  strings, which changed behavior. — [#208](https://github.com/anthropics/claude-plugins-official/issues/208)
- **#297 (open, 2026-01-28)**: the agent rewrites prompt `.md` files, docs and YAML/JSON,
  because "code" is undefined. — [#297](https://github.com/anthropics/claude-plugins-official/issues/297)
- **#4785 (open, 2026-08-02)**: agent L43-L50 claims functionality is unchanged with no
  test, build or type check. — [#4785](https://github.com/anthropics/claude-plugins-official/issues/4785)
- **#6307 (open, 2026-09-25)**: request to read `AGENTS.md` alongside `CLAUDE.md` in internal
  plugins. — [#6307](https://github.com/anthropics/claude-plugins-official/issues/6307)
- **#1304 (open, 2026-04-08)**: reports a scope bug in `/simplify` under git worktrees and
  calls it "code-simplifier plugin". The plugin ships no skill or `git diff` command, so
  the report concerns Claude Code's bundled `/simplify`. — [#1304](https://github.com/anthropics/claude-plugins-official/issues/1304)
- **License**: Apache-2.0 for the repository and a per-plugin `LICENSE`. — [repo API](https://api.github.com/repos/anthropics/claude-plugins-official); [commit aecd4c85](https://github.com/anthropics/claude-plugins-official/commit/aecd4c85)
- **Security advisories**: none relevant; the plugin runs no code. — clone listing

### Inferences
- Inference: the gap between the official label and the open defects is the main risk.
  The prompt has stayed fixed for 11 months while these issues stay open.
- Inference: supply-chain risk is low (no code, Anthropic-owned), but an unpinned
  marketplace can change the prompt without a version bump.

### Gaps
- Whether Anthropic plans to fix #204/#208/#297 is not stated in the issues read.
