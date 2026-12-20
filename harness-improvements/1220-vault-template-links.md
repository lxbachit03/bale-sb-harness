# Harness Improvement Resource

ID: #159_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Skip Vault Harness templates in link scans
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- .agents/skills/harness-check/scripts/harness_check.py
- docs-harness/templates/README.md

## Objective

Apply the parent template exclusion to each Vault Harness during full link scans.

## Purposes

- [x] Avoid reporting example links as broken while checking real documents.

## Current State

Main at 147cbb1 with pending desktop and routing changes and staged Vault
registration. Full check failed on three placeholders in BASE's template
ticket-docs-README.md at lines 11 and 23. The skip list used root paths only.
Formal baseline INCONCLUSIVE, missing registry.json and no registered verdicts.

## Proposed Improvement

Prune only the docs-harness/templates subtree under each immediate Harness
in the Vault. Keep target validation and focused document checks unchanged.

## Scope

BaleSBH checker, its mirror and this record. No changes inside the Vault.

## Progress

2026-12-20: Reproduced all three findings before editing.
Updated both copies of the checker and its full-scan summary.

## Validation

Require a clean full scan and a fresh independent inspection of excluded
sources and retained real documents across all five Harnesses.

Full check passed with 17,755 links in 3,733 Markdown files and identical
skill mirrors. Inventory showed 27 excluded Markdown templates per source,
135 total. The scan retained 63 links containing /templates/ in their paths.
Formal comparison remained INCONCLUSIVE because the registry is absent.

## Risks

Review the path pattern if the Vault layout changes. Keep ordinary templates
directories elsewhere in scope.

## Decision and Result

Keep. A fresh session confirmed zero template sources and both root and
docs-harness README files retained in all five Harnesses.
