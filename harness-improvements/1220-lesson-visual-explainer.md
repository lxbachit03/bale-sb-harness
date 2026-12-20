# Harness Improvement Resource

ID: #161_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Combine Lesson Path with local Visual Explainer
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- .agents/skills/lesson-path/SKILL.md
- .agents/skills/visual-explainer/SKILL.md

## Objective

Use a local Visual Explainer copy when building or teaching lessons.

## Purposes

- [x] Make BASE's new skill available directly in Second Brain.
- [x] Keep visual instruction consistent across lesson creation and study.

## Current State

BaleSBH main f30095e clean. Vault BASE main a4979fc clean. No local Visual
Explainer or formal registry. Navigation and capability each 1, other categories 0.
Lesson builds previously used only the lesson template.

## Proposed Improvement

Integrate at the illustrated build step and route study through visual guidance.
Keep the legacy path for existing unillustrated pages. Revisit on upstream changes.

## Scope

BaleSBH only. Preserve mentor precedence, citations and answer reveal.

## Progress

2026-12-20 Copy the local HTML skill from the pinned Vault BASE checkout.

## Validation

Replay creating an illustrated chapter, studying an existing chapter and copying a
new BASE skill. Check local rendering, legacy output, links and mirrors.

Fresh read-only replay retrieved the local pair, chose the chapter builder,
kept study mentor-first and read-only, and identified the authorized BASE
copy workflow without repeated questions. No actual course or BASE edits.
Chrome offline at 390 and 1280 px with reduced motion showed six chart bars,
zero diagrams before reveal and all four kinds after reveal. Checked keyboard
flow, slider, pause, rewind, error drop, retry and restart on disposable data.
Both mirrors generated identical HTML. Legacy rebuild matched the tracked file.
No content audit of the 23 citations in the temporary fixture. No live grading.
All 45 skill paths copied. Only SKILL.md adapted. Findings and full check clean.

## Risks

Keep lesson data out of executable markup. Report missing Node or kit before writing.

## Decision and Result

Decision: keep. Local illustrated builds and read-only study routing verified.
