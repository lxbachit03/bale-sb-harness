# Superpowers (obra/superpowers): does it keep agents from over-engineering?

Read 2026-12-05 at commit `22f0b463` (v7.0.2). Sources: skill files at that
commit (links at the end), and this Harness's files as found by the Code Mode
search worker on 2026-12-05 (`git grep` over 650 tracked files).

## 1. What over-engineering controls it has

### Takeaway
Superpowers attacks over-engineering at five points: intent before building,
plan text, TDD's GREEN step, implementer self-review and an independent
reviewer gate. The strongest control is the reviewer gate in
subagent-driven development. It treats unrequested work as a finding and
refuses the implementer's own "kept it simple" defence.

### Cited Findings
- **Intent first**: brainstorming asks for "goals, non-goals, and anti-goals"
  and warns "You build what you believe your human partner wants, and that
  belief is usually thinner than it feels." — [brainstorming]
- **Fast path for clear requests**: "Everything that matters is in the request
  … This is a quick, clear task. Do it, and say what you did." — [brainstorming]
- **Plan text**: "DRY. YAGNI. TDD. Frequent commits." — [plans]
- **GREEN step**: "Write simplest code to pass the test." An example marked
  "Over-engineered" adds retry options nobody asked for; then "Don't add
  features, refactor other code, or 'improve' beyond the test." — [TDD]
- **Implementer self-review**: "Did I avoid overbuilding (YAGNI)?", "Did I only
  build what was requested?", "Did I follow existing patterns in the
  codebase?" — [implementer]
