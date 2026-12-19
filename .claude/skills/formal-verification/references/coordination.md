# Coordinate evidence for one question

## Define the shared case

Identify the source revision, expected outcome, initial state, inputs and
observable effect. Give each claim a precise subject. For a grant, keep
the task, worker, order ID, stored epoch and presented epoch distinct.
Check what each model actually represents. Mark omitted fields or events
before comparing decisions.

## Pass evidence between methods

Use the rows that fit. Follow dependencies in either direction.

| Need | How to connect the checks |
| --- | --- |
| Rule conflict and reachable workflow | Ask Z3 for a witness. Turn its facts into a TLA+ state predicate and check reachability from the real initial conditions. A satisfying assignment alone says nothing about reachability. |
| Decision inside a trace | Take the state immediately before the disputed action. Give Z3 those facts and the matching rule set. Check the action's effect against the trace. |
| General guarantee | Use a trace to expose missing premises. State the quantified claim in Lean or Rocq, prove it or check a counterexample. Include a reachable success so a permanent denial cannot pass unnoticed. |
| Specification and implementation | Check both soundness and completeness where equivalence is claimed. Replay the same ordered inputs against the executable model and authorized observations. Compare decisions and resulting state, including rejected writes. |

Use all four when requested or when all four questions matter. For example,
on a worker regrant, check whether B can be issued while A is still pending
and whether a late A can consume B. Examine the reachable sequence with
TLA+, the two decisions with Z3, expiry across later grants with Lean,
and ledger updates with Rocq. Check real behavior separately.

For Permission Epoch, check the `worker-authority` registry entry.
For the separate constraint model use `harness-permissions`.
In the base repository, use the
[phase 1 inputs and commands](<../../../../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/epoch-alignment.md>)
when present. Use `epoch-guards.json` for order decisions. The default
Z3 policy model covers different actions. If the pilot is absent, find
the local model or describe the missing translation. Prior results only
describe the revision and inputs that produced them.

## Reconcile results

Compare the common observations at each step. On disagreement, show the
first different input, decision or state. Check the source, assumptions,
encoding and bounds. Distinguish an unreachable input, omitted observation,
model error and implementation error. Keep dependent conclusions open
until the difference is explained. Continue independent checks.

For a combined report, give one row per claim and method. Attach a trace,
solver witness, audited theorem or matched observation count as applicable.

- **PASS** means the stated claim holds within the reported scope.
- **FAIL** needs evidence contradicting the claim, such as a reachable
  counterexample to a workflow invariant.
- **INCONCLUSIVE** covers missing coverage, unavailable tools, failed proof
  attempts and unresolved disagreements. Name what would settle it.
- **STALE** means the evidence no longer matches the source or inputs.
  Check prerequisites in the [registry](../../../../docs-harness/formal-verification/README.md).
  Reconcile the change and rerun affected checks before relying on it.
- **NOT_APPLICABLE** means the method cannot address this question.
  Explain any requested method omitted on these grounds.

A deliberately weakened control should expose the named failure. Report
it separately. Keep a bounded result, a theorem and observed agreement
separate even when they support the same conclusion.
