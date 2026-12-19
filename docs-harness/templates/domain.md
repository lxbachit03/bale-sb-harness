# Domain Knowledge Resource

This is a template, not a domain fact.
New observed knowledge keeps `TAG: [UNCERTAIN]` with creation kind
`DOMAIN_UNCERTAIN`; a resource recorded by domain-audit for scope the User
explicitly confirmed uses `TAG: [CONFIRMED]` with creation kind
`DOMAIN_CONFIRMED`.

List one source per reference. Use repository-relative paths, quoted
paths in backticks, local Markdown links or full resource IDs. Include
the source file for each symbol.

ID: #<next-sequence>_<creation-kind>_<MMDD>
TAG: [DOMAIN]
TAG: [UNCERTAIN]
PRIORITY: [<CRITIAL|MEDIUM|NORMAL>]
TITLE: <title>
CREATED: <YYYY-MM-DD>
STATUS: active
REFERENCES:
- <source-path-or-resource-id>

## Domain Statement

<Source-backed claims; distinguish observed behavior from accepted policy.>

## Evidence/Authority

<For each claim: path and line range or symbol/revision, ticket section, or
recorded User decision. Include dependency links used for impact selection.>

## Freshness

Last validated: <YYYY-MM-DD>
Validation scope: <initial capture or affected claims and changed paths>
Freshness: <CURRENT|STALE>
Validation result: <what was checked and observed>
Changed sources: <None or paths/symbols that triggered review>

<Use active with CURRENT after recording the validation scope and result.
Use needs-review with STALE and name the unresolved claim in Validation result.
Keep the original ID, creation date and User-confirmed statements.>

## Confidence

<Why this remains uncertain, or the explicit User confirmation and date.
Confirmation preserves the ID, including its creation-kind component.>

## Q&A Evidence

<Date, scope, answer/decision, state, and source; None when inapplicable.>

## Open Questions

<Contradictions, unknowns, and the next verification/decision; or None.>
