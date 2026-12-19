# Boring Engineering (alvindemesadev/boring-engineering): alternatives and fit

Read 2026-12-05 at commit `34dae8c`. Harness baseline measured 2026-12-05 on `main` at `0a80bbb` with `git ls-files`. Sources: [SKILL] = [SKILL.md@34dae8c](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/SKILL.md), [BENCH] = [2026-08-28-boring-v1.1.md@34dae8c](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/benchmarks/results/2026-08-28-boring-v1.1.md).

## 1. Closest alternatives

### Takeaway
The closest alternative is ponytail, which the target benchmarks against and borrows its benchmark design from. A seven-word prompt ("Follow YAGNI principles, and prefer one-liner solutions.") is the cheapest control. Many similar anti-over-engineering skills sit on aggregators. Seven sibling studies in this batch cover the other candidates; this note does not repeat them.

### Cited Findings
- **Ponytail** (`DietrichGebert/ponytail`): a prior Harness study read 196.7k stars, v5.3.3, 129 contributors, MIT, on 2026-11-22. Not re-measured here: the GitHub API answered 403 (rate limit) on 2026-12-05. — [R&D/ponytail-deep-research.md](../../../ponytail-deep-research.md)
- **Target's own comparison** (self-reported, one model): ponytail 78% correct, -50% LOC; yagni one-liner 73%, -86% LOC; boring 98%, -36% LOC. — [BENCH]
- **Ponytail arm file** in the target is 1,069 words vs boring 764 words. — [benchmarks/arms/ponytail.md@34dae8c](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/benchmarks/arms/ponytail.md)
- **Other listed skills** found by one web search (2026-12-05): "simple-engineering" ([skills.sh](https://www.skills.sh/robot-inventor/agent-skills/simple-engineering)), "anti-over-engineering" (openskillindex.com) and "Over-Engineer No More" (smithery.ai). The last two pages answered 410 and 404 to a link check on 2026-12-05, so they are named without links. Not read in depth.

### Inferences
- Inference: boring-engineering's niche against ponytail is the explicit "complexity allowed" list and the three-question abstraction test; ponytail is far more mature and maintained.

### Gaps
- Ponytail figures are from a Harness study 13 days old, not re-read.

## 2. Fit checks against this Harness

### Takeaway
The skill overlaps most with the Harness's existing "smallest coherent change" rule and the unit-test authority rule, and adds three concrete heuristics the Harness lacks. Installing it would add a broad auto-trigger and an output rule that conflicts with Harness completion reports. It does not touch session retrieval.

### Cited Findings
- **Baseline (2026-12-05)**: 650 tracked files (528 `.md`, 46 `.html`, 25 `.py`, 22 `.yaml`, 9 `.json`, 3 `.ps1`); 46 `SKILL.md` files = 23 skills mirrored in `.agents/skills/` and `.claude/skills/`. Command: `git ls-files`.
- **Overlap — #075** "Make the smallest coherent change; do not choose an undocumented default that expands product policy." — [1120-work-shape-proof-completion.md](../../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md) line 35
- **Overlap — #058** "Obtain User authority for test-writing in the current task before creating, editing, or generating unit tests." — [1115-unit-test-authority.md](../../../../docs-harness/project-constraints/1115-unit-test-authority.md)
- **Overlap — xia** "Reuse existing local functionality." — [.agents/skills/xia/SKILL.md](../../../../.agents/skills/xia/SKILL.md) line 50
- **Overlap — #009** a request to implement authorizes "the necessary local edits within the task". — [0822-user-authority-operation-gate.md](../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md)
- **Adds**: the three-question abstraction test, "name the built-in first", "no config option with one known value", and the "complexity allowed" list. — [SKILL] lines 36, 57–63, 89, 96–106
- **Write surface**: none by the target. Adopting means a new folder in `.agents/skills/` and `.claude/skills/`, which goes through `improve-harness`.
- **Session retrieval**: the skill does not block or reroute Read or Grep. Its Step 2 "Search the codebase" would send searches through the Code Mode worker gate in Claude sessions — [research-subagents.md](../../../../docs-harness/claude-instructions/research-subagents.md).
- **Host coverage**: Claude Code (`.claude/skills/`) and OpenCode supported; README names `.codex/skills/` for Codex while the Harness uses `.agents/skills/`; Antigravity not listed. — [README@34dae8c](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/README.md) lines 87–100
- **Context load**: about 120 tokens per session for the description; about 1.3k tokens on activation (5,318 bytes / 4).
- **Output conflict**: "at most three short lines" after code — [SKILL] line 82 — vs #075 Completion "Report the changes, checks, unattempted proof and open limitations".

### Inferences
- Inference: the Harness already blocks unrequested tests (#058) and says "smallest coherent change" (#075), but gives no concrete test for when an abstraction is justified. That test is the target's most useful piece.
- Inference: Borrow fits better than Pilot: the useful content is about 15 lines of rules that can live in #075 or the coding sub-session brief without a new auto-triggered skill.

### Gaps
- Behaviour on Antigravity and Codex paths is not determined.
