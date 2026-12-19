# code-simplifier (anthropics/claude-plugins-official): does it stop over-engineering?

Read 2026-12-05. Target commit `0222014e`. Line numbers refer to
[agent](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/plugins/code-simplifier/agents/code-simplifier.md).
Harness rules as in alternatives_and_fit.md.

## 1. Which over-engineering kinds does the text address?

### Takeaway
The plugin addresses only one kind: unneeded complexity inside code that already
exists. It says nothing about unrequested features, files, tests or scope. Its first
rule, preserve all functionality, makes it keep any extra feature an agent added. It
runs after the code is written, so it cannot stop the agent from writing it.

### Cited Findings
| Kind | Plugin text | Effect |
| :--- | :--- | :--- |
| YAGNI / unrequested features | L11: "All original features, outputs, and behaviors must remain intact." | Keeps them. No line asks whether a feature was requested. |
| Minimal diff | L41: scope = code "recently modified or touched". | Limits where it edits, not how big the original change is. L52 adds an unrequested rewrite pass. |
| Abstractions | L26: "Eliminating redundant code and abstractions"; L37: avoid removing "helpful abstractions". | Partial: it may remove a redundant layer, but L37 lets it keep one it judges helpful. |
| Extra files | — | Not addressed. |
| Unrequested tests | — | Not addressed. |
| Unrequested refactors | L28: "Consolidating related logic"; L15-L20: TS style rules. | Can cause refactors itself (style churn, consolidation). |
| Verification | L48: "Ensure all functionality remains unchanged" with no check. | Unverified claim ([#4785](https://github.com/anthropics/claude-plugins-official/issues/4785)). |

### Inferences
- Inference: the plugin is a quality cleanup, not a scope guard. Over-engineering is
  mostly a scope problem (doing more than asked), and the plugin treats extra scope as
  behavior to protect.
- Inference: L52 ("without requiring explicit requests") is itself the over-reach the
  User wants to prevent: an extra edit pass nobody requested.

### Gaps
- No behavioral run: the User chose static evaluation, so how often the model removes
  added abstractions in practice is not measured.

## 2. Comparison with this Harness's rules

### Takeaway
The Harness rules act before and during the change and cover more kinds: smallest
coherent change, no undocumented product defaults, no unit tests without authority,
and evidence before claiming done. The Harness has no explicit rule naming unrequested
abstractions, files or refactors; the plugin does not supply one either.

### Cited Findings
- **#075 L35-L36** covers minimal diff and unrequested product behavior ("do not choose an
  undocumented default that expands product policy"). — [#075](../../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md)
- **#058** covers unrequested unit tests. — [#058](../../../../docs-harness/project-constraints/1115-unit-test-authority.md)
- **#075 L62** requires executable or observable evidence; the plugin's L48 does not. — [#075](../../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md)
- **No Harness line read** names "abstraction", "new file" or "refactor not requested" as
  a forbidden expansion. — constraint files loaded at session start, 2026-12-05

### Inferences
- Inference: the gap worth closing is a one-line clause in #075 (no new abstractions,
  files or refactors beyond the request), not this plugin. A sibling study may supply
  better wording.

### Gaps
- The whole Harness was not searched (search-worker gate); a rule elsewhere may exist.
