# anti-overengineering.mdc (PatrickJS/awesome-cursorrules): alternatives and fit

Read 2026-12-05. Harness baseline measured in `D:\repos\base-harness-repo` at `0a80bbb`
on 2026-12-05 with `git ls-files`. Target sources as in
[product-and-architecture.md](product-and-architecture.md).

## 1. Harness baseline the fit depends on

### Takeaway
The Harness has 650 tracked files and 23 skills (46 `SKILL.md` files: each skill exists
under both `.agents/skills/` and `.claude/skills/`). It tracks no Cursor file. Its rules
on scope and minimal change live in three constraints, not in a dedicated skill.

### Cited Findings
- **Tracked files**: 650 (528 `.md`, 46 `.html`, 25 `.py`, 22 `.yaml`, 15 no extension, 9 `.json`, 3 `.ps1`, 1 `.pdf`). — `git ls-files`, 2026-12-05
- **Skills**: 46 `SKILL.md` = 23 skills × 2 trees. Host-tool skills exist for Claude, Codex, OpenCode, AGY and Orca ADE (`utilizing-tools-*`). — `git ls-files | grep SKILL.md`, 2026-12-05
- **No Cursor surface**: 0 tracked `.mdc` files, no `.cursor/` folder, no `.cursorrules`. Agent entry files: `AGENTS.md` only (no tracked `CLAUDE.md` or `GEMINI.md`). — `git ls-files`, 2026-12-05
- **Overlapping rules** (read 2026-12-05):
  - [#075 work shape](../../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md) step 3: "Make the smallest coherent change; do not choose an undocumented default that expands product policy." Step 6: "Inspect the final diff". Read before every change, not at session start.
  - [#058 unit-test authority](../../../../docs-harness/project-constraints/1115-unit-test-authority.md): unit tests need explicit User authority; a general implement request does not grant it. Loaded at session start.
  - [#009 task authority](../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md): "Dependency installation … need specific authority"; "Preserve existing changes".
  - [#074 session role](../../../../docs-harness/harness-constraints/1120-session-role-and-judgment.md): "When intent, authority, recovery or proof is missing, pause the dependent action"; every risk reported carries a proposal.
- **Searched, no match**: `ticket-solving` and `xia` SKILL.md contain none of "smallest, minimal, unrequested, YAGNI, abstraction, over-engineer, refactor". — `Grep` on the named files, 2026-12-05

### Gaps
- A full-repository sweep for scope language was not run: the session's search gate
  requires the Code Mode worker for repository searches, and the named-file reads above
  were judged enough for the three constraints that own change behaviour.

## 2. Closest alternatives

### Takeaway
The closest alternative is the rule's own upstream, Moyu, which is a full package
(skills, hooks, a PR linter, 12 host formats) rather than 3 sentences. Inside the list,
other rules only mention YAGNI or "do not over-engineer" in one line. Other
anti-over-engineering skills are being studied by sibling `/rnd` sessions in this batch.

### Cited Findings
- **Moyu** (`uucz/moyu`): MIT, 322 stars, 43 commits; claims support for Claude Code, Cursor, Codex CLI, Copilot, Windsurf, Cline, Kiro, CodeBuddy, Antigravity, OpenCode, Aider, Continue; installs with `npx skills add uucz/moyu`; offers hooks for Claude Code, Cursor and git pre-commit, plus a GitHub Action. — [moyu](https://github.com/uucz/moyu), web read 2026-12-05
- **Moyu PR #209 text** (63 lines) adds concrete counter-examples: "Called once — inline is better", "Two similar blocks beat a premature abstraction", "No tests unless asked", "Is my diff reviewable in 30 seconds?". — [PR209](https://github.com/PatrickJS/awesome-cursorrules/pull/209)
- **One-line mentions in the list**: `python-llm-ml-workflow…mdc:104` "Do not over-engineer solutions"; `java-springboot-jpa…mdc:10`, `kotlin-ktor…mdc:9`, `scala-kafka…mdc:22` "YAGNI". — local `Grep` of the clone at `b044f95`
- **Sibling studies in this batch**: superpowers, karpathy-skills, code-simplifier, ponytail, agent-skills (each in its own `R&D/<slug>-research/`). — coordinator brief, 2026-12-05

### Inferences
- Inference: for the Harness, the comparison that matters is target vs. the existing
  constraints, not target vs. Moyu. Moyu's hooks and installer would hit the write-surface
  and authority checks; the 3-sentence rule would not.

## 3. Fit checks

### Takeaway
The rule fits as text only. It writes nothing, does not touch session retrieval, and
costs about 150 tokens. It has no host coverage outside Cursor without porting.

### Cited Findings
- **Write surface**: none in the Harness. Used as intended, it is one file under `.cursor/rules/` in the consumer repository. — [rule]
- **Session retrieval**: no effect; it blocks or reroutes no read. — [rule]
- **Context load**: 596 bytes ≈ 150 tokens (bytes ÷ 4 estimate). — `wc -c`, 2026-12-05
- **Host coverage**: Cursor only (frontmatter). Claude Code, Codex, OpenCode, Antigravity: frontmatter ignored, body must be ported into `AGENTS.md`, a constraint or a skill. — [rule]; Harness `git ls-files`
- **Data and supply chain**: nothing leaves the machine; no package. — [rule]
- **License**: CC0-1.0 list; MIT upstream. — see [maturity-license-risk.md](maturity-license-risk.md)

### Inferences
- Inference: verdict Borrow. Adding the rule as a file brings nothing the Harness hosts
  load. Its value is three explicit clauses the Harness lacks (no unrequested
  abstractions, no full-file rewrites, no handling for impossible cases) and the
  pre-delivery self-check.
