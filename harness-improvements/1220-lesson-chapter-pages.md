# Harness Improvement Resource

ID: #150_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Require interactive pages for independent chapters
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- .agents/skills/lesson-path/SKILL.md
- .claude/skills/lesson-path/SKILL.md

## Objective

Give each independently taught chapter a local data file and interactive page.

## Purposes

- [x] Let learners start any chapter directly from its guide.
- [x] Detect older chapters missed during course updates.

## Current State

On main, BaleSBH 2e03e37 and SDH 1dd1a55, both skill pairs had clean
scoped diffs. The in-progress course had 37 pairs across 51 chapters.
Starting from existing JSON files would miss 14 chapters entirely.

## Proposed Improvement

Inventory chapter guides first and verify pairs against that inventory.

## Scope

The shared and SDH skills on both hosts. Course content stays in SDH.

## Progress

2026-12-20. Captured baseline before integrating chapter pages.

## Validation

The same inventory now has 51/51 chapter pairs. All 51 pages and the
separate overview matched temporary rebuilds. All 930 relative Markdown
links resolved. The ten group indexes remained navigation only. The builder
left 240 URL citation occurrences unchecked across the 14 added pages.
No browser interaction test or independent skill replay was performed.

## Risks

A folder can both teach and contain children. Classify by its own material.

## Decision and Result

Keep. The skill defines a manual inventory and a rebuild check. The
single-page builder alone cannot detect an absent chapter.
