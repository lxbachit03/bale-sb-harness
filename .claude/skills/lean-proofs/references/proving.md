# Prove and check a claim with Lean 4

## Fix the statement

Read the relevant code, specification and active constraints. Write down
the quantified inputs, preconditions, result and observable effect.
Record the expected theorem names and types before changing a proof.
Check that all premises can hold together and that the result does not
already follow from a premise that assumes the claim.

For example, in the [worker order receiver](../../tla-workflows/scripts/epoch.py)
an old order must stay invalid after revocation and a new grant, even
if the request presents the current version. Keep the stored
version distinct from the submitted version. Quantify over a list of later
events to cover any finite history. Prove a new order can still succeed.

For a new formalization, propose the smallest faithful model. List omitted
effects, such as concurrency and persistence. A finite trace can motivate
an invariant. To extend it to arbitrary histories, prove the initial case
and preservation by each permitted transition.

## Choose the environment

Use the project's pinned Lean and build instructions. Inspect unfamiliar
sources, imports and build steps before execution. Lean files can run code.
Use only reviewed sources within task authority. A temporary directory
isolates outputs but does not sandbox execution.

For standalone work use a local Lean binary and scratch outside the
checkout. Prefer the standard library. The pilot used
[Lean 4.36.0](https://github.com/leanprover/lean4/releases/tag/v4.36.0).
If a standalone run needs a portable release, check the matching archive
digest before extraction within task authority. On Windows x64 the pilot's
`lean-4.36.0-windows.tar.zst` SHA-256 was
`8b910f5395fe13b70f2f662831e3fdbd523686e4ec999919927b1c18b505b696`.
Use an absolute executable path. Keep global configuration unchanged.
Report any missing toolchain with the [install guide](../../formal-verification/setup/README.md)
and leave unexecuted claims open.

## Develop or refute

1. Record `lean --version`. Use `lean File.lean` for standalone work or
   `lake env lean Path/To/File.lean` inside the configured project.
2. Check the hardest obligation early. For a stuck proof, inspect one
   step at a time with `done` or `trace_state`. Resolve syntax and type
   errors before changing tactics. Extract a lemma for a recurring fact.
   Keep routine proofs compact. Remove diagnostic probes before delivery.
3. For a proposed refutation, negate the exact statement. A universal
   claim needs one witness satisfying the premises and violating the
   conclusion. To refute existence, rule out every candidate. Use
   `by decide` on concrete decidable propositions. A failed tactic, a
   timeout or a missing dependency leaves the claim unresolved.
4. When validating a new model, weaken a relevant guard in a disposable
   copy. Check a witness to the intended violation. Restore the guard,
   rerun the proof and confirm the witness no longer violates it. Check
   the positive case as well.

## Verify every target

Compare the final statements, definitions and assumptions with the
original claim. Preserve the project build and linter requirements.
For a Lake project, build the affected modules and inspect
`#print axioms Namespace.name` for each target using the project environment.
Review direct and transitive dependencies, including helper lemmas.
[Lean's validation guide](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)
explains the scope of these checks.

For a **reviewed standalone file**, use [audit.py](../scripts/audit.py)
with Python 3 and the fully qualified names selected before the audit.

```text
python -I -X utf8 scripts/audit.py File.lean Namespace.first Namespace.second --lean PATH_TO_LEAN
```

The command uses `LEAN_EXE` or `lean` by default. It builds a temporary
module with warnings as errors and imports the result into a separate
Lean check. It requires local, exported theorems with ordinary ASCII
identifiers. It prints their transitive axioms via `Lean.collectAxioms`.
The only permitted axioms are `propext`, `Classical.choice` and `Quot.sound`.
Inspect the printed list for stricter project policies.

| Exit | Interpretation |
| --- | --- |
| 0 | All requested declarations passed. Still check their types and meaning. |
| 1 | Lean rejected the build or audit. Identify the failing step before diagnosing the claim. |
| 2 | Invalid input, missing tool, timeout or incomplete evidence. Resolve the cause before concluding. |

The timeout defaults to 30 seconds per process. Use `--timeout` for a
different budget. For project imports, private declarations or unsupported
names, use the project workflow above. A successful build alone can
leave proof holes. Reject `sorry`, `admit`, `sorryAx`, unapproved axioms
and proof shortcuts that expand the trust assumptions.

## Compare with execution

Freeze the source revision, order, actor and initial state. Replay the
same events in the model and in authorized observations. Compare both
the decision and the state that survives the operation. Report the first
divergence with its input. If the observations match, state how many were
checked and which implementation behavior remains outside the proof.
