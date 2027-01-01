# Ticket Workspace

This file owns ticket layout and lifecycle. docs-harness/harness-constraints/0822-user-authority-operation-gate.md owns operation authority.
Use the source's ticket ID and wording; do not invent requirements or business
numbers. Missing IDs use TBD and a stable lowercase-kebab-case slug.

## Intake and scope

Read the complete named source before creating records. A request to organize
tickets authorizes intake; a request to solve them includes implementation and
routine local proof under docs-harness/harness-constraints/0822-user-authority-operation-gate.md. Review/status requests remain read-only.
Preserve existing files and clarify ambiguous identity or folder collisions.

For one ticket use active/<ticket-number>-<slug>/ticket.md. For multiple tickets
from one source, use active/<batch-slug>/<ticket-number>-<slug>/ticket.md.
The batch is a container, not a ticket. Source text and agent interpretation
remain separate in ticket.md.

## Ticket records and decision history

Every ticket needs ticket.md, initialized from templates/ticket.md, and its own
`decision/README.md`. During authorized intake or solving, create or reuse both
the `decision/` folder and its README for each ticket, including each child of
a batch. The batch container is not a ticket. A read-only review reports missing
artifacts without creating them.

Each ticket folder, batch container and artifact folder under a ticket's
`docs/` also gets a short README.md from templates/folder-readme.md: a ticket
folder's README points to its ticket.md, a batch container's to its child
tickets, and an artifact folder's to the `docs/README.md` manifest. Create
them during authorized intake or artifact creation; they repeat nothing the
record or manifest already holds. A raw-evidence or source-copy folder that the
`docs/README.md` manifest links, and every folder inside it, needs no README:
its manifest row describes it.

Record the ticket source, owner when known, outcome, acceptance criteria,
scope, validation, risks/proposals, and status in ticket.md. Link its decision
history from ticket.md. Initialize `decision/README.md` as an index of the
ticket's decision files; state `No decisions recorded yet` until there are any.
Keep the index and links current without overwriting existing history.

Record each material choice made to resolve that ticket in a separate
`decision/MM-DD-<lowercase-kebab-case-name>.md`, using the local date in
Asia/Bangkok. Start from templates/decision.md and record the full year in the
file, context, chosen approach, rationale, alternatives when relevant,
decision-maker or authority, status, consequences, and supporting evidence.
Each evidence link must resolve to the source or section that actually supports
the cited choice or rationale; code outside `docs-harness/` in a consumer
repository follows the exception in Proportional artifacts. When a source
cannot be linked, identify it and the missing proof explicitly instead of
linking an unrelated section.
Distinguish a proposal from an accepted choice and an agent's technical judgment
from User-approved policy. Update a decision's status when it is superseded;
preserve its history. If the path already exists, reuse the same decision only
when identity is clear; otherwise choose a distinct slug or numeric suffix.
Never overwrite another decision. Do not invent past choices for an existing
ticket. Ticket decisions are supporting artifacts, not canonical Harness
resources: do not assign them global resource IDs or individually index them
in docs-harness/INDEX.md.

## Ticket DoD: items awaiting the User

Every ticket also gets `ticket-DoD.md` (DoD: definition of done), initialized from
templates/ticket-DoD.md during authorized intake or solving: the single list
of questions the User must answer and actions the User must take before the
ticket can be resolved. A read-only review reports a missing file without
creating it.

Add an item as soon as the work needs the User: an unknown acceptance
criterion, a choice between approaches, a missing access, an approval for an
external or authority-gated action, a manual check only the User can run. Give
it the next `U<n>` ID, state what is needed, link what it blocks, and offer
options with your recommendation. Ask about open items in the report.
Present optional items with their defaults so work can proceed without a reply.

Triage every item before asking: does the User really need to answer it? Take
the first rung that fits:

1. **Settled by evidence** (code, PRD, docs, earlier User answers): answer it
   yourself, cite the source, and record it Closed as `answered-from-evidence`.
2. **Required**: different answers would change an acceptance criterion's
   observable outcome, or it touches an authority gate (dependency install,
   external write, test authority, push), a product decision, money, security
   or user data. Only the User may lower it. Naming an AC is not enough: who
   owns the work, or how it is organized, rarely changes the outcome.
3. **Optional**: a safe, reversible default satisfies every acceptance
   criterion. Record the default, why no criterion depends on the answer, and
   where it will apply.
4. Otherwise **required**.

The User may raise an optional item to required at any time. When the ticket is
resolved, close each still-open optional item as `defaulted` with the default
applied; list those defaults in the report so the User sees every choice made
on their behalf.

When the User answers or acts, move the item to Closed with the answer, date
and the ticket.md section or decision file that applies it; never delete
items. prd-research writes each pending PRD/AC question as an item that
carries its question and AC IDs and links the report entry; the reports keep
the analysis, this file tracks what the User still owes. With nothing open the file says
`Nothing awaiting the User.` ticket.md links the file instead of repeating its
items.

