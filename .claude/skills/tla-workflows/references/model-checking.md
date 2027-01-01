# Check a workflow with TLC

## Define the claim

Start with the smallest sequence that could break the requirement. Name the
actors, state, allowed actions, terminal states and failures. Separate an action
that must never occur (safety) from one that must eventually happen (liveness).
Record finite bounds and the assumptions about scheduling and message delivery.
Ask only about missing semantics that change the verdict.

Map each requirement to a named invariant, temporal property, action guard or
explicit gap. State what would count as a counterexample before running TLC.

## Build the model

Use the supplied spec or write a small `.tla` and matching `.cfg` in a fresh
workspace. Keep a source reference for each property. Capture the difference
between starting an operation and applying its effect when the gap matters.

- Define `Init`, `Next`, the state tuple and `Spec == Init /\ [][Next]_vars`.
  Assign or preserve every variable in each action.
- Keep `TypeOK` to variable domains. Give each safety claim its own name so
  TLC can identify it. Check the claim independently of the guard, for example
  by tracking outstanding obligations in the history.
- Put the actual checks in the configuration. Keep deadlock detection on and
  model deliberate termination. For liveness, state the fairness assumption
  for each relevant action. Explain what any state or action constraint excludes.

Proceed once every modeled claim is enabled in the configuration and each
omission is visible.

## Run and interpret

Use [tlc.py](../scripts/tlc.py) with Python 3, Java and a trusted local
[TLC JAR](https://github.com/tlaplus/tlaplus/releases/tag/v1.7.4).
From the skill directory, run the following command with the
workflow's files. `--jar` defaults to `TLA2TOOLS_JAR`. Use `--java` for a
runtime outside PATH and repeat `--module` for local TLA+ dependencies.

```text
python -I scripts/tlc.py --spec Flow.tla --cfg Flow.cfg --jar PATH_TO_JAR
```

The runner stages the inputs in a new directory, runs one TLC search worker
and saves `summary.json`, `tlc.stdout` and `tlc.stderr`. It uses an in-memory
fingerprint set for small models. Inspect the inputs before running. Keep
private traces in task-owned storage. If the tools are missing, return the
prepared inputs, name the missing prerequisite and offer the
[install guide](../../formal-verification/setup/README.md).

| Exit | Meaning | Next step |
| --- | --- | --- |
| 0 | TLC completed the search | Check coverage before reporting that no counterexample was found within the bounds. |
| 1 | TLC reported a violation | Read the first failing property and the trace. Identify the action and state changes that broke it. |
| 2 | Inconclusive | Read `reason` and `diagnostics`: an error, a timeout, missing setup or a vacuous run. Preserve the failed run separately. |

A clean search is vacuous, exit 2, when the configuration names no `INVARIANT` or
`PROPERTY`, or when no step reaches a state beyond the initial ones. Repair the model or
configuration and rerun. For a deadlock-only check, name `TypeOK` as an invariant. A model
that only enumerates initial states stays exit 2: report its claim from the counts in
`summary.json` and say that no transition was checked.

The runner cannot see a partly vacuous model, so establish that a useful outcome is reachable. For example, check a disposable
copy with an extra invariant saying that outcome never occurs. A violating
trace reaching it is the witness. In a second copy remove one relevant guard
and require a counterexample to the named property. If another check fires
first, isolate the intended property in that copy. For a registered check
store both edits as [controls](../../../../docs-harness/formal-verification/README.md#controls).
Restore the guard and rerun. Mark untested or vacuous claims inconclusive. Preserve the bounds,
assumptions, inputs, command, counts, evidence paths and remaining gaps.
A model trace becomes an implementation finding only with matching observations.

## Example for worker permissions

[WorkerAuthority.tla](../assets/WorkerAuthority.tla) models ordinary workers
and a single effect. [WorkerAuthority.cfg](../assets/WorkerAuthority.cfg)
bounds the search to two workers, two targets and two grants or scope changes.
It checks safety and whether issuance is enabled. There is no fairness
assumption or guarantee that a worker eventually submits.

`jobs` retains unanswered orders across grants. `live` tracks the orders
issued since the current grant began. `IssueMatchesHistory` checks that
the coordinator can issue exactly when the grant is active and that worker
has no live order. Each grant advances the epoch, even for the same scope.
Only an accepted attempt removes an order from the pending set.

Compare a single task and action using the original order fields. The
model abstracts away result values, UUIDs, replay of a completed ID and
forged fields. `QueueUnissued` injects an invalid request at epoch zero
for the controls. It has no row in [the ledger](worker-orders.md).

```text
python -I scripts/tlc.py --spec assets/WorkerAuthority.tla --cfg assets/WorkerAuthority.cfg
python -I scripts/tlc.py --spec assets/WorkerAuthority.tla --cfg assets/scope-only.cfg
```

The [negative control](../assets/scope-only.cfg) ignores the epoch. Expect
`RegrantNeedsNewOrder` after a repeated grant, with or without a revoke.
In separate disposable copies of the first configuration, add
`NeverOverlaps` to witness two epochs for one worker and `NeverExecutesNew`
to witness a successful later order. Read the traces. To require an
intervening revoke with one target, restrict `Grant` to `scope = None`
in a scratch copy. Restore the original model for the full run.
