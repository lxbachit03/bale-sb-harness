---
name: harness-check
description: Report Harness drift and proposed fixes. Include formal evidence status or a raw requirements comparison when requested.
disable-model-invocation: true
---

# Harness Check

Keep reviews read-only. For general status, run the full structural check.
Add formal status or compare raw requirements only when requested.

## 1. Run the script

From the repository root, run

```text
python -I .agents/skills/harness-check/scripts/harness_check.py
```

For BaleSBH, use `--deep` to inspect registered source catalogs or
`--target BASE/desktop-control` for one source or skill. These are separate
from the parent full check. See [routing](../../../docs-harness/harness-routing/README.md).
For a separate checkout, add `--root "<path>"`. Capture the full output
in private scratch if the host may truncate it. Keep the RESULT line,
every row, its rule owner and all items, including repeated rows.
Exit 0 is clean, 1 indicates drift and 2 means incomplete. Report errors
verbatim. `info` gives context and can require review.

For automation or large reports, add [`--json`](references/json-output.md).
Use its status and exit even when individual checks passed. Without Python 3,
use the [manual checklist](references/manual-checks.md) for the requested
scope and report the script run as unattempted.

### Focused checks

Use the matching mode for a scoped task. Each runs separately.

| Task | Arguments and action |
| --- | --- |
| Session alignment | `--quick`. For the read list, add `--session --model <id>` with the applicable `--host` and workflow `--intent` flags per [INDEX](../../../docs-harness/INDEX.md#session-retrieval). The list leaves RESULT unchanged. |
| One ticket | `--ticket "<path>"` accepts the folder or `ticket.md`. Add `--check-resolution` before resolution. Report blocking IDs, optional defaults and evidence gaps under the [ticket rules](../../../docs-harness/tickets/README.md#automated-ticket-checks). Leave acceptance, status and closure to the authorized workflow. |
| PRD or FRD | `--prd "<ticket-folder>"` compares [reports and open items](../../../docs-harness/tickets/README.md#prd-report-consistency). Identify the report, AC, question and DoD IDs. Note skipped comparisons. Verify source coverage separately. Full and ticket checks include research on the ticket. |
| Domain | `--domain` with [change selection](../../../docs-harness/domain/README.md#check-metadata-and-change-impact). Separate invalid records, stale claims and review candidates. Name the source or dependency and claim to check. |
| New resource | `--next-id KIND [--slug SLUG]` checks IDs and proposes an identity. |
| Improvement | `--record PATH` checks one record. Use `--findings` separately with review findings on stdin. |

### Formal evidence on request

Add `--formal` to the full check. Add `--full` to list every entry,
`--baseline FILE` to compare a saved Registry report, or both. Follow
[formal-verification](../formal-verification/SKILL.md) for
[status](../../../docs-harness/formal-verification/README.md#harness-status).
Separate covered claims, freshness, recorded verdicts and impact.
Flag current failures, inconclusive evidence and unregistered behavior.
Propose the smallest rerun in dependency order. New proof needs a separate
request. A status check leaves solvers, repairs and evidence untouched.

Report each `formal-git` exposure separately. Ignored personal files are
expected. Propose [private storage or recovery](../../../docs-harness/formal-verification/README.md#consumer-setup)
without changing tracked files or the Git index.

## 2. Compare the raw requirements when asked

For a requirements comparison, add `--requirements` to the full check.
Use the User's requirements in `docs/raw-requirements/` in the target checkout.
If absent, report the comparison as unattempted and request the source.
Never substitute the Base Harness requirements for the project's own.
For every node that requires a behavior or resource, find implementation
evidence or cite the mismatch with file, node title and quoted text.
Parsing alone cannot establish compliance.

## 3. Report

Lead with RESULT or the equivalent JSON status and exit. Use the rows
and items for counts, classes and link locations. Summarize passes in one line. Give a
[proposal](../../../docs-harness/harness-constraints/0812-risk-proposal-suggestion-cross-link.md)
for each drift row, requirement mismatch and `links` notice about files
outside `docs-harness/`. These targets may be on another branch or gone.
Name unattempted checks, including a skipped requirements comparison.
Leave proposals to the User and preserve the original requirements.

## Checks

For individual rule owners, coverage and exclusions, consult the
[checklist](references/manual-checks.md).
