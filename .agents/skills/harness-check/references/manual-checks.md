# Manual Harness checks

Use this list when Python 3 is unavailable or you need a row's exact
coverage. Check only the requested scope. Use the same owners and report
any manual gaps. For reporting and requirements comparison, return to
[Harness Check](../SKILL.md).

| Check | Verifies | Rule owner |
| :--- | :--- | :--- |
| `routing` | Every `docs-harness/` file with an `ID:` line is linked from INDEX, directly or through a folder README.md that INDEX links (templates excluded) | INDEX.md > Session retrieval |
| `guide-routes` | Enumerate unnumbered shared guides on disk, including disabled hooks. Check links both ways with INDEX or the owning README, and follow owner links to detect missing children. See [scope](../../../../docs-harness/templates/README.md#routing-and-proof). | templates/README.md > Routing and proof |
| `index-links` | Every local INDEX link and anchor resolves; in a consumer repository (git does not track `docs-harness/`) a missing target under a base-only path (`harness-improvements`, `docs/raw-requirements`, `docs/tools`, `Lessons`, `R&D`) is `info` | INDEX.md > Session retrieval |
| `folder-tree` | Shared folders on disk and in INDEX's Folder Tree match both ways. Personal Registry data stays outside the tree. | INDEX.md > Session retrieval |
| `agents-length` | AGENTS.md stays within the line limit its own rule states. Over it, an `info` row asks for the question to the User. No row when AGENTS.md has no such rule. | AGENTS.md > Length of this file |
| `base-revision` | In a consumer only, an `info` row: the first line of `docs-harness/.base-revision` that the last sync wrote, or "base revision unknown" | harness-retro LOOP.md > 5. Sync to the consumer |
| `ids` | IDs are unique, sequence numbers unreused, and the name prefix and CREATED match the ID date | templates/README.md > Immutable identity |
| `metadata` | Required fields, PRIORITY, plan lifecycle, ticket identity, creation date, source and status in active and completed folders. Scoped checks show `ticket-lifecycle`. | templates/README.md > Common metadata and tickets/README.md > Work and lifecycle |
| `business-records` | Each area folder has numbered rules, its `Code compared` rows and the rows of `decisions.md` can be read | business-verification/README.md > What the check reads |
| `business-code` | No commit since the recorded one changed a path that a kept rule lists. Compare with `git log <commit>..HEAD -- <paths>`. | business-verification/README.md > Drift |
| `business-decisions` | No reviewed ticket decision was reworded, withdrawn or removed, and its rule still exists | business-verification/README.md > Drift |
| `business-review` | Informational: settled ticket decisions not compared yet, rules without listed code, uncommitted changes in listed code | business-verification/README.md > Drift |
| `business-log` | Informational: open drift and whether `drift-log.md` was saved | business-verification/README.md > Drift |
| `ticket-records` | Ticket links, folder README, decision index and dated records, applicable artifact manifests, populated Acceptance Criteria and Validation for resolution and completion | tickets/README.md > Ticket records and decision history |
| `ticket-dod` | Unique User item IDs, open priorities and defaults, closed outcomes and dates, required blockers and optional closeout | tickets/README.md > Ticket DoD |
| `ticket-prd`, `prd-review` | Paired report entries, quoted AC text, question links and pending questions against open User items. Scope notes identify any excluded reports or missing ticket. | tickets/README.md > PRD report consistency |
| `ticket-review` | Informational IDs, recorded defaults and unchecked criteria that need review. Check what the evidence establishes. | tickets/README.md > Evidence and handoff |
| `index-entries` | Each ID entry in INDEX and in the folder READMEs it links matches its file's ID and PRIORITY, once per route | templates/README.md > Routing and proof |
| `links` | Local links and anchors in Markdown resolve, with exact letter case. Skip `.claude/skills`, `docs-harness/templates`, `mock-sources` and `harness-vault/10 - Harnesses/*/docs-harness/templates` and personal formal and runtime data. Treat base-only targets as in `index-links`. For a consumer, list each missing target outside `docs-harness/` linked from inside it with `file:line` in an `info` row. | templates/README.md > Routing and proof |
| `skill-mirror` | `.agents/skills` and `.claude/skills` are byte-identical | docs/tools/claude/README.md > 7.1 |
| `folder-readmes` | Every `docs-harness/` folder outside template scaffolds has README.md; a folder that a ticket `docs/README.md` manifest links, and every folder inside it, is exempt and listed in an `info` row | docs/raw-requirements/skills/init-harness-repo.json > Yêu cầu 1.6 |
| `formal` | With `--formal`, check registered inputs and recorded verdicts. List exceptions, or all checks with `--full`. | docs-harness/formal-verification/README.md > Harness status |
| `formal-git` | Report tracked or addable files under the consumer's personal and previous registry locations and records outside personal storage. | docs-harness/formal-verification/README.md > Consumer setup |
| `formal-impact` | With `--formal --baseline FILE`, show affected checks and dependents separately from existing drift. | docs-harness/formal-verification/README.md > Harness status |
| `requirements` | With `--requirements`, every `docs/raw-requirements/` JSON file parses; its text is printed for step 2 | docs/raw-requirements/README.md > JSON format |
| `next-id` | With `--next-id`, prints the next ID (max + 1), CREATED in Asia/Bangkok and, with `--slug`, the file name; a lowercase-kebab-case slug whose file is free passes | templates/README.md > Immutable identity |
| `record-metadata` | With `--record`, the record sits directly in `harness-improvements/`, is named `MMDD-kebab-case.md`, has every metadata field, an `IMPROVE_HARNESS` ID, TAG and a valid PRIORITY | improve-harness SKILL.md > 1. Preserve the baseline |
| `record-sections` | With `--record`, every `##` section of `templates/harness-improvement.md` in order, `Purposes` directly after `Objective` with a `- [ ]` or `- [x]` item | improve-harness SKILL.md > 1. Preserve the baseline |
| `record-listed` | With `--record`, one entry in `harness-improvements/README.md` with the file's ID and PRIORITY | improve-harness SKILL.md > 1. Preserve the baseline |
| `record-status` | With `--record`, `completed` has a Decision and Result that does not open with "pending"; `active` names a pending proof or choice | improve-harness SKILL.md > 4. Decide and report |
| `record-backup` | With `--record`, each `~/.harness-backup/<stamp>/` the record names has `RESTORE.md` and holds each backup copy's SHA-256 there; `info` when it names none | improve-harness SKILL.md > 2. Change the owning contract |
| `findings` | With `--findings`, each `- ` line on stdin has the review finding shape, and its quote matches the cited file within 2 lines; a command source is taken as given | improve-harness SKILL.md > 1. Preserve the baseline |

The `--quick` mode runs the rows from `routing` to `base-revision`. The `--findings` mode runs only its
own row, for `improve-harness` review findings.
