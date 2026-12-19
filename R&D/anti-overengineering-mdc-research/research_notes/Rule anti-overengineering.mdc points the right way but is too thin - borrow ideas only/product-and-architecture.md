# anti-overengineering.mdc (PatrickJS/awesome-cursorrules): product and architecture

Read 2026-12-05. Target: `rules/anti-overengineering.mdc` at commit
[`b044f95`](https://github.com/PatrickJS/awesome-cursorrules/tree/b044f956f021b6e8877f16781bcfc466a6a120e9)
(repository head, 2026-05-30). Sources: [rule] =
<https://github.com/PatrickJS/awesome-cursorrules/blob/b044f956f021b6e8877f16781bcfc466a6a120e9/rules/anti-overengineering.mdc>;
[README] = the list's README line 243 at the same commit; [PR218] =
<https://github.com/PatrickJS/awesome-cursorrules/pull/218>; [salvage] = commit
[`5cadd52`](https://github.com/PatrickJS/awesome-cursorrules/commit/5cadd52ebda0b578846424c7d11877f06958d4cb).
Local clone: scratch folder, `git clone --depth 1`, plus `git fetch origin pull/218/head`.

## 1. What is the target, exactly?

### Takeaway
The target exists. It is one Cursor project-rule file of 13 lines, 80 words and 596 bytes.
It holds a three-line frontmatter, three "iron rules", one "do not" sentence with five
items, and one pre-delivery checklist sentence. It installs nothing, runs nothing and
ships no hooks, scripts or tests.

### Cited Findings
- **Size**: 13 lines, 80 words, 596 bytes (`wc`, 2026-12-05). — [rule]
- **Frontmatter**: `description: "Prevent AI over-engineering by keeping changes scoped, simple, and directly tied to the user's request"`, `globs: ["**/*"]`, `alwaysApply: false`. — [rule] lines 1–5
- **Iron rules**: "Only change what was asked. Simplest solution first. When unsure, ask." — [rule] line 8
- **Do-not list** (line 10): modify unrequested code; add abstractions without a concrete need; import unnecessary dependencies; rewrite entire files for small changes; add error handling for impossible scenarios. — [rule]
- **Checklist** (line 12): verify only requested code changed; check for simpler approaches; confirm no unrequested files were touched. — [rule]
- **Listed in README** under its category with the summary "Keeping changes scoped, simple, and directly tied to the user's request". — [README] line 243
- **No other file** in the repository mentions "over-engineering" as its subject; one-line YAGNI/KISS mentions sit inside stack rules (for example `python-llm-ml-workflow-cursorrules-prompt-file.mdc:104` "Do not over-engineer solutions"). — local `Grep` of the clone, 2026-12-05

## 2. Where does it come from?

### Takeaway
The maintainer PatrickJS wrote no new text. He salvaged the rule from contributor uucz's
closed PR #218 ("moyu.mdc"), renamed it, removed the Moyu branding and the self-reported
benchmark, and **dropped the clause on comments, docs and tests**. A later restructure
moved it from `rules-new/` to `rules/`.

### Cited Findings
- **Original**: PR #218 by `uucz`, opened 2026-04-01, closed unmerged 2026-05-11, added `rules-new/moyu.mdc` (11 lines, commit `ee54033`). — [PR218]
- **Salvage**: commit `5cadd52` by PatrickJS, 2026-05-11, "Salvage useful cursor rules from PR backlog … removing promotional wrapping"; lists PR #218 among its sources; adds `rules-new/anti-overengineering.mdc`. — [salvage]
- **Move**: commit `4467ad4`, 2026-05-13, PR #286 "Restructure rules: consolidate, rename, and clean files". Only these two commits touch the file. — [GitHub commits API, path filter](https://api.github.com/repos/PatrickJS/awesome-cursorrules/commits?path=rules/anti-overengineering.mdc), read 2026-12-05
- **Text changes against PR #218** (`diff`, 2026-12-05):
  - description lost "Reduces code output by 47% across 8 models";
  - `globs:` (empty) became `["**/*"]`, and `alwaysApply: false` was added;
  - "add abstractions without being asked" became "add abstractions without a concrete need";
  - "add comments/docs/tests without being asked" was **removed**.
- **Earlier, longer versions**: PR #209 (63 lines, closed 2026-04-01) by uucz carried a "Grinding vs Moyu" table ("No tests unless asked"), an "Anti-Grinding" table ("Called once — inline is better", "Two similar blocks beat a premature abstraction") and a six-item checklist ("Is my diff reviewable in 30 seconds?"); text read from `pull/209/head`. PR #211 (55 lines, closed 2026-04-01) describes the same three parts in its PR body; its file was not read. — [PR209](https://github.com/PatrickJS/awesome-cursorrules/pull/209), [PR211](https://github.com/PatrickJS/awesome-cursorrules/pull/211)

### Inferences
- Inference: the salvaged version is the weakest of the three upstream texts. It keeps
  the headline rules and loses the concrete examples and the tests clause.
- Inference: "without a concrete need" is looser than "without being asked". An agent
  can claim a need for almost any abstraction.

### Gaps
- The salvage commit gives no reason for dropping the tests clause.

## 3. How does a Cursor host load it?

### Takeaway
The `.mdc` frontmatter is Cursor-specific. With `alwaysApply: false` and a glob that
matches every file, Cursor would attach the rule whenever any file is in context. This
behaviour could not be checked against Cursor's docs in this run.

### Cited Findings
- **Docs unreachable**: on 2026-12-05 `https://cursor.com/docs/context/rules` answered `308 Permanent Redirect` to `https://docs.grok.com/build/agents-window/rules`, and `https://cursor.com/docs` redirected to `https://docs.grok.com/build`. We did not follow an off-domain redirect. — `curl -sI`, 2026-12-05
- **No other host format** ships with the rule: no `AGENTS.md`, `CLAUDE.md`, skill or Codex variant in the list for it. — [rule], local clone

### Inferences
- Inference (from Cursor's earlier public docs, not re-read): the four rule types are
  Always, Auto Attached (globs), Agent Requested (description) and Manual. This rule is
  "Auto Attached" to `**/*`, which is close to always-on.
- Inference: on Claude Code, Codex, OpenCode and Antigravity the frontmatter is
  meaningless. Only the 3 body sentences carry over, and they need a host file
  (`AGENTS.md`, a constraint or a skill) to load.

### Gaps
- Cursor's current rule semantics are not determined from a primary source in this run.
