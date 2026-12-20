# Harness Improvement Resource

ID: #149_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: SDH course and chapter glossaries
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- .agents/skills/lesson-path/SKILL.md
- .claude/skills/lesson-path/SKILL.md

## Objective

Define glossary outputs for SDH course and chapter authoring.

## Purposes

- [x] Let learners look up a term within a chapter or across a course.

## Current State

On main at c2a9f3e and SDH main at 9f05c0b the four skill files had clean
scoped diffs. They explained terms at first use but required no glossary.

## Proposed Improvement

Keep one entry per meaning at the course root and explain each term locally
where taught, including nested chapters.

## Scope

Shared and SDH lesson-path instructions on both hosts. Preserve existing
course files and unrelated pending edits in the improvement index.

## Progress

2026-12-20. Checked the existing course table format and nested chapter layout.

## Validation

Reviewed the output instructions for a nested chapter, a grouping chapter
and a single-chapter update. Compared host copies by SHA-256 and checked
scoped diffs for whitespace. The guarded session check stopped at a path
boundary. No course generation or independent agent replay was performed.

## Risks

Partial updates can lose sibling terms. Check coverage across the course.

## Decision and Result

Keep. Both entry points now require local explanations and a deduplicated
course table. Verify actual coverage when next authoring an SDH chapter.
