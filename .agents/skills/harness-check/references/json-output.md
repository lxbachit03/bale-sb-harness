# Harness check JSON

Add `--json` to a check to receive one UTF-8 document on stdout.
The same checks and exit codes apply to text and JSON. Use `--root`
for another checkout. Keep reports local. They can contain project
paths, titles and review details.

```powershell
$check = '.agents/skills/harness-check/scripts/harness_check.py'
$raw = python -I $check --json
$exitCode = $LASTEXITCODE
$report = $raw | ConvertFrom-Json
if ($report.version -ne 1 -or $exitCode -ne $report.exit) { throw 'Unexpected report' }
$report.counts | Format-List
$report.rows | Where-Object { $_.status -ne 'ok' } |
    Format-List status, check, summary, suggestion, items
```

Check `version` before consuming a report. Version 1 has these fields.

| Field | Meaning |
| --- | --- |
| `mode`, `root`, `target` | Command, checkout and selected ticket or record. A failed selection retains the requested path. Unavailable locations are null. |
| `exit`, `status` | 0 clean, 1 drift, 2 incomplete. Errors take precedence. A usage error has mode `arguments`. |
| `counts` | Row totals for `ok`, `info`, `drift` and `error`. Count issues separately from rows. |
| `rows[]` | Ordered checks. Each has `check`, `status`, `owner`, `summary`, `items` and a nullable `suggestion`. One check can appear more than once. |
| `items[]` within a row | Original `message` plus `path` and one-based `line` when identifiable. A finding line can refer to stdin. Unknown locations are null. |
| `data` | Structured evidence for the requested modes. Only present fields were collected. |

A suggestion grants no authority to change a file. An `info` row can
still identify work that a person must review. Never treat an absent
check as a pass.

| Request | Evidence in `data` |
| --- | --- |
| `--deep` or `--target ALIAS[/skill]` | `sources` lists verified paths, entry points, revision and worktree status for successful lookups. Deep adds skill names. Targeted skills include a hash and direct references. Check `source-unavailable` rows for failed lookups. |
| `--quick --session --model gpt-6` | `session` includes model, host, persona, steps, plans and tickets. Follow entries with `path` in step order. Honor `announce` before reading an add-on. Entries with only `note` explain selection. |
| `--next-id KIND --slug NAME` | `next_id` includes id, created and candidate paths. A suggestion reserves nothing. |
| `--ticket PATH` and full checks | `tickets` carries identity and state. `dod` gives open IDs by priority, defaulted IDs and `locations` for item headings. Consult the rows for missing or invalid files. |
| `--prd PATH` | `prd` lists counts and DoD availability per workspace. |
| `--domain` | `domain` counts and `impact` with IDs, paths and reasons. Null impact means no comparison. |
| `--formal` | `formal` includes freshness, verdict counts for current inputs, exceptions and any baseline impact. Add `--full` for all checks. Use the Registry CLI's own `--json` for its baseline. |
| `--requirements` | `requirements` contains parsed source nodes only when explicitly requested. It does not assess compliance. |

`data.session.intents` lists the requested workflows once, in argument
order. Omit `--intent` for common startup reads. Add `--intent coding`
or `--intent prd-research` with `--session`, or pass both flags. Only the
applicable host supplies dispatch details. BaleSBH keeps the full startup
list when the host guide requires every Markdown file. These flags grant no authority.

`data.session.persona` identifies the conversation style. Apply the
step 3 `note` with the selected instructions, including inherited rules.
For an unresolved style follow the `path` to the catalog instead.
The chat style never applies to repository content.

Each `data.session.plans[]` entry includes `references`, an ordered list of
header references without list markers. An empty array means none were
listed. The list omits plan bodies and does not establish target validity.

Use `--record` or `--findings` for the same checks as in text mode.
The [skill](../SKILL.md) explains when a scoped check is sufficient.
