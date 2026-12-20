# Harness Improvement Resource

ID: #152_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Repair Vault Harness links
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- docs-harness/INDEX.md
- harness-improvements/1220-repair-agent-links-and-mirrors.md

## Objective

Clear all 193 Vault link failures in the coordinator full check.

## Purposes

- [x] Preserve each Harness's local routes and distinguish historical sources from current guidance.

## Current State

BaleSBH main at 8e45d60 with P1 edits, Vault 6e54f06 clean. Of 246
link failures, 193 affected nested Harnesses. Standalone checks also
reported unrelated mirror differences in SDH (21) and SFH (5).

## Proposed Improvement

Restore missing local guides, point historical citations to verified revisions
and show template examples as literal Markdown until instantiated.

## Scope

Four nested Harnesses and this coordinator record. Preserve contracts,
private material, checkers and existing P1 edits. No registered claim identified.

## Progress

2026-12-20: Inspected each entry point and confirmed the baseline.

Restored missing guides and updated the affected routing tables. Verified
nine shared Base targets at f7d02329 and four SFH historical paths locally.
Kept optional requirements conditional and the SFH knowledge base historical.
Added the missing SFH improvement history index.

## Validation

Run four local checks and the coordinator full check. Replay local route
discovery for SFH historical sources and the ticket manifest template.
Expect a verifiable historical path and working links in a rendered example.

All four disposable manifest examples resolved the artifact and ticket paths.
All four repositories passed local link checks and diff whitespace checks.
LAH and SBH passed full checks. SDH and SFH retained only the baseline
mirror differences. Review host applicability before copying those skills.
Coordinator full check retained 42 R&D and 11 completed-history failures,
all pre-existing. No remote reviewer, solver or raw comparison ran.

## Risks

Historical records can mislead current decisions. Identify the owning
revision and require current evidence before relying on historical material.

## Decision and Result

Decision: keep. A fresh SFH replay independently located the historical
source and verified the prior tree via git cat-file. It identified the
manifest template, relative paths and ownership fields. The sample scaffold
lacks a ticket.md, so use instantiated tickets for lifecycle validation.
