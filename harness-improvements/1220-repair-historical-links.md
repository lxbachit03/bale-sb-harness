# Harness Improvement Resource

ID: #153_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Repair historical links
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- harness-improvements/1220-repair-vault-links.md
- docs-harness/templates/README.md

## Objective

Resolve the final 53 coordinator link failures without changing historical conclusions.

## Purposes

- [x] Preserve access to the original supporting sources from research and completed records.

## Current State

BaleSBH main 8e45d60 with P1 and P2 edits. Full check exited 1 with 42
R&D and 11 completed-record links unresolved. The original paths and
Vietnamese heading exist in Base Harness at f7d02329.

## Proposed Improvement

Pin each citation to its verified upstream revision. Revisit only if the
archive moves or a more accurate source is identified.

## Scope

Link destinations in 27 parent Markdown files. Preserve labels, checkers,
historical content, Vault and previous edits. No formal claims changed.

## Progress

2026-12-20: Matched all reported paths against Base Git objects before editing.

## Validation

Require a clean coordinator check, unchanged text outside the 53 destinations
and a fresh replay tracing a research heading and a completed plan citation.

## Risks

GitHub access depends on repository permissions. The pinned commit and
paths allow local verification in an authorized Base checkout.

## Decision and Result

Decision: keep. All 27 unique destinations were verified in the local Base
checkout. A fresh replay confirmed the README heading at line 76 and #046
in the completed plan citation. Comparison with HEAD found only the 53
intended destination replacements in those files. Full check and git diff
--check passed. GitHub access was not tested.
