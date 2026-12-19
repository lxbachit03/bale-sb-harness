# Andrej Karpathy Skills (multica-ai/andrej-karpathy-skills): alternatives and fit

Read 2026-12-05. Target commit `2c60614`; Harness at `0a80bbb` (main).
Sources: target files as in the product note; Harness files named below; Harness figures
from `git ls-files` on 2026-12-05.

## 1. Harness baseline

### Takeaway
The Harness is a Markdown-heavy rule repository with 23 skills mirrored in two folders.
It already has a change-scope rule, but it is one sentence, not a checklist.

### Cited Findings
- **650 tracked files**; 528 `.md`, 46 `.html`, 25 `.py`, 22 `.yaml`. — `git ls-files`, 2026-12-05.
- **46 `SKILL.md` files**: 23 skills in `.agents/skills/` and the same 23 in `.claude/skills/`. — `git ls-files | grep SKILL.md$`, 2026-12-05.
- **Root agent file**: only `AGENTS.md` (1,017 B); no tracked `CLAUDE.md`. — `git ls-files`, 2026-12-05.
- **Hosts**: Claude Code, Codex, OpenCode, Antigravity (one `utilizing-tools-*` skill each, plus Orca). — skill list above.

## 2. Overlap with existing Harness rules

### Takeaway
Three Harness rules already cover part of the target. #075 asks for "the smallest
coherent change". #074 says adjacent code or a configurable default does not prove
product intent. #058 forbids writing unit tests without User authority. The target adds
concrete negative rules (no single-use abstraction, no unrequested configurability, do
not touch adjacent code, mention but keep dead code) and the line-trace test. One rule
conflicts: "write a test that reproduces it" collides with #058.

### Cited Findings
- **#075 step 3**: "Make the smallest coherent change; do not choose an undocumented
  default that expands product policy." — [1120-work-shape-proof-completion.md:35](../../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md)
- **#075 step 2**: "Read the affected implementation, contracts, neighboring patterns
  and proof." — same file, line 34.
- **#074**: "A configurable default or adjacent code does not establish product intent." — [1120-session-role-and-judgment.md](../../../../docs-harness/harness-constraints/1120-session-role-and-judgment.md)
- **#058**: "Obtain User authority for test-writing in the current task before creating,
  editing, or generating unit tests." — [1115-unit-test-authority.md](../../../../docs-harness/project-constraints/1115-unit-test-authority.md)
- **xia** reuse step: "Reuse existing local functionality." — `.agents/skills/xia/SKILL.md:50`.
- **No match** for "YAGNI", "refactor", "minimal", "unrequested" in
  `.agents/skills/ticket-solving/SKILL.md`. — Grep, 2026-12-05.
- **Target conflict**: CLAUDE.md:50–51 "Add validation" → "Write tests for invalid
  inputs"; "Fix the bug" → "Write a test that reproduces it". — [CLAUDE.md](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/CLAUDE.md)

### Inferences
- Inference: the gap in the Harness is specificity. "Smallest coherent change" leaves the
  agent to decide what counts as extra; the target's list names the usual extras.
- Inference: "Think Before Coding" ("If uncertain, ask") overlaps #074's "get the
  decision", and "Surgical Changes" overlaps #009's "Preserve existing changes".

### Gaps
- No behavioral comparison (A/B agent runs) was done; the User chose static evaluation.

## 3. Alternatives

### Takeaway
The closest alternatives are: keep the Harness rules as they are; copy the four rules
into a Harness constraint (Borrow); install the plugin; or a heavier workflow skill from
the same batch. Borrowing gives the specificity with no new install, no `CLAUDE.md`,
and no conflict with #058.

### Cited Findings
- **Install as plugin**: Claude Code only; adds a skill description to every session
  and a 2.6 KB body when it triggers. — plugin.json, SKILL.md.
- **Copy into `CLAUDE.md`**: README Option B; the Harness has no `CLAUDE.md` and routes
  everything through `AGENTS.md` → `docs-harness/INDEX.md`. — README lines 115–126; `AGENTS.md`.
- **Unmerged extensions** in open PRs: #218 "Add principle 5: Reviewable Delivery via
  stacked PRs", #213 "Verify requirements beyond passing tests", #215 "risk based
  clarification". — [PULLS](https://github.com/multica-ai/andrej-karpathy-skills/pulls), 2026-12-05.
- **Sibling studies**: seven other tools of this batch are under study in parallel
  sessions (for example `R&D/superpowers-research/`, in progress on 2026-12-05). — git status.

### Inferences
- Inference: a ~10-line addition to #075 "Execute a change" would cost far fewer
  always-loaded tokens than the 2.4 KB file, because #075 is read before changes only.

### Gaps
- The cross-tool ranking belongs to the coordinator once all eight studies finish.

## 4. Fit checks

### Cited Findings
- **Write surface**: plugin writes nothing; Option B writes `CLAUDE.md`. Either path
  bypasses `improve-harness` if done directly. — README; [#009](../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md).
- **Session retrieval**: not affected; text only.
- **Host coverage**: Claude Code and Cursor only; no `AGENTS.md`. Harness also needs
  Codex, OpenCode, Antigravity.
- **Context load**: plugin ≈ one description line per session; `CLAUDE.md` ≈ 600 tokens
  per session (estimate, 4 B/token).
- **Data and supply chain**: no code, no network at runtime; Option B fetches unpinned `main`.
- **License and governance**: no LICENSE file, MIT declared; one maintainer org
  (multica-ai), idle since 2026-04-20.
