# Check a project rule with SMT-LIB

Use this path for numeric constraints or a project decision outside the
Boolean permission model. Establish the accepted rule and its observable
effect. For a calculation specify units, ranges, precision, rounding
point, equality and tie handling. If a choice changes the answer, use the
owner's decision or label the alternatives as assumptions.

## Prepare the query

Prefer a matching local model and check its registered inputs. For a new
claim, use a reviewed self-contained model in scratch unless project
evidence is in scope. Model implementation arithmetic separately from the
property. Account for machine limits, overflow and conversions. Mathematical
integers alone do not establish what a bounded type computes.

Declare the purpose and expected answer of each query before running it.
For a new invariant, the following sequence checks both reachability and violations.

1. Show a meaningful input is reachable under the assumptions (`sat`).
2. Check a deliberately flawed alternative where appropriate. Retrieve a
   concrete witness with `get-value` on a satisfiable branch.
3. Remove the control assumptions. Ask if the proposed rule can violate
   the property (`unsat` if it holds within the encoding).

The [split example](../assets/split.smt2) assumes two equal lines of
1–100 cents each. An odd cent goes to the first line. Rounding both
halves up can overspend. This example has no project authority.

## Run and interpret

From the repository root, with Z3 on PATH or `Z3_EXE` set, run

```text
python -I .agents/skills/z3-constraints/scripts/run_smt.py .agents/skills/z3-constraints/assets/split.smt2 --expect sat sat unsat
```

Substitute the reviewed project file and its own expected sequence.
Use `--z3 PATH` for an explicit binary and `--cvc5 PATH` or `CVC5_EXE`
for a second engine. See [solver prerequisites](checking.md#run).
The [runner](../scripts/run_smt.py) sends the same text to each engine
on standard input. Use one expected reply per `check-sat` or
`check-sat-assuming`. Keep status words out of echo messages.
Review commands first, including any file access or output redirection.
Run only trusted inputs. The runner compares replies. Review the
meaning of each assertion separately.

- Exit 0, `match`. Interpret each answer against its query. A `sat`
  control is evidence about the faulty alternative. A matching sequence
  alone cannot establish the intended property.
- Exit 1, `mismatch`. Inspect the first unexpected answer. For an
  unexpected `sat`, repeat that query with `get-value` to obtain the
  input. An unreachable domain leaves the claim unresolved.
- Exit 2, `inconclusive`. Inspect diagnostics, query count, missing
  binaries, disagreement or timeout. The default is 30 seconds per engine.
  Narrow the claim before increasing `--timeout`.

Replay relevant inputs in the actual code before reporting what it does.
State the source revision, units, assumptions, bounds, command, engines
and versions, expected and actual replies, witness and observed effect.
A missing runtime comparison limits the conclusion to the model.

For [retained evidence](../../../../docs-harness/formal-verification/README.md#register-or-reverify-a-check),
use the consumer's private models and records folders when applicable. Include the actual
sources, model, relevant adapters and runner in the registered inputs.
Keep expected replies and their meaning with the claim. Review solver
output before retaining it.
