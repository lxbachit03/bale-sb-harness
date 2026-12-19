# anti-overengineering.mdc (PatrickJS/awesome-cursorrules): over-engineering coverage and porting

Read 2026-12-05. Rule at `b044f95`; Harness at `0a80bbb`. Sources as in
[product-and-architecture.md](product-and-architecture.md) and
[alternatives-and-fit.md](alternatives-and-fit.md). Static evidence from
[ygz-static-test.md](ygz-static-test.md).

## 1. Which over-engineering behaviours does the rule name, and how does the Harness compare?

### Takeaway
The rule names minimal diff, unrequested code, abstractions, dependencies, full-file
rewrites and impossible-case error handling. It is **silent on tests, docs and comments**
(the salvage removed that clause) and only implicit on new features and new files. The
Harness is stronger on tests and dependencies (authority gates) and weaker on
abstractions and defensive code (no explicit clause).

### Cited Findings
| Behaviour | Rule text (line) | Harness text |
| :--- | :--- | :--- |
| No unrequested features (YAGNI) | "Only change what was asked" (8): implicit | #075 step 1 "Establish the observable outcome"; step 3 "do not choose an undocumented default that expands product policy" |
| Minimal diff | "rewrite entire files for small changes" (10); "verify you only changed requested code" (12) | #075 step 3 "smallest coherent change"; step 6 "Inspect the final diff" |
| Unrequested abstractions | "add abstractions without a concrete need" (10) | none explicit |
| Unrequested files | "confirm no unrequested files were touched" (12), after the fact | none for code; #074 "create only the structure the change needs" is about Harness docs |
| Unrequested tests | none (removed from PR #218) | #058: explicit User authority required |
| Unrequested refactors | "modify unrequested code" (10) | #009 "Preserve existing changes"; not explicit on refactors |
| Dependencies | "import unnecessary dependencies" (10) | #009 dependency installation needs specific authority |
| Defensive error handling | "error handling for impossible scenarios" (10) | none |
| Ask when unsure | "When unsure, ask" (8) | #074 pause the dependent action when intent is missing |
| Report adjacent issues, do not fix | none | #074 risks carry a proposal (report, not act) |

Sources: [rule](https://github.com/PatrickJS/awesome-cursorrules/blob/b044f956f021b6e8877f16781bcfc466a6a120e9/rules/anti-overengineering.mdc);
Harness files linked in [alternatives-and-fit.md](alternatives-and-fit.md).

### Inferences
- Inference: the rule is a style reminder; the Harness rules are authority gates. A gate
  ("needs User authority") is harder to argue around than "without a concrete need".
- Inference: the rule gives no way to tell a legitimate multi-file change from
  scope creep. In a layered codebase (YGZ: proto → gRPC → Application → Domain) a
  correct one-field change touches 4–5 files; "no unrequested files" can push an agent to
  ask or to under-deliver.
- Inference: the rule never tells the agent what to do with a real defect it notices
  outside scope. In YGZ test 1 that defect exists (`Coupon.UseCoupon()` never decrements
  stock). The rule makes the agent leave it, but not report it.

### Gaps
- No behavioural evidence: the User chose static evaluation, so no agent was run with or
  without the rule. Every "prevents" below is a reading of the text, not a measurement.

## 2. Does a Cursor `.mdc` rule port to the Harness hosts?

### Takeaway
Yes, trivially, because only the body matters. The frontmatter (`globs`,
`alwaysApply`, `description`) is Cursor's loader contract and has no meaning on Claude
Code, Codex, OpenCode or Antigravity. The body (3 sentences) can go into `AGENTS.md`, a
constraint read before changes (#075), or a skill. Each host loads those files its own way.

### Cited Findings
- **Harness hosts**: Claude Code, Codex, OpenCode, Antigravity (rnd skill step 2; `utilizing-tools-claude|codex|opencode|agy` skills). — `git ls-files`, 2026-12-05
- **Shared entry**: `AGENTS.md` is the only tracked agent entry file; it routes every session to `docs-harness/INDEX.md`. — `AGENTS.md`, 2026-12-05
- **Cursor semantics** not re-verified: Cursor docs redirect to `docs.grok.com` (308) on 2026-12-05. — `curl -sI`
- **Placement cost**: #075 is read "before changing anything … not a session-start read", so a clause there loads only on change tasks. — [#075](../../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md) Enforcement

### Inferences
- Inference: the best port is 2–3 clauses appended to #075 "Execute a change" step 3
  and step 6, written in the Harness's own words, through `improve-harness`. That adds
  about 60–80 tokens to a file loaded on change tasks only, and nothing to session start.
- Inference: a consumer repository that uses Cursor (YGZ ships 28 `.mdc` files) could
  take the rule file as is, but it should restore the tests clause and resolve the conflict
  with its own testing rule first (see [ygz-static-test.md](ygz-static-test.md)).

### Gaps
- Whether Codex or OpenCode give a constraint file the same weight as `AGENTS.md` text is
  not measured.