- **Reviewer gate**: spec compliance has three classes: Missing, **Extra**
  ("features that weren't requested, over-engineering, unneeded 'nice to
  haves'") and Misunderstood. — [task-reviewer]
- **No self-grading**: "'left it per YAGNI,' 'kept it simple deliberately,' or
  any other justification is the implementer grading their own work … a stated
  rationale never downgrades a finding's severity." — [task-reviewer]
- **Code quality line**: "DRY without premature abstraction?" — [task-reviewer],
  [code-reviewer]
- **Pushing back on reviewers**: when a reviewer asks to "implement properly",
  grep for real usage; "IF unused: 'This endpoint isn't called. Remove it
  (YAGNI)?'" — [receiving-review]
- **"YAGNI ruthlessly"**: the phrase the earlier worker cited does not occur
  anywhere in v7.0.2 (case-insensitive search for "ruthless" found nothing). —
  [pin]

### Inferences
- Inference: the controls are real but distributed. Outside the
  subagent-driven flow, only reminder lines remain (plan text, GREEN step,
  brainstorming). The reviewer gate that enforces "Extra" exists only when a
  separate reviewer runs.
- Inference: "YAGNI ruthlessly" is probably wording from an older version or
  from an aggregator. It should not be quoted as current.

### Gaps
- None for the content itself.

## 2. Evidence that the controls work

### Takeaway
The only evidence is self-reported. The project runs an eval named
`sdd-rejects-extra-features` and a planted-flaw reviewer eval, in a separate
repository. No independent measurement of over-engineering with superpowers was
found.

### Cited Findings
- **Self-reported eval**: a design doc names `sdd-rejects-extra-features`
  ("end-to-end SDD including the spec reviewer's YAGNI gate") and
  `spec-reviewer-catches-planted-flaws` as evals to run before and after a
  change. — [sdd-dispatch-spec]
- **Self-reported miss**: a later design doc records reviewer runs where flaws
  were "missed or rationalized (DRY praised as YAGNI …)". — [strict-cost-spec]
- **Release notes, self-reported**: the spec reviewer "Catches missing
  requirements AND over-building." — [release-notes]
- **Independent material**: the reviews found are opinion. One says small
  scripts "get nothing out of it". — [botmonster]

### Inferences
- Inference: the project itself saw reviewers rationalize over-building. A
  reviewer gate is not a guarantee.

### Gaps
- The evals repository and its pass rates were not read.
- No run of this Harness's models with and without the controls.

## 3. The process cost: over-engineering of the process

### Takeaway
Superpowers fights code over-engineering with a heavy process. For a small
change it still asks for approaches, a short design doc and approval before
building. The bootstrap tells the agent that "The skill is overkill" is a
rationalization. This is the opposite risk: ceremony larger than the task.

### Cited Findings
- **Hard gate**: "Nothing gets built until your human partner approves the
  design doc: the short one for a small change". — [brainstorming]
- **Bootstrap red flags**: "This is just a simple question" → "Questions are
  tasks. Check for skills."; "The skill is overkill" → "Simple things become
  complex. Use it." — [using-superpowers]
- **Size of always-reachable text**: 15 skills, 143,103 bytes of `SKILL.md`.
  — [pin], measured 2026-12-05
- **Opinion**: one-line fixes and throwaway scripts are "pure friction". — [botmonster]

### Inferences
- Inference: brainstorming's quick path ("everything that matters is in the
  request") softens the gate. The bootstrap's "1% chance" rule pushes the other
  way. Which wins depends on the model.

### Gaps
- Not measured on this Harness's models.

## 4. Comparison with this Harness

### Takeaway
The Harness has one general rule, "Make the smallest coherent change", and a
bounded-change work shape. It has no explicit rule against unrequested
features, abstractions or refactors. It has no reviewer step that looks for
"Extra". Superpowers is richer here. Its best ideas fit as a few lines in the
Harness's existing owners, without the workflow around them.

### Cited Findings (Harness, 2026-12-05)
- `docs-harness/harness-constraints/1120-work-shape-proof-completion.md:35`:
  "Make the smallest coherent change; do not choose an undocumented default that
  expands product policy."
- Same file, lines 20–21: bounded change "implement the requested local result
  with an ephemeral plan and focused proof"; lines 42–43 and 56–58: inspect the
  final diff.
- No tracked file says YAGNI, minimal diff, no extra abstractions or blast
  radius. No TDD, brainstorming, design-approval or code-review skill exists.
- `docs/AI_PROBLEMS.md:54` names "Silent Scope Creep & Over-Engineering" as a
  known problem (consumer doc, not loaded at session start).
- `R&D/ponytail-research/reports/Ponytail and the harness repo.md` (2026-11-23)
  already recommended rewriting ponytail's minimal-code rules in Harness form,
  for code projects only, after a pilot. No pilot record was found.
- `docs-harness/project-constraints/1115-unit-test-authority.md:17-18`: a
  general request "does not by itself authorize writing unit tests". This
  conflicts with superpowers' TDD skill ("Write the test first", "Delete
  means delete").
- The blast-radius port from a pstack study, named in this study's brief, was
  not found in tracked files. Only `R&D/pstack-cursor-plugin.md:39,77` mention
  `blast-radius` as a catalogue entry.

### Inferences
- Inference: four superpowers patterns carry the over-engineering value and do
  not need the workflow:
  1. The **Missing / Extra / Misunderstood** check of a diff against the request.
  2. "A stated rationale never downgrades a finding" for self-review.
  3. "Don't add features, refactor other code, or 'improve' beyond" the
     request (generalized from the GREEN step).
  4. The YAGNI check on review suggestions: confirm real usage before building
     a "proper" version.
- Inference: patterns 1–3 fit in #075's Execute step 6 (inspect the final diff)
  and in the coding sub-session brief. Pattern 4 fits wherever review feedback is
  handled.

### Gaps
- No behavioural test of these lines in this Harness. A replay scenario would be
  needed before claiming an effect.

[pin]: https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7
[brainstorming]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md
[plans]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-plans/SKILL.md
[TDD]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/test-driven-development/SKILL.md
[implementer]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/subagent-driven-development/implementer-prompt.md
[task-reviewer]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/subagent-driven-development/task-reviewer-prompt.md
[code-reviewer]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/requesting-code-review/code-reviewer.md
[receiving-review]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/receiving-code-review/SKILL.md
[using-superpowers]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/using-superpowers/SKILL.md
[sdd-dispatch-spec]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md
[strict-cost-spec]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/docs/superpowers/specs/2026-06-10-strict-cost-sdd-design.md
[release-notes]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/RELEASE-NOTES.md
[botmonster]: https://botmonster.com/coding/superpowers-skills-framework-for-coding-agents/
