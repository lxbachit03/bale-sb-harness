# Domain Knowledge

> Archived guidance. The domain-audit skill and --domain command are retired. Use [business verification](../business-verification/README.md) for current checks. Preserve existing domain notes until the User decides their disposition.


Use this guide for domain records in the selected repository. For Vault work,
select the owning Harness through the [BaleSBH entry point](../../README.md#start-here).
Keep private claims in that Harness.

## Capture and layout

Capture a domain when the User requests onboarding of a named flow, domain
addition, ticket work that discovers domain behavior, or Q&A explicitly marked
as domain discovery. Ordinary Q&A stays in the answer. A capture request
includes the bounded domain and INDEX edits; it does not confirm business
policy. domain-audit is the exception: it records the scope the User
explicitly confirmed, typically after onboarding, as [CONFIRMED].

Use docs-harness/templates/domain.md for the canonical
docs-harness/domain/<MMDD>-<lowercase-kebab-case-name>/README.md.
Optional data-flows/ and schemas/ support that README. Use the identity rules
in docs-harness/templates/README.md. Keep source artifacts in their ticket/onboarding
workspace and link them instead of copying transcripts.

Before creating the resource, establish one non-colliding scope and a concrete
source for every claim: repository path and line range, stable symbol with
revision, ticket/section, or recorded Q&A decision. Record contradictions and
questions; corroborate independent sources when practical.

New observed knowledge starts with separate TAG: [DOMAIN] and TAG: [UNCERTAIN]
lines. Only explicit User confirmation makes it [CONFIRMED]. Keep observed
implementation facts separate from accepted policy. Confirmation changes the
current tags, not the immutable ID or creation date.

## Schema and flow detail

Relevant read-only schema/field tracing is part of an authorized investigation;
it does not need a second permission solely because it follows assignments,
transformations, serialization, WHERE/JOIN/filter conditions, or consumers.
Follow only the named flow/schema and its necessary dependencies. Reading is
not authority to query live data, expose secrets, or mutate an external system.

Persist a schema summary only within authorized documentation/domain capture.
Use docs-harness/templates/domain-entity.md, populating applicable sections with evidence;
omit unrelated detailed sections or mark unverified claims explicitly. A
separate exhaustive schema audit needs an explicitly requested broader scope.
Use the service-flow template when E2E artifacts help explain the domain.

## Freshness after changes

Runtime logic, persistence, contract, or data-flow changes trigger an impact
check. First compare changed paths and symbols with domain REFERENCES and
evidence/dependency links. Read metadata/references before full domain bodies.
Include uncertain overlaps; clearly unrelated domains need no revalidation.

For each affected domain, recheck the affected claims and their dependent
claims. Check the whole resource only when the dependency boundary is unclear.
Record the changed sources, inspected scope, date, and result:

- Claims still hold: update citations as needed and record Freshness: CURRENT.
- A claim is contradicted or cannot be checked: record STATUS: needs-review and
  Freshness: STALE with the exact unresolved claim.
- Directly evidenced UNCERTAIN content may be updated within task authority.
  Preserve CONFIRMED statements until the User authorizes a changed policy;
  freshness metadata may flag them for review.

A source edit or line-number shift alone does not prove a domain claim false.
Resolve the current symbol/range and check meaning. Documentation-only edits
with no domain-contract effect do not trigger revalidation.

Pause only an action whose correctness depends on an unresolved claim.
Continue independent authorized work and propose the next verification or
User decision. A read-only request reports stale state inline and leaves files
unchanged. For an authorized code change, related freshness metadata and
routing maintenance are included in the task.

## Check metadata and change impact

Run the read-only [Harness checker](../../.agents/skills/harness-check/SKILL.md)
from the repository root before relying on a domain after a change.
Run it again after recording a validation result.

```sh
python -I .agents/skills/harness-check/scripts/harness_check.py --domain
```

The full Harness check includes domain metadata and recorded freshness.
In a Git checkout it also checks local changes when there are domain
records. The quick session check skips this work.

| With `--domain` | Paths to compare |
| --- | --- |
| No other option | Staged, unstaged and untracked files visible to Git. A rename includes the old and new paths. |
| `--since REV` | Also include differences from that commit to HEAD. Choose the revision that covers the claims under review. |
| `--changed src/Price.cs "src/Order rules.cs"` | Use only the supplied repository-relative paths. Include both names of a rename. Use this for ignored files or a copy without Git. |

To check a separate export from the base repository, give `--root` the
export folder. Supply changed paths relative to that folder.

```sh
python -I .agents/skills/harness-check/scripts/harness_check.py --domain --root "../consumer-export" --changed src/Price.cs
```

### Declare dependencies

List concrete sources in `REFERENCES` and cite the claim in
`## Evidence/Authority`. The checker also reads `## Dependencies` when
present and Markdown under the same domain's `schemas/` and `data-flows/`.

- Use one repository-relative path per reference, such as
  `src/Price.cs:40-56`. Use backticks in prose or for paths with spaces.
  A directory such as `src/Billing/` covers its descendants.
- A Markdown link resolves from the document that contains it. A
  backticked repository path can include a line range, `#L40` or
  `::Calculate`. Include the file path even when citing a symbol.
- To depend on another domain, cite its full immutable ID or link
  its canonical README. If Checkout depends on Pricing, a change to a
  Pricing source selects both. A change to Checkout alone does not
  select Pricing.

### Interpret the result

| Row | Action |
| --- | --- |
| `domain-metadata` | Check layout, creation ID and date, both classifications, unique fields, references and core sections. Legacy combined tags remain readable. Promotion changes the confirmation tag in place. |
| `domain-freshness` | Read the recorded validation date, scope, result and changed sources. Use `active` with `CURRENT`. Use `needs-review` with `STALE` and identify the unresolved claim in the result. A recorded stale claim remains visible until reviewed. |
| `domain-impact` | Inspect each listed path or dependency. The list includes dependents of unresolved freshness. Recheck the affected claims under [Freshness after changes](#freshness-after-changes). |
| `domain-review` | Resolve unavailable sources, unknown IDs or gaps in automatic comparison. Supply an explicit path list when Git is unavailable. |

Exit 0 allows review candidates. Exit 1 reports inconsistent records or
recorded stale knowledge. Exit 2 means a requested check could not run.
Use the full check for global ID uniqueness, INDEX routes and links.
The command never changes a record or grants confirmation.

The comparison works at file and directory level. It cannot infer the
meaning of a changed symbol, discover undeclared dependencies or decide
whether a User confirmed a policy. Check those separately. A clean Git
working tree alone says nothing about changes since earlier validation.

[Harness index](../INDEX.md)
