# Check one decision at a time

[permissions.json](../assets/permissions.json) models a slice of four active
rules. Read the owners under `docs-harness/` and check the translation.
Each query concerns one actor, action, target and task at one instant.
Assume ordinary, necessary local work with no other restrictions. Keep
test generation, code changes and delegation symbolic.

| Fact | Interpretation and source |
| --- | --- |
| `live` | The task is current and the grant being examined has not expired or been revoked. [#009](../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md) allows authority to continue across turns. |
| `implement` | The user requested work that requires the selected local code edit under #009. |
| `test_grant` | The user requested or permitted writing these unit tests, possibly earlier in this task. [#058](../../../../docs-harness/project-constraints/1115-unit-test-authority.md) also covers editing and generating them. Running existing tests is outside this action. |
| `review_only` | Only a review was requested. #009 and [#075](../../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md) keep it read-only. A follow-up question on an authorized change is a different context. |
| `worker` | The acting session was delegated under [#074](../../../../docs-harness/harness-constraints/1120-session-role-and-judgment.md). |
| `research_exception` | The worker qualifies under the specific host research rule referenced by #074. Use false for ordinary coding workers. |
| `delegation_grant` | Independent task and host authority for this delegation, supplied as an assumption. #074 limits who may exercise it. |

The exclusions capture the meaning of review-only and the worker exception.
An explicit test request can stand alone. A revoked grant can be represented
by its original request with `!live`. Re-evaluate each action separately
if grants expire independently. The model omits other actions, time order
and the detailed host eligibility checks.

## Run

Use [check.py](../scripts/check.py) with Python 3.9+ and a local
[Z3 executable](https://github.com/Z3Prover/z3/releases/tag/z3-5.1.0).
Use `--z3 PATH` or `Z3_EXE` if Z3 is outside PATH. For an independent check
pass `--cvc5 PATH` or set `CVC5_EXE` to a [cvc5 executable](https://github.com/cvc5/cvc5/releases/tag/cvc5-1.3.4).
Prefer both for proposed policy changes. State which engines actually ran.
If tools are missing, use verified portable binaries in scratch within task
authority or report the missing prerequisite. No Python packages are needed.

On Windows x64 the pilot used the following release assets. Verify the
archive SHA-256 before extracting. Use the executables by absolute path.

| Release asset | SHA-256 | Files to extract |
| --- | --- | --- |
| [Z3 5.1.0 wheel](https://github.com/Z3Prover/z3/releases/download/z3-5.1.0/z3_solver-5.1.0.0-py3-none-win_amd64.whl) | `1561efd36e06f4cb7cbf11b63a2fba8fc8fdeb9c5754df90c84f9bd7a4864552` | Open as ZIP and extract `bin/z3.exe` |
| [cvc5 1.3.4 shared build](https://github.com/cvc5/cvc5/releases/download/cvc5-1.3.4/cvc5-Win64-x86_64-shared.zip) | `acacd00709c37b0e7a9ce15e0dbbe08accfc7ed5b829c5e4709a56230f9fe18c` | Keep `bin/cvc5.exe` with its DLLs |

From this skill's folder, run the relevant commands. Quote literals starting
with `!`. A missing fact stays free. Use `--out NEW_DIRECTORY` to save each
SMT-LIB query and the raw replies in a fresh scratch directory.

```text
python -I scripts/check.py
python -I scripts/check.py --action write_tests --when live implement "!test_grant"
python -I scripts/check.py --action edit_code --when live review_only
python -I scripts/check.py --action spawn_worker --when live worker "!research_exception"
```

## Read the result

The four queries per action ask whether only a grant, only a refusal, both
or neither can hold. A `sat` result provides one example in `true`. All
other listed facts are false in that example. The `hit_` names identify
matching rules. Recheck the witness against their source text.
An `unsat` result rules out that outcome under these assumptions. Its
`core` lists sufficient named assertions. Before calling a core minimal,
recheck the core alone and remove each assertion in turn.

- Exit 0 means no overlap in scope. Read **all** reachable outcomes.
  Only `denied` reachable means refusal. Only `allowed` reachable means
  modeled permission. `uncovered` identifies a gap. For example, a live
  task alone supplies no general edit authority.
- Exit 1 means `conflict` is reachable. Name both matching rules and the
  facts that activate them. A conflicting draft remains hypothetical.
- Exit 2 means inconclusive. Discard partial results. Check assumptions,
  source changes, tool errors, disagreement or timeouts. The default is
  five seconds per process. Narrow the case before raising `--timeout`.

## Try a change

First run the unrestricted baseline. Then try a **new** grant or refusal in
memory. These examples introduce a conflict with #058, narrow the grant,
and try a refusal that conflicts with #009 respectively.

```text
python -I scripts/check.py --action write_tests --allow live implement
python -I scripts/check.py --action write_tests --allow live implement test_grant
python -I scripts/check.py --action edit_code --deny live implement worker
```

Confirm `proposal_applies` is reachable in the unrestricted run. Attribute
a new conflict to the draft only when the witness includes `hit_proposal`
and the opposite rule. Recheck that exact input on the baseline and the
narrower draft with `--when`. In this filtered run `proposal_applies` can
be `unsat` because the revision excludes that case. `proposal_possible`
checks reachability without the filter. A globally impossible draft gives
exit 2. Its lack of conflicts proves nothing.

For a **replacement**, copy the JSON to scratch, replace the affected
clause and use `--model PATH`. Adding both versions would test coexistence.
Each named list is a conjunction. Separate lists on the same side are
alternatives. Each exclusion rules out one combination. Use unique lowercase
identifiers. Name new clauses after their source. Only encode Boolean facts
supported by the text. Record any missing concepts before interpreting results.

The runner checks the four source fingerprints. For a changed source,
read the change and reconcile the affected clauses in the copy before
updating its SHA-256 over UTF-8 text without BOM and with LF line endings.
A newly added file needs explicit modeling. The runner does not read policy
from prose. Compare both versions on a positive and a forbidden case.
Deliberately weaken a guard in scratch and expect a concrete violation.
Rerun the original after removing the draft. Report newly uncovered or
unreachable decisions even if the conflict query returns `unsat`.
