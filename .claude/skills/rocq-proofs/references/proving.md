# Prove and verify in Rocq

## Select the environment

Read the project's build files, load paths, toolchain and dependencies.
Inspect sources and plugins before compiling. Rocq can run user code.
Work with reviewed input and task-scoped authority. Keep build products
and experiments in scratch. Record the actual Rocq, Stdlib and OCaml
versions. Keep host settings unchanged.

Use the project's pinned build when available. For a standalone pilot,
the [Rocq image](https://hub.docker.com/r/rocq/rocq-prover/) used on Linux
amd64 had rocq-core 9.2.0, rocq-stdlib 9.1.0 and OCaml 4.14.2. This command
uses a cached image and mounts only a disposable directory. Copy the
reviewed sources and verifier there first. Replace the path and arguments.

```text
docker run --rm --pull=never --network none --cap-drop ALL --mount "type=bind,src=ABSOLUTE_SCRATCH,dst=/work" -w /work rocq/rocq-prover@sha256:33926fb3757b2b560c3844157bd64173a26b6d338a256be1ae5eec8df2019025 python3 -I verify.py Policy.v --theorems Policy.correct
```

If the toolchain is missing, use an authorized isolated environment or
report the missing prerequisite with the
[install guide](../../formal-verification/setup/README.md). Avoid changing global opam switches.

## State the claim

Fix the source revision, inputs, preconditions, and observable result.
Show that the premises hold together for at least one useful input.
Model the relevant data independently from the candidate algorithm.
For example, the [worker receiver](../../tla-workflows/scripts/epoch.py)
checks a row selected by ID. A specification based on membership needs
unique keys to justify a first-match search. Prove the initial invariant
and preservation across each command. Compare stored results as well as
the acceptance flag.

For equivalence prove both directions. A receiver that always refuses may
be sound and still fail completeness. For a proposed refutation, check
a concrete violation or prove the negation. Failure of a tactic alone
leaves the claim unresolved. For a new model, weaken one guard in a
disposable copy and verify a witness. Restore the guard, check that the
witness no longer violates the claim and rebuild.

## Keep the claim fixed during a repair

An edit can finish a proof by weakening its theorem or a definition under
it. Save the claims **before the first edit**, outside the project folder:

```text
python -I -X utf8 scripts/verify.py Types.v Policy.v --theorems Policy.sound --save-statements claims.json
```

This works while proofs are unfinished. After the edit run the usual command
with `--statements claims.json`. It compares each theorem and every local
definition it reaches, and exits 1 on a difference. Proof changes pass.
Renamed bound variables count as a difference. Installed libraries are outside the comparison.

A reported difference is a decision for the User, even for a harmless rename:
show both versions. Save again only after they accept the new claim. A missing
file or theorem exits 2; it never counts as unchanged.

## Compile and audit

Use `rocq repl` for stuck goals and `rocq compile -q File.v` for a standalone
source. Resolve earlier type or import errors before revising tactics.
Finish proofs with `Qed.` and preserve computational transparency where
needed. Check the exact types against the requested claims. Run
[`Print Assumptions`](https://rocq-prover.org/doc/V9.2.0/refman/proof-engine/vernacular-commands.html)
for each target, including any function selected for extraction. Follow
unexpected assumptions through helper lemmas. Leave no `Admitted`, `admit`
or disabled checks in a delivered proof. Explain every permitted axiom.

For flat, self-contained projects with no allowed axioms, run
[verify.py](../scripts/verify.py) with Python 3.9+ and Rocq 9.2. Supply
files in dependency order and qualified target names. Example from the
skill folder with the user's files at the indicated paths.

```text
python -I -X utf8 scripts/verify.py Types.v Policy.v --theorems Policy.sound Policy.complete --kernel
```

The helper copies the given files into a new temporary directory,
compiles them and checks that each named claim has a proposition as its
type. It prints each type for you to compare with the approved statement.
It requires a closed assumption report for every selected target.
`--kernel` also runs `rocq check -silent -o` on the compiled modules.
Inspect its summary separately for assumptions beyond the selected targets.
For logical prefixes, external imports, non-ASCII names, permitted axioms
or older Coq use the project's native commands and review the reports.

| Exit | Meaning |
| --- | --- |
| 0 | The requested mechanical checks passed. Review types and warnings before accepting. |
| 1 | A command failed, a check failed or the assumption report was unexpected. Inspect the diagnostic. |
| 2 | Invalid invocation, timeout or environment failure. Resolve the cause before concluding. |

Use `--rocq` or `ROCQ` for a local binary outside PATH. The default
`--timeout` is 60 seconds per process. A timeout supplies no counterexample.

## Extract and compare

Append `--extract Policy.decide --out NEW_DIRECTORY` with the actual
function name. The helper audits the selected names, uses standard
[Rocq extraction](https://rocq-prover.org/doc/V9.2.0/refman/addendum/extraction.html)
and compiles both generated sources with `ocamlc`. It retains
`receiver.ml` and `receiver.mli` only on success. Choose a new scratch
directory for simulations. Keep adapters separate from generated code.

Read the interface before writing an adapter. Record the encoding of
numbers, identifiers and missing values. Run a successful and a rejected
input. Compare the same ordered events against the receiver. Report the
first difference, including the state before it. For matching runs, state
counts and exclusions. Extraction, bindings, storage and concurrency need
their own evidence.

## Migrate legacy Coq

Establish a successful baseline or record its failures. Check dependency
availability and whether old versions must still work. For a Rocq-only
target, check [Stdlib changes](https://rocq-prover.org/doc/v9.0/refman-stdlib/changes.html)
before moving standard-library imports to `From Stdlib Require Import`.
Preserve project namespaces and review Corelib imports separately.
Adapt build commands and package references for the pinned target,
then rebuild in a clean directory. Compare public statements, assumptions
and any extracted interfaces across versions. Keep unresolved dependency
ports visible.