## Proportional artifacts

Add only artifacts the task needs:

- apis.md when API behavior or data preparation is relevant;
- entities.md when persistence, schemas, or enum behavior is relevant;
- docs/README.md and docs/ when attachments or additional generated artifacts
  need a manifest. Inline-only intake does not need an empty docs/ folder.

Use the corresponding templates. If an inventory is applicable, record a real
review date, evidence sources, and verified facts or an explicit unknown.
Record non-applicability briefly in ticket.md; do not create empty inventories
merely to satisfy a layout. Preserve existing inventories and manifests.

Every artifact under docs/ has one owner, resolvable link, purpose, source or
generator, and status in its manifest. Shared batch artifacts live in the
batch docs/ with their own manifest. Implementation source stays in its normal
repository location; link it rather than copying it into the ticket. In a
consumer repository, where git does not track `docs-harness/`, a ticket stays the
same on every branch while the code changes: write a path outside `docs-harness/`
as backticked text with its branch (`TradingService/Foo.cs#L60` on
`feature/x`) instead of a link, in ticket files and decision evidence alike.

## Work and lifecycle

Default to active/; discover nested ticket.md records and read only relevant
tickets. Read completed history for a named ticket or a real dependency.

Use intake, ready, in-progress, blocked, or resolved as appropriate. Work one
ticket at a time unless independent parallel work has been requested. When a
batch ticket is blocked, continue another independent requested ticket.

Acceptance proof marks a ticket resolved, and only while `ticket-DoD.md`
has no open required item; an item the User waives is closed as waived, and
open optional items close as defaulted. Keep it in active/ for review unless
the User requested closure or approved the active-to-completed move; that
authority may already exist earlier in the task. Preserve artifacts and history
including the `decision/` folder when moving, update status to completed, and
maintain current links.

If a completed folder still declares active metadata, report the mismatch in a
read-only task. Normalize it only during authorized ticket maintenance; preserve
the history and report the correction. Location does not itself grant a write.

## Formal evidence when solving

Use the [registry](../formal-verification/README.md) and
[formal-verification](../../.agents/skills/formal-verification/SKILL.md)
only for relevant acceptance work during authorized solving. Intake
records the source requirements and stops. A status review can inspect
existing evidence without changing the workspace.

For each affected criterion, record the claim, check ID if registered,
initial and final freshness, method, actual result, evidence, bounds and
gaps in `ticket.md` under Validation. Keep material choices in `decision/`.
Use the existing manifest only for retained artifacts. A temporary
registry report needs no new ticket folder. Keep prior evidence intact.
When the User calls `formal-verification` for a ticket, it keeps the rule
list, the User's choice, the models and the results under the ticket's
`docs/formal-verification/`, as its
[ticket files](../../.agents/skills/formal-verification/references/ticket-files.md) describe.

Check the criterion against the implementation too. A matching fingerprint
only describes the recorded result. A stale snapshot can coexist with a
new successful run. If a required check is unavailable, record the missing
proof and next step. Add a DoD item only for an action or answer the User
must supply. Do not make optional checks or unrelated drift new criteria.

## Runtime evidence when solving

During authorized solving, use [runtime verification](../../.agents/skills/runtime-verification/SKILL.md)
when a criterion depends on the target environment, measured effects
or reuse of earlier observations. Prefer an existing focused project
check that exposes the effect. Keep intake and status read-only with
respect to execution.

In the existing Validation section, name the AC, target, expected and
observed effect, evidence source or safe reproduction steps, freshness
and gaps. After a relevant change, measure the final behavior again.
For a failed or inconclusive required claim keep the ticket open and
name the next check. Use a DoD item only when the User must act.
No new folder, saved run or Registry is required.

## Automated ticket checks

Run the [read-only checker](../../.agents/skills/harness-check/SKILL.md)
from the repository root for each selected ticket. Replace `<path>` with
its folder or `ticket.md` under `docs-harness/tickets/active/` or
`docs-harness/tickets/completed/`, including a batch child.

```text
python -I .agents/skills/harness-check/scripts/harness_check.py --ticket "<path>"
```

Run it after intake, before handoff and after any authorized closure.
Before marking a ticket resolved, add `--check-resolution` to the same
command while the ticket still has its working status.

| When | Required items still open | Optional items still open |
| --- | --- | --- |
| Work in progress | Report their IDs and what they block | Report their IDs and defaults |
| Checking proposed resolution | Keep the ticket open | Apply and record the defaults at resolution |
| Already resolved or completed | Report inconsistent state | Report missing closeout records |

The checker reads the [ticket](../templates/ticket.md) and
[DoD](../templates/ticket-DoD.md) formats. Use `## Open` and `## Closed`
with one `### U<n> — title` per item, template fields and real dates.
When nothing is open, keep `Nothing awaiting the User.` on its own line.
Preserve closed history. A required item needs an answer, action or
explicit waiver. A recorded default requires no new User answer.

