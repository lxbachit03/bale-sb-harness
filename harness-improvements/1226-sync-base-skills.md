# Harness Improvement Resource

ID: #165_IMPROVE_HARNESS_1226
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Merge Vault BASE skills into BaleSBH
CREATED: 2026-12-26
STATUS: completed
REFERENCES:
- docs-harness/harness-routing/README.md
- .agents/skills/harness-check/SKILL.md
- .agents/skills/lesson-path/SKILL.md

## Objective

Bring 26 missing skills and 16 shared updates from Vault BASE into both BaleSBH skill trees.

## Purposes

- [x] Make the shared skills available locally on both hosts while preserving BaleSBH behavior.

## Current State

BaleSBH main e26b94f, clean. The submodule update to BASE 25ade21 left
42 local skills per host. Of 66 source skills, 24 match, 16 differ and 26
are absent. Only BaleSBH has bale-review and harness-router. The local
formal registry is absent, so the baseline is inconclusive with no check IDs.

## Proposed Improvement

Merge the shared changes at the skill owners. Preserve local routing, authority,
privacy and offline rendering. Revisit overrides when BASE serves those needs.

## Scope

Local skill mirrors, setup exclusions, required guide links and this record. Read Vault BASE only.
No package installation, host configuration or changes to source repositories.

## Progress

2026-12-26. Compared both trees and reviewed local changes since a4795b4.

Merged the checker and retrospective against their imported ancestors.
Kept direct desktop control, cross-Harness routing and Vault template exclusions,
current-session retrospectives, the lesson mentor, Teach and offline kit.
Kept research routed to BASE by default. Local R&D trials require permission.
Kept local model execution disabled by default and omitted remote font links.
Linked runtime verification and repaired 38 navigation gaps and five broken links.
Count skill entry files separately from setup assets. The router recognizes the
setup-only Motion Studio distribution. Git excludes its private install and zip
files plus Visual Explainer npm dependencies. No installer ran.

## Validation

The two trees have 68 skills and 1,439 files each, identical byte for byte.
All 1,436 paths from the source tree and all prior local paths are present.
The full check and five-source deep check passed. Both host read lists preserve
mandatory startup files. Anatomy resolves locally and in BASE. The Visual
Explainer lesson built in scratch with six Level 1 and five Level 2 questions
and no remote font links. The build did not validate its 23 citations.
Reviewed the local #074 role wording and #075 provenance link against BASE.
Bound the Z3 fixture to the local texts. Both model loaders validated four
sources and three actions. No solver ran. The optional Registry was absent
before and after, so no formal verdict is available. No live apps, package
installs, end-to-end video or full skill execution suite were exercised.

A fresh read-only replay selected Lesson Path with the local Visual Explainer,
BASE research with a model prompt, direct desktop CLI, ticketless retro and
runtime replay by ID. It correctly stopped before unrequested execution.
The reviewer incorrectly reported the saved lesson HTML missing. Direct
inspection and Git confirmed the tracked 103,245-byte file. Teach step 4
calls for one diagnostic without a recap. No file repair was needed.

## Risks

A bulk overwrite could drop local policy. Compare the customized paths and
exercise both the source lookup and the lesson renderer.

## Decision and Result

Decision: keep. Both mirrors expose 66 BASE skills plus bale-review and
harness-router. Only the Motion Studio setup ships. No source checkout changed.
