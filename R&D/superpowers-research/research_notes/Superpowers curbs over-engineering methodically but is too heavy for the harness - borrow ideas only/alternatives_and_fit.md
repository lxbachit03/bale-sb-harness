# Superpowers (obra/superpowers): alternatives and fit for this Harness

Read 2026-12-05 at commit `22f0b463` (v7.0.2). Harness baseline measured
2026-12-05 with `git -c core.quotepath=off ls-files` and the Code Mode search
worker (`git grep`). Target facts come from the sibling notes
`product_and_architecture.md`, `maturity_and_license.md` and
`over_engineering_control.md` in this folder.

## 1. Harness baseline

### Takeaway
The Harness is a Markdown routing and rules repository with 23 skills, used on
four hosts. It already owns task authority, work shape, proof and completion.
It has no workflow skill for brainstorming, TDD, plans per feature or review.

### Cited Findings
- **Tracked files: 650.** By extension: `.md` 542, `.html` 46, `.py` 25,
  `.yaml` 22, `.json` 9, `.ps1` 3. — `git ls-files`, 2026-12-05
- **`SKILL.md` files: 46**, which are 23 skills under `.agents/skills/`
  mirrored under `.claude/skills/`. — `git ls-files`, 2026-12-05
- **Hosts**: Claude Code, Codex, OpenCode, Antigravity (`utilizing-tools-claude`,
  `-codex`, `-opencode`, `-agy`), plus Orca (`utilizing-tools-orca-ade`). —
  skill names, 2026-12-05
- **Rules that overlap with superpowers**:
  - #075 `1120-work-shape-proof-completion.md`: smallest coherent change,
    final diff inspection, "Claim the outcome only with executable or
    observable evidence" (overlaps verification-before-completion).
  - #009 `0822-user-authority-operation-gate.md`: staging, commits and pushes
    need explicit authority.
  - #058 `1115-unit-test-authority.md`: no unit tests without User authority.
  - #074 `1120-session-role-and-judgment.md`: "never create `docs/` because a
    template mentions it"; a worker spawns only allowed research subagents.
  - `harness-improvements/1005-coordination-without-worktrees.md:25`: "No agent
    coordination creates or uses a Git worktree."
  - `docs-harness/claude-instructions/coding-sub-session.md`: coding runs in one
    Sonnet 5.5 sub-session that starts no other session.
- **Session start** (INDEX "Session retrieval"): read `AGENTS.md`, INDEX and
  seven steps before the first tool call or answer.

### Inferences
- Inference: superpowers' workflow skills land on rules the Harness already
  owns, often with the opposite default.

### Gaps
- Token size of the Harness's own session start was not re-measured here.

## 2. Fit checks

### Takeaway
Installing superpowers as a plugin fails four fit checks: write surface,
session retrieval, host coverage and context load. License and data are fine.
Its value is concentrated in a few lines about scope discipline.

### Cited Findings
- **Overlap**: verification-before-completion ≈ #075 Completion;
  writing-plans ≈ #075 Durable change and `plans/`; using-git-worktrees is
  against record 1005; test-driven-development is against #058;
  subagent-driven-development is against the single coding sub-session rule.
  Added value beyond the Harness: the Missing / Extra / Misunderstood review,
  the "no self-grading" rule, the YAGNI check on review suggestions,
  systematic-debugging's root-cause phases, brainstorming's intent questions.
  — sibling notes; Harness files above
- **Write surface**: the plugin adds a `SessionStart` hook on the host. Its
  skills commit specs and plans under `docs/superpowers/`, edit and commit
  `.gitignore`, create `.worktrees/`, merge branches and delete code written
  before tests. Each needs authority under #009, #058 or #074. —
  `product_and_architecture.md` §3
- **Session retrieval**: the bootstrap demands a skill invocation "BEFORE any
  response or action — including … checking files". It does not block Read or
  Grep, but it competes with INDEX's first step. Its precedence clause puts
  `AGENTS.md` first. — `product_and_architecture.md` §2
- **Host coverage**: Claude Code (hook, pinned official marketplace),
  Antigravity (description trigger), Codex (official marketplace), OpenCode
  (unpinned git install). Behaviour differs with the trigger. —
  `product_and_architecture.md` §4
- **Context load**: about 1.5k tokens per session for the bootstrap and
  descriptions (bytes/4 estimate), plus up to 19.7 KB per skill when it loads.
  15 more skill descriptions sit beside the Harness's 23. —
  `product_and_architecture.md` §2
- **Data and supply chain**: zero dependencies; one opt-out logo request sends
  the version; OpenCode install is unpinned; about one major version every
  three to four months. — `maturity_and_license.md` §1, §3
- **License and governance**: MIT; one dominant maintainer (529 of the listed
  contributions); company-backed; strict contribution gate. —
  `maturity_and_license.md` §2, §3

### Inferences
- Inference: a Pilot of the full plugin would need hooks and commits switched
  off, which removes most of what makes it superpowers.

### Gaps
- No live run; conflicts are read from text.

## 3. Alternatives

### Takeaway
For the over-engineering goal, the closest alternatives are ponytail (already
studied here), the host's own `simplify` and `code-review` skills, and the
Harness's #075 rule. None of them has superpowers' Extra-class reviewer gate.

### Cited Findings
- **ponytail** (`DietrichGebert/ponytail`, v5.3.3): a minimal-code rule set.
  This repo's study of 2026-11-23 found strong self-reported benchmarks, mixed
  independent results, and recommended a rewritten rule set for code projects
  after a pilot. — `R&D/ponytail-research/reports/Ponytail and the harness repo.md`
- **Claude Code host skills**: `simplify` ("Review the changed code for reuse,
  simplification, efficiency, and altitude cleanups") and `code-review`
  ("correctness bugs … broken CLAUDE.md rules"). They are host-provided, not
  tracked here, and only on Claude Code. — skill list of this session,
  2026-12-05
- **pstack**: a Cursor plugin catalogue that lists `/blast-radius`. Only a
  catalogue note exists here. — `R&D/pstack-cursor-plugin.md:39,77`
- **Harness #075**: one line, "Make the smallest coherent change", on all hosts.

### Inferences
- Inference: superpowers adds the review-side control (look for Extra,
  ignore self-justification). Ponytail adds the write-side control (write less
  code). The two fit together as text in Harness owners.

### Gaps
- The ponytail pilot status is unknown; no pilot record was found.

## 4. Verdict support

### Takeaway
Borrow. Take four scope-discipline patterns into existing Harness owners. Do
not install the plugin.

### Cited Findings
- See §2 and `over_engineering_control.md` §4.

### Inferences
- Inference: the change is small: about four to six lines across #075 and the
  coding sub-session brief, through `improve-harness`, with one replay
  scenario where an agent is tempted to add an unrequested option.

### Gaps
- Effect not measured until that replay runs.
