# Formal verification registry

For a code change, Agent decision or Harness rule, start with
[scope and stopping criteria](../../.agents/skills/formal-verification/SKILL.md#decide-the-scope).
Use `registry.json` to find a check and `evidence.json` to see which
inputs its last recorded result covered.

## Working with a claim

| Task | Action |
| --- | --- |
| Routine local change with no affected claim or registered input | Use focused project checks. No Registry setup is needed. |
| Inspect recorded results | Use [Harness status](#harness-status). Report coverage and stop. |
| Change a rule, transition, algorithm, model or registered input | [Compare the working tree](#compare-an-improvement) before and after. Check direct changes and prerequisites. |
| Verify a specific claim | [Choose a method](../../.agents/skills/formal-verification/SKILL.md#select-by-evidence), then compare with the actual implementation when the claim concerns code. |
| Keep a result for reuse | Follow [consumer setup](#consumer-setup) if needed, then [register the verified inputs](#register-or-reverify-a-check) within scope. |

For example, a retry can return success twice while creating two orders.
Observe the order count and stored key after both deliveries. Use TLA+
if the question depends on delivery order. Use Z3 for combinations of
conditions at one decision. A proof for a reference function needs a
separate comparison to the receiving service.

Keep the evidence with the task. For each affected claim, give its source
and revision, prior freshness and verdict if any, new check and bounds,
observed effect and remaining gap. A missing catalog leaves coverage
unknown. Continue the checks available for this task without silently
initializing a registry or changing a saved result.

## Consumer setup

Keep personal data in `docs-harness/formal-verification/local/` within
each consumer checkout. This guide is shared. The base pilots next to
it belong to the base repository. Neither supplies consumer evidence.

| Under `local/` | Purpose |
| --- | --- |
| `registry.json` and `evidence.json` | Personal catalog and recorded results |
| `models/` and `records/` | Local specifications, adapters and evidence files |
| `.gitignore` | Ignores everything in this directory, including itself |
| `README.md` files | Local folder guides |

Leave application sources in place. Use repository-relative paths such
as `docs-harness/formal-verification/local/models/Order.tla`. Keep the
shared skill runners as declared inputs when applicable. Their changes
can still invalidate a result. Keep personal reports out of shared files.

Inspect existing data first. For authorized setup, run **one** command
from the consumer Git root. Nothing is initialized during sync or status.

| Starting point | Command |
| --- | --- |
| New consumer, including one with only copied base pilots | `python -I .agents/skills/formal-verification/scripts/registry.py --init empty` |
| Reviewed data in the former top-level `formal-verification/` | `python -I .agents/skills/formal-verification/scripts/registry.py --init from-root` |
| Reviewed consumer pair directly beside this guide | `python -I .agents/skills/formal-verification/scripts/registry.py --init legacy` |

Setup refuses existing, redirected or tracked destinations. It makes
no changes to the Git index, configuration or top-level ignore files.
An empty pair reports INCONCLUSIVE. Save its full JSON report as a
baseline before registering the first check.

Migration copies the selected store, preserving the originals. Review
the source for unrelated data before copying. The local ignore rule
replaces any top-level ignore file of that store in the copy. The
shared guide stays outside the copy. The importer rejects base pilot
IDs, relocates catalog paths and preserves evidence bytes. Inspect any
paths embedded in model code or records. Review newly stale results
and rerun the affected checks before recording a replacement. If both
old locations contain consumer data, reconcile them before migration.

Run `python -I .agents/skills/harness-check/scripts/harness_check.py --formal`.
The `formal-git` row reports tracked or addable files in the personal
and former root directories, including unregistered work. It flags
evidence records outside personal storage. Check `git ls-files` and
`git check-ignore -v` for the reported paths. Keep user data intact.
Ignoring a path cannot remove it from the index or Git history. Any
cleanup of old copies or tracking requires separate
[authority](../harness-constraints/0822-user-authority-operation-gate.md).

[Harness sync](../../.agents/skills/harness-retro/LOOP.md#5-sync-to-the-consumer)
can update only this guide within `docs-harness/formal-verification/`.
Protect both storage locations from additions, overwrites and deletions.
Check file names and hashes before and after sync. Keep a personal backup
of `local/` outside the checkout, including its hidden files. A fresh
clone will not contain ignored files. Restore the backup for the same
project and inspect freshness before reuse.

## Inspect the working tree

From the repository root, use Python 3.9 or later. The [checker](../../.agents/skills/formal-verification/scripts/registry.py)
reads local text files. Inspection needs no solver, Git history or network
access. It writes nothing and never executes commands from the catalog.
The model filters below refer to base checks.

```text
python -I .agents/skills/formal-verification/scripts/registry.py
python -I .agents/skills/formal-verification/scripts/registry.py --model worker-authority
python -I .agents/skills/formal-verification/scripts/registry.py --model harness-permissions --json
```

The default root is the checkout containing the skill. Use `--root PATH`
to inspect another local copy with its own catalog and snapshots.
The default scan covers all registered checks. A model filter limits file
comparisons to one group. Both JSON documents must be well formed.
The base reads its own pair beside this guide. A consumer reads
`local/` first, even when incomplete. Only when it is absent can a
consumer read the former root store. A missing or invalid pair is
INCONCLUSIVE. Check the location shown in text or `registry_dir` in JSON.

| Freshness | Exit | What to do |
| --- | --- | --- |
| `CURRENT` | 0 | Read the **recorded** verdict and its limits. No inputs changed. A recorded failure is still a failure. |
| `STALE` | 1 | Review the changed or missing files, definition or prerequisite. Repeat the relevant verification before reuse. |
| `INCONCLUSIVE` | 2 | Resolve a missing snapshot, invalid catalog, unknown model or unreadable input. Do not claim success. |

The highest exit code wins. A source edit invalidates reuse of the
evidence for that source. It does not refute the theorem. Restoring
the original inputs restores their match. A status request stops at
this report. Check unaffected rows even when another input is unreadable.

## Compare an improvement

For a direct code change, [authorized improvement](../../.agents/skills/improve-harness/SKILL.md)
or [ticket solution](../tickets/README.md#formal-evidence-when-solving)
affecting formal claims or inputs, save the full pre-edit report outside
the checkout. Use a separate baseline for each intervention or ticket.
Include existing local edits. A baseline from HEAD alone can misattribute
earlier work. In PowerShell, run from the repository root.

```powershell
$checker = '.agents/skills/formal-verification/scripts/registry.py'
$before = Join-Path ([IO.Path]::GetTempPath()) ("registry-" + [guid]::NewGuid() + ".json")
python -I $checker --json | Set-Content -LiteralPath $before -Encoding utf8
```

Inspect the baseline before editing. Preserve it until the last comparison.
After editing, run the following command. Add `--json` for the `impact` map.

```powershell
python -I $checker --baseline $before
```

Use the same model filter for both commands. Prefer the full catalog for
shared rules and runners. Use a report generated by this version of the
checker. Missing, corrupt or differently filtered baselines give exit 2.
Capture a new baseline per checkout and after migration. The temporary
report checksum binds a personal baseline to this checkout and location.
If comparison is unavailable, inspect current rows separately and use the
original diff to identify affected claims.

- **Impact** lists added, removed and changed checks, including dependents
  in prerequisite order. Compare the paths to the task diff. A second
  edit to an already stale Lean file still affects Lean and replay.
- **Freshness** and the exit code still describe the current selection.
  An unrelated stale check can give exit 1 with empty impact. A removed
  check can disappear from the current selection and still need review.
- **Verification** uses [formal-verification](../../.agents/skills/formal-verification/SKILL.md)
  for the affected claims. Empty impact says nothing about unregistered
  changes. Keep new results in the reply, improvement record or ticket. This
  temporary report is separate from `evidence.json`.

## Harness status

Use [harness-check](../../.agents/skills/harness-check/SKILL.md) for a
read-only report alongside the usual structural checks. Run from the
repository root. The third command uses the full pre-edit report above.

```powershell
$check = '.agents/skills/harness-check/scripts/harness_check.py'
python -I $check --formal
python -I $check --formal --full
python -I $check --formal --full --baseline $before
```

`--formal` summarizes freshness and recorded verdicts. It lists stale,
failed or inconclusive checks with their IDs and evidence. `--full` adds
current successes and the claims. With either view, `--baseline` adds
the `formal-impact` row, including changes to a recorded verdict.
If comparison fails, inspect the separate current status row.
The overall result still covers the full catalog, even when a ticket
affects only one entry. Use the impact and ticket scope for acceptance.

The status command evaluates the **recorded verdict** as well as
freshness. Stale evidence, a current recorded failure or exposure of
personal files to Git gives exit 1. An unavailable Git index gives exit 2.
An inconclusive check, a current inconclusive verdict or an unavailable
report gives exit 2. Errors take precedence over drift. A clean report
means all registered results are current and recorded as passing and
the structural and applicable Git checks passed. This command runs no solver and updates
no evidence. Default and session-start checks omit the formal rows.

## Registered scope

These two models belong to the base repository.

| Model ID | Evidence and rerun path |
| --- | --- |
| `worker-authority` | [Permission Epoch](<../../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/epoch-alignment.md>) covers the cooperative receiver. The TLC, Z3, Lean and Rocq checks feed `replay`. See [#174](https://github.com/lxbachit03/base-harness-repo/blob/7c715dfaf8fec5bca0a6e7626a18333308f33d6b/harness-improvements/1214-permission-epoch-alignment.md) and [#175](https://github.com/lxbachit03/base-harness-repo/blob/7c715dfaf8fec5bca0a6e7626a18333308f33d6b/harness-improvements/1214-formal-verification.md). |
| `harness-permissions` | The [Z3 policy guide](../../.agents/skills/z3-constraints/references/checking.md) covers modeled parts of #009, #058, #074 and #075. [#171](https://github.com/lxbachit03/base-harness-repo/blob/7c715dfaf8fec5bca0a6e7626a18333308f33d6b/harness-improvements/1214-z3-constraints.md) records both conflict and coverage results. |

A change to `epoch.py` affects the whole worker model. A change to
`PermissionEpoch.lean` affects Lean and the combined replay. A change
to #058 affects only the policy model. The catalog lists active
verification inputs. Historical prototypes, new files, undeclared
imports, host tool versions and unmodeled behavior need separate review.
The canonical skill paths use `.agents`. Check the Claude mirror with
[harness-check](../../.agents/skills/harness-check/SKILL.md).

The base repository stores pilot files under `R&D/` and historical
records under `harness-improvements/`. A checkout lacking those files
cannot reuse those results. Use a local model and local evidence for
consumer claims.

## Register or reverify a check

1. In `registry.json`, add a model under a stable lowercase ID with
   `name`, common `sources` and named `checks`. Give each check a
   `skill`, a scoped `claim`, `inputs` and a `record` path to the evidence.
   Include configuration, adapters, runners and other files that can
   change the result. Use repository-relative paths with forward slashes.
   Optional `requires` lists prerequisite check IDs in the same model.
   Keep dependencies acyclic. Add [`controls`](#controls) for every
   check whose verifier can run on a copy of its inputs.
2. Review the sources and their translation, including Z3 source
   fingerprints. A new check without evidence stays `INCONCLUSIVE`.
   Before capturing a dependent, verify that every prerequisite is
   `CURRENT` with a recorded `PASS`. Resolve any counterexample first.
3. When saving evidence is in scope, capture the actual verifier run,
   review it and preview the change as below. A status report cannot
   serve as a run. Keep `evidence.json` under the recorder's control.
4. After writing, inspect `harness-check --formal --full`. Rerun each
   affected comparison separately within scope. When retiring a check,
   review dependents and remove its definition and snapshot together.

### Controls

A check that has never failed may be unable to fail. A **control** is one
wrong edit that the verifier must refuse. List controls under the check:

```json
"controls": {
  "gate-ignores-epoch": {
    "file": "models/Order.tla",
    "find": "/\\ j.epoch = generation",
    "replace": "",
    "expect": "Invariant OldOrderRefused is violated",
    "with": "models/Order.cfg"
  }
}
```

| Field | Meaning |
| --- | --- |
| `file` | A declared input or source of the check or of its prerequisites, but not the runner |
| `find`, `replace` | Exact text that occurs once, and the wrong text |
| `expect` | Text that only this failure prints. A name that a clean run prints too is refused. |
| `with` | Optional input. The control runs only with a command that names it, such as one of two TLC configurations. |
| `property` | Optional name of the TLC property, for output that omits it, as with temporal properties |

After a passing run, `--capture` repeats the command on a temporary copy of
the declared inputs, unchanged first and then once per control. A control
counts as caught on exit 1 with the expected text. A missed control, or a
TLC property that no control names, limits the run to INCONCLUSIVE.
Recording PASS needs receipts that together cover all controls. Use
repository-relative arguments, so that the copy is what gets checked.

Write one control per property, taken from a fault that could really happen.
To show that a wanted state is reachable, let the edit add the deliberately
false invariant and expect its violation. When a control is missed, either
another guard already prevents the fault, or a property is missing: find out
which before changing the control. A control on a proof shows only that the
proof broke; a changed claim needs a statement or a counterexample.

Checks without controls keep working. The report marks them.

### Capture and review

Run from the Git root. For example, the base policy check uses the
declared runner below. In a consumer, substitute the local check ID,
runner and arguments. With `--root DIR`, the verifier runs in DIR.
Use the exact forward-slash paths declared in `inputs`. Review the
script and arguments yourself. Only `--capture` runs the explicit
Python command after `--`. Use each specialist's usual tool setup.

```powershell
$registry = '.agents/skills/formal-verification/scripts/registry.py'
$run = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString() + '.json')
python -I $registry --capture harness-permissions.z3 --out $run -- .agents/skills/z3-constraints/scripts/check.py
(Get-Content -LiteralPath $run -Raw -Encoding UTF8 | ConvertFrom-Json).run
```

Choose a new file outside this checkout or in ignored private `records/`.
Receipts contain local paths, arguments and output. Keep secrets out and
retain needed receipts privately. The verifier may have its own output
options. The Registry checks inputs and prior evidence before and after
execution. Capture exits 0 for a possible PASS, 1 for a possible FAIL,
or 2 for INCONCLUSIVE or a refused operation. Check for a receipt.

Review the exact claim, coverage, controls and limits. Check any runtime
observations separately. Keep the command, versions, assumptions, result
and controls in the declared `record`. An existing record must match its
capture. After editing it, capture again. A new note can be created
between capture and preview. Keep earlier historical records intact.

| Output | Supported interpretation |
| --- | --- |
| TLC completed a bounded search or found a violation | Check properties and trace before choosing PASS or FAIL. |
| Z3 policy or SMT runner | Review the full policy or model and expected answers. A filtered policy query cannot certify the whole policy. When the claim says that every case has a decision, add `--no-gaps`; without it a gap exits 0. |
| Lean or Rocq | Check the targets and assumptions. A failed proof attempt leaves the claim open. |
| Project adapter | Emit one JSON object with the check `id`, `verdict` and nonempty `evidence`. Use exit 0 for PASS or 1 for FAIL. |
| Missing tool, unknown output or incomplete coverage | Use INCONCLUSIVE or leave the prior evidence untouched. Exit 0 alone cannot justify PASS. |

For a reviewed pass, preview first. To cover several configurations of
one check, pass all receipts after `--record` together. Use the same
runner and exit code. Run a control outside `controls` separately.

```powershell
python -I $registry --record $run --verdict PASS --json
```

Check the previous status, record, input hashes and affected dependents.
In a preview, `freshness` describes the proposed catalog state. Inspect
the registry separately for its current state. Only after review,
publish the same selection with `--write`.

```powershell
python -I $registry --record $run --verdict PASS --write
python -I .agents/skills/harness-check/scripts/harness_check.py --formal --full
```

Recording exits 0 for an accepted preview, write or identical retry,
including a reviewed FAIL or INCONCLUSIVE. A refusal exits 2. On changed
inputs, another checkout, a different HEAD or a newer result, inspect
the change and capture again. If another writer owns `evidence.json.lock`,
wait for it to finish. A write replaces one result atomically.

The revision anchors the working tree at capture. Hashes cover the
actual declared inputs, including local edits. New results also bind
the runner, exit code and receipt digests to the snapshot. Earlier
version 1 results remain readable. Checksums detect accidental edits.
They do not authenticate the operator or establish proof coverage.

Files use SHA-256 of UTF-8 text without a leading BOM, with CRLF and CR
normalized to LF. Other whitespace and comments count. `@definition`
covers the check ID, sources and check definition. An `@model.check` key
binds a comparison to a particular prerequisite snapshot. Refreshing one
result cannot silently refresh a comparison. Treat snapshots as reviewed
repository data. Hashes cannot establish the truth of a recorded verdict.

[Harness Index](../INDEX.md)
