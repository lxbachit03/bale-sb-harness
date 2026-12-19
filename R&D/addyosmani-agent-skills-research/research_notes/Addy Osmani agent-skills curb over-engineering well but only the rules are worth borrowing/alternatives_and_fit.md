# Agent Skills (addyosmani/agent-skills): alternatives and fit

Read 2026-12-05 at commit `57d90c8` (v0.6.19). Sources: [comparison.md](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/docs/comparison.md) (the target's own, self-reported), [simplification](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/code-simplification/SKILL.md), Harness files in `D:/repos/base-harness-repo`.

## 1. Closest alternatives

### Takeaway
The target names two peers, Superpowers and Matt Pocock's skills, and says its `code-simplification` skill adapts Anthropic's Code Simplifier plugin. Claude Code also has a built-in `simplify` skill. Sibling studies in this batch cover the peers; this note does not re-measure them.

### Cited Findings
- **Self-reported positioning**: agent-skills "organizes the whole product lifecycle"; Superpowers "leans into autonomous, reasoning-heavy runs"; Matt Pocock's skills are "a sharp, opinionated Claude Code toolkit". The page leaves out star counts on purpose. — [comparison.md:11,30](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/docs/comparison.md)
- **Catalog sizes, self-reported**: agent-skills 26, Superpowers "~14", Matt Pocock "~30". — [comparison.md:21](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/docs/comparison.md)
- **Lineage**: "Inspired by the Claude Code Simplifier plugin ... Adapted here as a model-agnostic, process-driven skill". — [simplification:8](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/code-simplification/SKILL.md)
- **Host built-in**: this Claude Code session lists a `simplify` skill ("Review the changed code for reuse, simplification, efficiency, and altitude cleanups, then apply the fixes"), observed 2026-12-05.

### Inferences
- Inference: for "do not over-engineer", the useful part of agent-skills is short text in three files; a whole lifecycle pack is far more than that job needs.

### Gaps
- Peer figures are not re-measured here; see the sibling `R&D/*-research/` studies of this batch when they land.

## 2. Fit with this Harness

### Takeaway
Overlap is low (no Harness coding-discipline skill), host coverage is full, and the per-session load is about 2.7k tokens. The blockers are policy conflicts: the pack defines done as test + commit, while the Harness requires the User's authority for both. Borrowing the text is the cheap, conflict-free path.

### Cited Findings
- **Harness baseline (2026-12-05, `git ls-files`)**: 650 tracked files (528 `.md`, 46 `.html`, 25 `.py`); 46 `SKILL.md` = 23 skills mirrored in `.agents/skills/` and `.claude/skills/`.
- **Overlap**: Harness #075 step 3 "smallest coherent change" (`docs-harness/harness-constraints/1120-work-shape-proof-completion.md:35`) is the only general anti-over-engineering rule.
- **Conflicts**: #058 test authority (`docs-harness/project-constraints/1115-unit-test-authority.md:16`) against the TDD description "even when ... the request does not mention tests" ([tdd:3](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/test-driven-development/SKILL.md)); #009 commit authority (`0822-user-authority-operation-gate.md:32`) against `/build` "Commit with a descriptive message" ([build.md:25](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/build.md)).
- **Session retrieval**: the plugin wires no hook, so it does not block Read or Grep. The opt-in `simplify-ignore` hook rewrites files on `Read`. — [SIMPLIFY-IGNORE.md](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/hooks/SIMPLIFY-IGNORE.md)
- **Meta-skill rule**: "Check for an applicable skill before starting work" and "Skills are workflows, not suggestions". — [meta:134-136](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/using-agent-skills/SKILL.md)

### Inferences
- Inference: the meta-skill's "when in doubt, start with a spec" and per-phase routing compete with Harness routing (INDEX, `ticket-solving`, `prd-research`).
- Inference: a Borrow change through `improve-harness` can add the concrete over-engineering list and the "noticed but not touching" pattern to #075 or a new project constraint, without tests or commits.

### Gaps
- No behavioural A/B run (User chose static evaluation).
