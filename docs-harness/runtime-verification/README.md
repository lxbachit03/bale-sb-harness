# Runtime verification

Use [the skill](../../.agents/skills/runtime-verification/SKILL.md) for
a specific claim. Use the [CLI](../../.agents/skills/runtime-verification/scripts/runtime.py)
to compare typed observations, with Python 3.9+ and no packages. Work
from the project root. Substitute the installed skill tree if needed.
[INDEX](../INDEX.md) routes this guide on demand.

## Choose the smallest check

| Question | Evidence |
| --- | --- |
| Does this deployment have the expected topology? | A current metadata sample for that target. |
| Did the receiver apply a sale exactly once? | Observe the persisted count after delivery and retry. |
| Does the application see the documented topology? | Compare the same field from both sources and inspect differences. |
| Can I reuse a previous observation? | Replay it offline. Check the covered target and inputs and any unmeasured changes. |

## Consumer setup

For a one-off comparison use a case already in the checkout and omit
`--save`. For authorized private storage run once from the Consumer Git root.

```powershell
$rv = '.agents/skills/runtime-verification/scripts/runtime.py'
$local = 'docs-harness/runtime-verification/local'
python -I -B $rv init
```

The command creates `local/` with its self-ignoring `.gitignore` and a short README.
Keep cases, sample files, local adapters and saved results there. Never
put credentials or personal data in a case, arguments or observed values.
Do not initialize during an inspection, sync or replay. The store is
independent of the Formal Registry. Existing stores are left intact.

The CLI checks Git visibility before storage or replay. Inspect
`git ls-files -- docs-harness/runtime-verification/local` and
`git check-ignore -v docs-harness/runtime-verification/local/.gitignore`
if refused. Preserve existing files. Ignoring a tracked path cannot remove
its history. Keep private backups outside Git. Use the
[protected sync](../../.agents/skills/harness-retro/LOOP.md#5-sync-to-the-consumer)
with a guard that covers both stores. Only this README may sync in this
folder. Compare protected hashes before and after. An older guard may
lack this exclusion.

## Case format

Example for a project with its own `tools/observe.py` command. Adapt the
inputs, lifetime and independently specified values to the task. Save as
`local/retry.json` under this guide when retention is authorized.

```json
{
  "version": 1,
  "claim": "AC-2 Redelivering the same sale leaves one receipt and eight units",
  "target": "disposable-01",
  "inputs": ["src/stock.py", "tools/observe.py", "fixtures/sale.json"],
  "max_age_seconds": 900,
  "metadata": "docs-harness/runtime-verification/local/deployment.json",
  "expect": {
    "metadata": {"topology": "replica"},
    "execution": {"topology": "replica", "receipts": 1, "stock": 8}
  }
}
```

- Use distinct regular files with repository-relative, forward-slash
  paths. Include the AC, fixture, relevant implementation, configuration
  and probe where available. Case, metadata and runner are hashed
  automatically. The target should identify the specific instance or build.
- Every declared source is required. For execution only, omit both
  `metadata` entries. For a configuration-only claim omit `execution`.
  Use the same key only for the same fact at the same boundary and time.
  Distinguish expected differences such as `stockBefore` and `stockAfter`.
- A metadata file has this structure. Replace the illustrative timestamp
  with the actual collection time and include its UTC offset.

```json
{"target":"disposable-01","captured_at":"2026-12-22T15:00:00Z","observed":{"topology":"replica"}}
```

## Run and replay

Use an existing reviewed project command. A local adapter may select
facts from the real output. Keep expectations outside the probe.
A completed measurement writes one UTF-8 JSON object to stdout and exits
zero, even when the product disagrees with the AC. Example of a defect:

```json
{"target":"disposable-01","observed":{"topology":"replica","receipts":1,"stock":6}}
```

A live probe may include `captured_at`. Otherwise the CLI uses its completion
time. For a historical observation keep the original timestamp. Use scalar
fields. The CLI compares exact JSON values, including type, and keeps
only declared keys from each source. Use integers in agreed units for money.
Keep output small. Run a trusted executable directly. The CLI is not a sandbox.

```powershell
python -I -B $rv check "$local/retry.json"
python -I -B $rv check "$local/retry.json" --save before -- python -I -B tools/observe.py
python -I -B $rv replay before
python -I -B $rv check "$local/retry.json" --save after -- python -I -B tools/observe.py
```

The first command reports missing execution for the combined case. Run
the last command after a scoped fix, using fresh disposable state. Only
the explicit arguments after `--` launch a probe. Put `--timeout SECONDS`
before that separator to override 60 seconds. Use a probe that bounds
and cleans up its own child processes. Exit codes apply to the comparison.

| Exit | Verdict | Interpretation |
| --- | --- | --- |
| 0 | PASS | All required current observations match. |
| 1 | FAIL | Complete, consistent facts contradict an expectation. Inspect `mismatches`. |
| 2 | INCONCLUSIVE | Missing, expired, conflicting or invalid evidence, unavailable command, timeout or input drift. Inspect `gaps` and `changed`. |

`--save ID` creates `local/run-ID.json` once. Use 1–64 lowercase ASCII
letters, digits, hyphens or underscores, starting with a letter or digit.
The record includes the case, selected observations, times, file hashes,
and hashes of the argument list and probe output when available. It omits
raw arguments, stderr and unrelated observations. Keep the reviewed
invocation in the task's reproduction notes.

`replay ID` checks integrity and recomputes the recorded verdict without
launching the probe. SHA-256 detects accidental change and does not
authenticate the producer. Freshness covers the declared files, runner
and lifetime. A current run can have a failing verdict. Missing or changed
inputs and expired evidence block reuse even for a recorded PASS. A live
environment can change within its lifetime. Confirm the target and rerun
when that matters. A comparison cannot establish behavior outside its inputs.
