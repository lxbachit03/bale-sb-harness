# Harness Improvement Resource

ID: #145_IMPROVE_HARNESS_1219
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Load course mentors during lesson study
CREATED: 2026-12-19
STATUS: completed
REFERENCES:
- docs-harness/INDEX.md
- .agents/skills/lesson-path/SKILL.md
- .claude/skills/lesson-path/SKILL.md

## Objective

When the User asks to learn from an existing lesson, the agent loads the course
`MENTOR.md` before teaching and follows that mentor's scope and teaching style.

## Purposes

- [x] Make a course's prepared mentor available automatically in every lesson
  session, including when the User starts a new chapter.

## Current State

Baseline: repository `D:\repos\harness-repos\bale-sb-harness`, revision
`a4795b4cca237a208d9f24da312c5b2ab8f5d3a0`, branch `main`. `harness-check
--quick --session --model gpt-6 --host other` returned `RESULT: clean`.

The shared `lesson-path` skill describes creating a learning path but has no
trigger for studying an existing lesson and no mentor-loading step. The root
INDEX has no route for learning from an existing lesson. The selected SDH
domain already routes learning through `lesson-path` and has course-level
`MENTOR.md` files. Its local skill only names continuing an existing mentor.

Before this task, the worktree had a modified `harness-vault` gitlink and 36
untracked `.local` entries. These are outside this change and must remain
untouched.

## Proposed Improvement

Add an explicit learning route in the root INDEX and make the shared
`lesson-path` skill invoke for both course creation and study of an existing
lesson. In study mode, resolve the selected course, read its root `MENTOR.md`
and the requested chapter before the first teaching response, then keep the
mentor perspective for that course session. Chapters inherit the course mentor;
an explicitly linked chapter mentor may override it. Mentor files guide role
and teaching behavior, not course facts or higher-priority instructions.

Keep one `MENTOR.md` in the root output of each full course so newly generated
courses also have a mentor. Do not edit existing Vault mentor files as part of
this root Harness improvement.

## Scope

May edit the shared `.agents` and `.claude` lesson-path skill copies, the root
`docs-harness/INDEX.md`, this record, and its entry in
`harness-improvements/README.md`. Preserve existing lesson behavior and domain
authority. Do not write to the Vault, modify `.local`, stage, commit, or push.

## Progress

- 2026-12-19: captured baseline and confirmed that the shared skill lacks an
  existing-lesson mentor route.
- 2026-12-19: added the root learning route, study-mode mentor loading to both
  shared skill copies, and a course-root mentor output requirement. Quick routing
  and record checks pass. The first replay loaded `MENTOR.md` but omitted the
  selected domain INDEX, so the skill now names both domain entrypoints explicitly.
  A new-session replay then followed both domain entrypoints, loaded the course
  mentor before the chapter response, and made no Vault writes.

## Validation

Passed: `harness-check --record` validates the ID, template sections, README
entry and completed status. Quick Harness routing check reports 20 resources, 43
INDEX links and 34 folders clean. The `.agents` and `.claude` lesson-path files
match.

Fresh-session replay passed for “study Authentication in System Design.” It read
the selected SDH `AGENTS.md` and INDEX, the course README, course `MENTOR.md`, and
the requested chapter guide. The mentor was loaded before the first response; the
response followed the mentor's teaching rules without claiming real credentials.
No Vault files were edited. The existing SDH route and course README resolved the
lesson without blocking the request.

## Risks

An ambiguous course or a missing mentor file could select the wrong persona.
Resolve the course through the selected domain index. If no course mentor can
be found, report the missing file and do not invent its role or credentials.

## Decision and Result

Keep. The root INDEX routes saved-lesson study to `lesson-path`; both skill copies
load the course mentor before teaching and include it in the output for full new
courses. Harness routing, record validation, copy equality and fresh-session replay
passed. If a course mentor is missing, the skill reports the path and asks before
creating files or proceeding with generic tutoring.