Keep decision dates and index links current. For attachments, list each
file or folder once in the [manifest table](../templates/ticket-docs-README.md).
A listed raw evidence folder covers its contents. The scoped check
includes the selected ticket's links and applicable shared manifest.
Run the full Harness check to inspect other tickets and shared routes.
Discovery includes nested tickets even when an older parent has its
own ticket record. It skips `docs/`, `decision/` and `.git/` subtrees.

Exit 0 means the checked records are consistent. Review any
`ticket-review` items, including unchecked criteria. Verify the actual
acceptance evidence and decisions yourself. Exit 1 lists inconsistencies.
Exit 2 means the check could not run. For either, address the relevant
gap within task authority and rerun. Without the checker, inspect the
same rules by hand and disclose the missing run. Each command leaves
status, files and closure authority unchanged.

## PRD report consistency

For [prd-research](../../.agents/skills/prd-research/SKILL.md), compare
reports after writing the DoD and whenever an answer changes. From the
repository root, pass the ticket folder or its `ticket.md`.

```text
python -I .agents/skills/harness-check/scripts/harness_check.py --prd "<ticket-folder>"
```

`--ticket`, `--check-resolution` with `--ticket` and the full check
include this comparison for tickets with research. The focused command
also works on a report folder's owning workspace without a ticket.
When both `ticket.md` and the DoD are absent, `prd-review` reports the
skipped DoD comparison. Preserve the unassigned workspace.

List both `docs/prd-research/<slug>-research.md` and its `.html` partner
in the ticket manifest. Keep one slug per source. Mark both rows
`superseded` to preserve an older pair outside the current comparison.
Question IDs belong to that pair. Two documents may both have `Q-01`.

If a child's open item cites a shared report in the batch's `docs/prd-research/`,
run `--prd` on the batch folder as well. The child check flags the
unverified mapping. Review which questions belong to each child against
the source. A matching batch report alone cannot settle a child's DoD.

Use stable AC and question IDs such as `AC-01-02` and `Q-01`. Start with
`AC` or `Q` followed by digits or alphanumeric parts separated by hyphens
or dots. Keep the original BA IDs and text. If necessary, add an explicit
report ID alongside the original.

| Entry | Markdown | HTML |
| --- | --- | --- |
| AC | Put `<a id="ac-01"></a>` before `#### AC-01 — title`. Put the original wording in a fenced block. | Use `<article id="ac-01" data-ac="AC-01">` with the same ID first in its heading and escaped wording in `<pre>`. |
| Question link on each affected AC | Use `[Q-01](#q-01)` followed by the status and question. | Use `<li><a href="#q-01">Q-01</a> · Pending: Who decides?</li>`. |
| Question | Put `<a id="q-01"></a>` before `### Q-01 — title`. Use one line each for `Status:` and `Question:`. Include `Answer:` when answered. | Use `<article id="q-01">` with the ID first in its heading. Put each labeled field in its own `<p>`. |

Use `Pending` or `Answered`. The checker also reads `Trạng thái`, `Câu hỏi`,
`Câu trả lời`, `Chờ trả lời` and `Đã trả lời`. Keep partial answers pending.
The links from ACs define the affected set. A question summary may show
only examples. For a shared question create **one** open DoD item. Include
the question and affected AC IDs in its title, such as
`### U3 — Q-01 AC-01 AC-02`. In `Source` cite the BA section and link
an affected AC in that pair. Preserve unrelated items and closed history.
Close the matching item when settled and update both reports.

`ticket-prd` checks the declared format, quoted text, question fields,
links and open items. An unreadable inventory needs review. Verify source
coverage, citations, ownership, decisions and the HTML display separately.
The checker does not read the original PDF or execute the HTML.

## Evidence and handoff

Read the ticket and applicable inventories/manifest before solving. Record
evidence after meaningful progress; do not report resolution from folder
creation. Missing tool access is distinct from failing acceptance criteria.

Settled decisions and User answers of active and completed tickets are compared with
the project's [kept business rules](../business-verification/README.md#drift) at each
harness check. Record each risk and
its proposed response together inline in ticket.md under the task's authority;
follow harness-constraints/0812-risk-proposal-suggestion-cross-link.md. A
proposal remains a suggestion until accepted by the relevant authority.

Before handoff verify requested ticket count/identity, each decision folder,
index, dated decision files and links, `ticket-DoD.md`, folder READMEs,
applicable artifacts,
acceptance
evidence, lifecycle, and the final diff. Report outcomes, checks, open
required and optional `ticket-DoD.md` items, defaults applied, and any unattempted proof. INDEX routes to stable ticket lifecycle
folders; ordinary ticket records do not receive Harness IDs.

[Harness Index](../INDEX.md)
