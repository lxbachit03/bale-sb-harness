# Resource Templates and Identity

This file owns template selection and resource identity. docs-harness/harness-constraints/0822-user-authority-operation-gate.md
owns task authority; workflow guides own behavior. Read the matching template
before creating a resource. Templates contain placeholders and are not domain truth.

## Catalog

- [plan.md](plan.md): canonical durable plan with metadata and result.
- [exec-plan.md](exec-plan.md): compatibility pointer; no separate plan contract.
- [harness-improvement.md](harness-improvement.md): experiment-specific sections
  for each improvement record; follow ../../harness-improvements/README.md for its lifecycle.
- [constraint.md](constraint.md): file/folder/task boundaries.
- [decision.md](decision.md): one dated, ticket-local solution decision.
- [domain.md](domain.md): canonical date-prefixed domain README.
- [domain-entity.md](domain-entity.md): relevant schema/field evidence.
- [activity-diagram.md](activity-diagram.md): cited flow diagrams.
- [risk.md](risk.md) and [proposal.md](proposal.md): inline risk and proposal
  scaffolding for an authorized ticket or plan.
- [ticket.md](ticket.md): every ticket's source, result, and evidence.
- [ticket-DoD.md](ticket-DoD.md): every ticket's questions and actions
  that wait on the User before it can be resolved.
- [apis.md](apis.md), [entities.md](entities.md): applicable ticket inventories.
- [ticket-docs-README.md](ticket-docs-README.md): manifest when artifacts exist.
- [folder-readme.md](folder-readme.md): short README for a folder whose rules,
  record or manifest live in another file.
- [{service-name}/README.md]({service-name}/README.md): E2E service-flow scaffold.
- [{ticket-number}-{single-ticket}/README.md]({ticket-number}-{single-ticket}/README.md)
  and [{sample-big-ticket}/README.md]({sample-big-ticket}/README.md): layout examples.

Follow ../tickets/README.md for optional ticket artifacts.

## Common metadata

Canonical classified resources use ID, TAG, PRIORITY, TITLE, CREATED, STATUS,
and REFERENCES before their first level-two heading. Use exactly one priority:
[CRITIAL], [MEDIUM], or [NORMAL]. The existing CRITIAL spelling is retained for
compatibility. Choose it from evidenced impact; do not fill an empty index.

Use one TAG line per classification: [IMPROVE_HARNESS], [CONSTRAINTS], or
[DOMAIN]. A domain resource also needs exactly one [CONFIRMED]/[UNCERTAIN]
line; an improvement record needs no domain confirmation state. Combined legacy
domain tags remain readable. A supporting plan with no applicable classification
may omit TAG; the folder supplies the route. Do not invent a product domain or
a new TAG solely to file a plan.

A canonical file is stored once and linked from every applicable classification
and lifecycle route. Improvement records are listed in
../../harness-improvements/README.md and completed plans, legacy improvement plans
included, in ../plans/completed/README.md; INDEX routes both lists. Templates, ordinary tickets, and child evidence artifacts
do not receive independent resource IDs. Ticket-local decision filenames follow
../tickets/README.md rather than the canonical resource naming rule below. A
schema may remain supporting evidence linked from its canonical domain; give it
an ID only when separately promoted.

## Immutable identity

Before creating a resource, discover real ID metadata across docs-harness/ and
harness-improvements/, excluding templates. Select the next global sequence,
max + 1, padded to at least three digits. Use #<sequence>_<creation-kind>_<MMDD>.
`python -I .agents/skills/harness-check/scripts/harness_check.py --next-id <KIND> --slug <meaning>`
applies this section: it prints the ID, CREATED and a free file name after
rechecking IDs. Without Python, apply it by hand.
Creation kind is the applicable classification (DOMAIN_UNCERTAIN or
DOMAIN_CONFIRMED for a domain); an unclassified supporting plan may use PLAN.
Creation kind records origin, not current classification.
A confirmation changes TAG and routing without changing the ID.

CREATED uses YYYY-MM-DD and MMDD uses the creation date in Asia/Bangkok.
Preserve creation date and ID after moves, promotion, and content updates.
Name ordinary resources <MMDD>-<lowercase-kebab-case-meaning>.md, without ID.
A domain uses <MMDD>-<name>/README.md instead.

Recheck IDs and target existence immediately before creation. Allocate IDs in
one sequence when coordinating writers, then check the merged result for
duplicate full IDs and reused numeric sequences. If another writer took an ID,
choose the next unused ID for the not-yet-created resource. Never reassign an
existing ID or overwrite a colliding file; resolve ambiguous collisions with
the User. This is collision detection, not a concurrent allocation lock.

## Routing and proof

INDEX links policy owners instead of repeating their contracts. After creating,
moving or reclassifying a resource, update the INDEX Folder Tree and its
classification and lifecycle routes in the same task; an improvement record or
completed plan goes in its folder list instead of an INDEX entry. Content-only
changes need no INDEX rewrite unless routing metadata changed.

Write each ID entry as ``- [title](path) — `#ID`, `PRIORITY: [X]` `` with the file's
current ID and priority. List a resource once per route; the same link in two
different routes is intentional. Ordinary tickets and supporting artifacts are
reached through their owner README.

Resolve relative links and duplicate IDs before completion. Before claiming
routing consistency, inspect the affected folder tree, route metadata, links, IDs,
domain state and final diff, and report the evidence and any unattempted proof.
Static checks do not confirm business facts.

After deleting, moving or renaming a file under `docs-harness/`, run
`harness_check.py` and fix or unlink every failing `links` item. When a repair
needs a new target, choose it from the link's label and the text around it; in the
reply that makes the edit, list every target chosen without such evidence.

Risk and proposed-response notes follow the canonical constraint and stay
together inline in the authorized ticket or plan. Keep accepted decisions
separate from unaccepted recommendations. Templates keep stable names and no
real IDs.

[Harness index](../INDEX.md)

Link each unnumbered shared guide from its owning README or INDEX and link back to that owner. Include disabled hooks in navigation.
