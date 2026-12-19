# Matt Pocock's skills (mattpocock/skills): alternatives and fit per skill

Read 2026-12-05. Target commit `4536c43243015826ff5a107fa6379f3f2419ae6c`. Harness at
`main` `4840b67`. Sources: [B] =
`https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c`;
Harness files by repository path; Harness figures from a Code Mode search worker run
(Haiku 5.5, 2026-12-05) and direct `git` and `diff` commands.

## 1. Harness baseline (2026-12-05, `4840b67`)

### Takeaway
The Harness is a documentation-and-skills repository with no product code to test. It
has 24 mirrored skills, a ticket and plan system in files, and no issue tracker. It
already contains one skill copied from the target and one skill shaped by it.

### Cited Findings
- **Tracked files**: 699 (591 `.md`, 46 `.html`, 25 `.py`, 22 `.yaml`, 9 `.json`, 3
  `.ps1`, 2 without extension, 1 `.pdf`), from `git -c core.quotePath=false ls-files`.
- **Skills**: 24 `SKILL.md` in `.claude/skills/` and 24 in `.agents/skills/`; the folder
  lists match. Names: asset-design-systems (3 variants), blast-radius, domain-audit,
  goal-griller, harness-check, improve-harness, init-harness-repo, lesson-path,
  onboarding, prd-research, prompt-leverage, rnd, sequence-execution-plan,
  ticket-solving, typesafe-ai, utilizing-tools-* (5), writing-for-agents, xia.
- **Copied skill**: `.agents/skills/writing-for-agents/` was added in commit `84bd1ee`
  (2026-08-15, "feat: integrate skill writing-for-agents"). Its description is
  identical to the target's. A word-level diff of `SKILL.md` against the target shows
  only punctuation rewording (the target removed em-dashes); a raw diff of
  `SKILL-MECHANICS.md` has 10 changed lines (`<` and `>` together). No file in the skill folder names Matt Pocock, MIT or a source
  link; a repository-wide search found "pocock" only in R&D files, one rnd eval prompt
  and record #099.
- **Shaped skill**: `goal-griller` says it "is inspired by the `grill-me` pattern";
  record [#099](../../../../harness-improvements/1124-goal-griller-question-rounds.md)
  (2026-11-24) adopted question rounds and "yes accepts the recommendation" from
  `grilling`.
- **Prior study**: `R&D/aihero-skills-research/Wayfinder_and_grill_me.md` (2026-11-24)
  covers `grill-me`, `grilling` and `wayfinder`; it is not in the rnd format.
- **Constraints**: #009 (installs, commits and `AGENTS.md` writes need explicit
  authority), #074 (role, evidence), #075 (smallest change, no unrequested features),
  #058 (unit tests need User authority). PERSONA selects "Plain / Controlled
  (STE-lite)", about 80% of ASD-STE100.
- **Root license**: the repository root has no `LICENSE` or `NOTICE` file (root
  listing: `AGENTS.md`, `Lessons`, `R&D`, `README.md`, `docs`, `docs-harness`,
  `harness-improvements`).

### Inferences
- Inference: the Harness already uses the target's best-known pieces. The remaining
  question is which other skills add something new.

### Gaps
- `SKILL-MECHANICS.md` differences were counted, not read line by line.

## 2. Per-skill comparison

### Takeaway
Of 27 skills, two give ideas worth borrowing (`retro`, `handoff`). Two are already in
the Harness (`writing-for-agents` copied, `grilling` ideas borrowed). The rest are
covered by existing Harness skills, assume an issue tracker or code product, or
conflict with a constraint.

### Cited Findings

