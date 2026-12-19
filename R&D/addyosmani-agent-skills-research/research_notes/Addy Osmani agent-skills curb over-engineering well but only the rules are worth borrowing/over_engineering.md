# Agent Skills (addyosmani/agent-skills): does it keep an agent from over-engineering?

Read 2026-12-05 at commit `57d90c8` (v0.6.19). Target sources (short names): [build.md](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/build.md), [code-simplify.md](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/code-simplify.md), [incremental](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/incremental-implementation/SKILL.md), [simplification](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/code-simplification/SKILL.md), [meta](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/using-agent-skills/SKILL.md), [tdd](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/test-driven-development/SKILL.md). Harness files read in `D:/repos/base-harness-repo` on 2026-12-05.

## 1. What the target says against over-engineering

### Takeaway
The anti-over-engineering text is explicit and concrete. It covers YAGNI, minimal scope, no unrequested features, no premature abstraction, no new utility files, and no drive-by refactors, in three places: the meta-skill, `incremental-implementation` (used by `/build`) and `code-simplification`. It is guidance text; nothing enforces it.

### Cited Findings
- **Simplicity**: "Your natural tendency is to overcomplicate. Actively resist it." and "If you build 1000 lines and 100 would suffice, you have failed." — [meta:87-96](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/using-agent-skills/SKILL.md)
- **Scope discipline**: do not clean up orthogonal code, refactor adjacent systems, delete seemingly unused code without approval, or "Add features not in the spec because they 'seem useful'". — [meta:98-109](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/using-agent-skills/SKILL.md)
- **Rule 0, Simplicity First**: "Am I building for hypothetical future requirements, or the current task?"; "Three similar lines of code is better than a premature abstraction." — [incremental:91-113](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/incremental-implementation/SKILL.md)
- **Rule 0.5, Scope Discipline** with a "NOTICED BUT NOT TOUCHING" list for out-of-scope findings. — [incremental:115-133](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/incremental-implementation/SKILL.md)
- **Red flags**: "Building abstractions before the third use case demands it", "Touching files outside the task scope", "Creating new utility files for one-time operations". — [incremental:224-235](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/incremental-implementation/SKILL.md)
- **Simplification scope**: "Default to simplifying recently modified code. Avoid drive-by refactors"; refactors ship separately from features. — [simplification:101-103,159](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/code-simplification/SKILL.md)
- **Speculative abstractions**: "Don't preserve speculative abstractions. If it's not used now, it's complexity without value." — [simplification:305](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/code-simplification/SKILL.md)

### Inferences
- Inference: as text, this is stronger and more specific than any single Harness rule today (section 3).

### Gaps
- No measured effect on agent behaviour; the evals check that skills fire and meet expectations on fixtures, with no published scores.

## 2. Where the target itself adds work: `/build` and `/code-simplify`

### Takeaway
`/build` keeps the slice thin, but it adds three things the request may not ask for: a new failing test per task, a commit per task, and, through the skill, feature flags and rollback migrations. In a repository without tests, the TDD step pushes the agent to create test infrastructure. `/code-simplify`'s checklist ("split by responsibility", "Duplicated logic → shared functions") can create new helpers and files, held back only by the skill's convention and scope principles.

### Cited Findings
- **`/build` default loop**: "Write a failing test for the expected behavior (RED)", "Implement the minimum code to pass the test (GREEN)", "Commit with a descriptive message". — [build.md:21-25](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/build.md)
- **`/build auto` stops** for ambiguous spec, failing tests, and high-risk work: "auth/permission changes, destructive data migrations, payments, deletions, deploys". — [build.md:37-40](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/build.md)
- **TDD trigger reaches requests that never mention tests**: "even when ... the request does not mention tests ... The skill writes the failing test first". — [tdd:3](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/test-driven-development/SKILL.md)
- **No guidance for a repository with no test framework**: "Discover the Stack First" lists what to find, not what to do when there is none. — [tdd:24-34](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/test-driven-development/SKILL.md)
- **Incremental step 2**: "run the test suite (or write a test if none exists)". — [incremental:39](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/incremental-implementation/SKILL.md)
- **Rule 3 feature flags** for incomplete features; **Rule 5** "Database migrations should have corresponding rollback migrations". — [incremental:147-181](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/incremental-implementation/SKILL.md)
- **`/code-simplify` checklist**: "Long functions → split by responsibility", "Duplicated logic → shared functions", "Read CLAUDE.md and study project conventions". — [code-simplify.md:10-19](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/code-simplify.md)
- **Skill counterweights**: "Simplification means making code more consistent with the codebase"; "Removing 'unnecessary' abstraction — some abstractions exist for extensibility or testability"; scope to what changed. — [simplification:44-59,92-103](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/code-simplification/SKILL.md)
- **Simplification thresholds**: long functions at "50+ lines", duplicated logic at "5+ lines". — [simplification:127-155](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/code-simplification/SKILL.md)

### Inferences
- Inference: `/build` limits scope well but defines "done" as test + commit. That conflicts with two Harness rules (section 3) and adds tests the User did not ask for.
- Inference: `/code-simplify` names only `CLAUDE.md` as the conventions file. A repository whose conventions live in `.cursor/rules/` (YGZ) depends on the agent finding them through "study neighboring code".

### Gaps
- Whether an agent following `/build` on a test-less repository creates a test project, asks, or skips is not determined statically.

## 3. Comparison with this Harness

### Takeaway
The Harness has one general anti-over-engineering sentence and two hard authority gates, and no simplify or coding-discipline skill. The target's rules are more specific about abstractions, files and drive-by refactors. The Harness is stricter on tests and commits, which the target's `/build` would break.

### Cited Findings
- **Harness #075 step 3**: "Make the smallest coherent change; do not choose an undocumented default that expands product policy." — `docs-harness/harness-constraints/1120-work-shape-proof-completion.md:35`
- **Harness #074**: "A configurable default or adjacent code does not establish product intent". — `docs-harness/harness-constraints/1120-session-role-and-judgment.md:28`
- **Harness #058**: "Obtain User authority for test-writing in the current task before creating, editing, or generating unit tests." — `docs-harness/project-constraints/1115-unit-test-authority.md:16`
- **Harness #009**: staging (`git add`), commits and pushes "need explicit authority". — `docs-harness/harness-constraints/0822-user-authority-operation-gate.md:32`
- **Harness skills (2026-12-05)**: 46 tracked `SKILL.md` = 23 skills mirrored in `.agents/skills/` and `.claude/skills/`; none is about simplification or coding discipline. `ticket-solving` says only "Implement the scoped solution". — `git ls-files`; `.agents/skills/ticket-solving/SKILL.md:36`
- **Host feature, not Harness**: Claude Code ships a built-in `simplify` skill in this session's skill list ("Review the changed code for reuse, simplification, efficiency ... then apply the fixes").

### Inferences
- Inference: the Harness lacks a concrete list of over-engineering forms (speculative abstraction, new utility files, drive-by refactors, unrequested features) and a "noticed but not touching" reporting pattern. Both are cheap to borrow as text.
- Inference: installing the pack whole would put #058 and #009 in conflict with `/build` and the TDD skill's description on every coding task.

### Gaps
- Behavioural effect on Claude, Codex, OpenCode or Antigravity was not measured (static evaluation by User choice).
