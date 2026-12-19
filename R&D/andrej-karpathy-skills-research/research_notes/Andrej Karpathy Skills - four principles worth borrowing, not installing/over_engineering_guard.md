# Andrej Karpathy Skills (multica-ai/andrej-karpathy-skills): does it keep an agent from over-engineering?

Read 2026-12-05 at commit `2c60614`. Sources:
[CLAUDE.md](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/CLAUDE.md),
[EXAMPLES.md](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/EXAMPLES.md),
Harness constraints #075, #074, #058, #009. Static reading only; no agent was run.
The YGZ test is in [ygz_static_test.md](ygz_static_test.md).

## 1. Coverage of the over-engineering categories

### Takeaway
The text names five of the six categories directly: unrequested features, abstractions,
configurability, refactors and adjacent edits. It says nothing about unrequested files
as such, and it pushes **toward** more tests, not fewer. The rules are prompts, not
enforcement: nothing checks the diff.

### Cited Findings
| Category | Target rule | Line |
| :--- | :--- | :--- |
| Unrequested features | "No features beyond what was asked." | CLAUDE.md:21 |
| Abstractions | "No abstractions for single-use code." | CLAUDE.md:22 |
| Configurability | "No "flexibility" or "configurability" that wasn't requested." | CLAUDE.md:23 |
| Defensive code | "No error handling for impossible scenarios." | CLAUDE.md:24 |
| Refactors / adjacent edits | "Don't refactor things that aren't broken." "Don't "improve" adjacent code, comments, or formatting." | CLAUDE.md:34–35 |
| Dead code | "If you notice unrelated dead code, mention it - don't delete it." | CLAUDE.md:37 |
| Minimal diff test | "Every changed line should trace directly to the user's request." | CLAUDE.md:43 |
| Unrequested files | none explicit; covered only by the line-trace test | — |
| Unrequested tests | none; rule 4 asks for tests: "Fix the bug" → "Write a test that reproduces it" | CLAUDE.md:50–51 |

- **Escape hatch**: "For trivial tasks, use judgment." — CLAUDE.md:5.
- **No enforcement**: no hook, script or check ships with it. — product note.

### Inferences
- Inference: "impossible scenarios" leaves the common case open. A race condition or a
  cache-invalidation path is *possible*, so the rule does not stop an agent from adding
  locks, retries or invalidation fan-out nobody asked for.
- Inference: in a repository without a test project, rule 4 invites a new test project,
  new packages and solution changes, which is the over-engineering the other rules ban.

### Gaps
- No measurement of how often a model follows these rules; the README's "working if"
  list is a goal, not data.

## 2. Comparison with the Harness

### Takeaway
The Harness covers the same ground in fewer, more general words, and it is stricter on
tests and on product decisions. It is weaker on naming the typical extras. Borrowing the
target's negative list and line-trace test into #075 would close that gap without the
test conflict.

### Cited Findings
- **Smallest change**: #075 step 3 "Make the smallest coherent change; do not choose an
  undocumented default that expands product policy." — [#075](../../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md)
- **Product intent**: #074 "A configurable default or adjacent code does not establish
  product intent: before an externally observable policy, find the accepted authority or
  get the decision." — [#074](../../../../docs-harness/harness-constraints/1120-session-role-and-judgment.md)
- **Tests**: #058 needs User authority before any unit test is written. — [#058](../../../../docs-harness/project-constraints/1115-unit-test-authority.md)
- **Proof**: #075 matches proof to behavior and allows reading, measuring and existing
  tests without new tests. — #075 Proof section.

| Category | Target | Harness today |
| :--- | :--- | :--- |
| Features beyond request | explicit | implied by "smallest coherent change" |
| Single-use abstractions | explicit | not named |
| Unrequested configurability | explicit | partly (#074, "undocumented default") |
| Adjacent refactors / formatting | explicit | not named; #009 "Preserve existing changes" is about User work |
| Dead code handling | explicit (mention, keep) | not named |
| Unrequested tests | **encourages tests** | **forbids without authority** (#058) |
| Product decisions | "If uncertain, ask" | explicit authority rule (#074) |

### Inferences
- Inference: installing the target as is would put an instruction ("write a test that
  reproduces it") in direct conflict with an active project constraint. The project
  constraint wins, but the agent then spends tokens on the conflict.

### Gaps
- No A/B run to show that the specific list changes agent diffs more than the Harness
  sentence does.