| Target skill | Closest Harness owner | Finding | Verdict |
| :--- | :--- | :--- | :--- |
| `writing-for-agents` | `writing-for-agents` (same text) | Copied 2026-08-15; upstream changed only punctuation since; no MIT notice in the copy. — [B/skills/productivity/writing-for-agents/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/productivity/writing-for-agents/SKILL.md) | Keep; add attribution |
| `grilling`, `grill-me`, `grill-with-docs` | `goal-griller`, #099 | Rounds and yes-accepts already borrowed. — [B/skills/productivity/grilling/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/productivity/grilling/SKILL.md) | Done (Borrow, 2026-11-24) |
| `wayfinder` | `sequence-execution-plan`, plans/ | Studied 2026-11-24; needs an issue tracker. | Borrow ideas only (prior study) |
| `retro` | `improve-harness`, `harness-check` | Seven improvement categories (navigation, automated checks, coding standards, global AGENTS.md, tool economy, no-ops, information access); "a mechanical violation gets a deterministic check"; AGENTS.md "used incredibly sparingly". `improve-harness` starts from "observed reusable friction" but has no checklist of where to look. — [B/skills/engineering/retro/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/retro/SKILL.md) | Borrow |
| `handoff` | `compact-before-task.md`, coding/prd sub-session briefs | Date the document and warn that claims may be stale; reference artifacts by path instead of copying; name skills to call; redact secrets. `compact-before-task.md` lists what to keep but not the date, staleness warning or redaction. — [B/skills/productivity/handoff/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/productivity/handoff/SKILL.md) | Borrow |
| `wait-what` | PERSONA STE-lite | Re-pitch in ASD-STE100 with the glossary; the Harness already writes in STE-lite and has `UBIQUITOUS-LANGUAGES.md`. — [B/skills/productivity/wait-what/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/productivity/wait-what/SKILL.md) | Reject (covered) |
| `research` | `rnd`, `xia`, built-in deep-research | 138 words: background agent, primary sources, one Markdown file. `rnd` is stricter (pinned versions, dated figures, verdict). — [B/skills/engineering/research/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/research/SKILL.md) | Reject (covered) |
| `domain-modeling` | `domain/` contract, `domain-audit`, `UBIQUITOUS-LANGUAGES.md` | `GLOSSARY.md` + ADRs at repo root; the Harness keeps confirmed/uncertain domain records in `docs-harness/domain/` and forbids creating structure a template mentions. — [B/skills/engineering/domain-modeling/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/domain-modeling/SKILL.md) | Reject (covered, different layout) |
| `setup-matt-pocock-skills` | `init-harness-repo` | Edits `CLAUDE.md`/`AGENTS.md`, writes `docs/agents/`, may add a git remote. — [B/skills/engineering/setup-matt-pocock-skills/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/setup-matt-pocock-skills/SKILL.md) | Reject (write surface) |
| `to-spec`, `to-tickets`, `implement`, `implement-spec`, `triage` | `prd-research`, `ticket-solving`, tickets/ | Publish to GitHub/GitLab issues with triage labels; the Harness keeps tickets in files. — [B/skills/engineering/to-spec/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/to-spec/SKILL.md) | Reject (tracker model) |
| `code-review` | Claude Code `/code-review`, `blast-radius` | Two-axis review (standards, spec) in parallel subagents; same name as the Claude Code built-in. — [B/skills/engineering/code-review/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/code-review/SKILL.md) | Reject (covered, name clash) |
| `tdd` | #058 | Test-first by default conflicts with "obtain User authority before writing unit tests". — [B/skills/engineering/tdd/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/tdd/SKILL.md) | Reject (constraint conflict) |
| `diagnosing-bugs` | `blast-radius`, `xia` | Feedback-loop-first debugging for code; the Harness has no product code. Its "redact every secret first" rule is good practice. — [B/skills/engineering/diagnosing-bugs/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/diagnosing-bugs/SKILL.md) | Reject for this repo |
| `codebase-design`, `improve-codebase-architecture`, `prototype`, `wizard` | none needed | Code-product skills (deep modules, HTML refactor report, throwaway prototypes, bash wizards). | Reject (no code product) |
| `pr` | memory: commit directly to main | PR-body shape; this repo commits to `main` unless asked. — [B/skills/engineering/pr/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/pr/SKILL.md) | Reject (workflow) |
| `teach` | `lesson-path` | Multi-session learning records in the workspace; `lesson-path` already builds Vietnamese learning pages. | Reject (covered) |
| `to-questionnaire` | `prd-research` question tracking | Async questionnaire for another person. | Reject (covered enough) |
| `ask-matt` | `docs-harness/INDEX.md` routing | Router over this plugin's skills only. | Reject (only useful with the plugin) |

### Inferences
- Inference: the two Borrow items each fit one existing owner file and need no new
  skill, which matches #075 ("leave out ... single-use helpers or files").
- Inference: installing the plugin would add a second `writing-for-agents` (same name
  as the Harness copy) and a second `code-review`; the namespaced form avoids clashes
  only when the user types it.

### Gaps
- No replay was run to show that the borrowed `retro` categories or `handoff` rules
  change agent behaviour here; that belongs to the later `improve-harness` request.

## 3. Fit checks

### Takeaway
Installing fails the write-surface, context-load and supply-chain checks for little new
value. Borrowing text passes every check but needs MIT attribution.

### Cited Findings
- **Write surface**: plugin install changes the User's Claude Code settings; the setup
  skill edits `AGENTS.md`/`CLAUDE.md`; four skills publish issues. #009 requires
  explicit authority for each. — [B/skills/engineering/setup-matt-pocock-skills/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/setup-matt-pocock-skills/SKILL.md)
- **Session retrieval**: no skill blocks Read or Grep or reroutes the start reads; but
  the setup block adds a second routing section to `AGENTS.md`, which the Harness keeps
  as a pointer to INDEX.
- **Host coverage**: Claude Code, Codex, Copilot (plugins); OpenCode via `npx skills`;
  Antigravity not documented. — [B/README.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/README.md)
- **Context load**: about 2.5 KB of always-loaded descriptions (11 model-invoked
  skills), measured from frontmatter bytes on 2026-12-05.
- **Data and supply chain**: auto-update on three hosts; `npx skills@latest` runs an
  unpinned installer; skills publish to GitHub/GitLab once configured.
- **License and governance**: MIT; one maintainer; closed to new skills.

### Inferences
- Inference: verdict for the repository as a whole is Reject (install); per skill,
  Borrow `retro` and `handoff` ideas, and fix attribution for the copied
  `writing-for-agents`.

### Gaps
- Behaviour on Windows was not observed because nothing was installed.
