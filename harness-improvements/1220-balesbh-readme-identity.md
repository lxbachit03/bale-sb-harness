# Harness Improvement Resource

ID: #148_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Make BaleSBH root guidance accurate
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- README.md
- AGENTS.md
- docs-harness/INDEX.md
- docs-harness/harness-handoff.md

## Objective

Make the BaleSBH root README describe this repository's Second Brain role and
route readers only to current resources.

## Purposes

- [x] Distinguish BaleSBH from the imported Base Harness and direct domain work
  through the selected Vault Harness.

## Current State

Baseline: repository `D:/repos/harness-repos/bale-sb-harness`, branch `main`,
revision `5816e5a`. The root worktree had eight pre-existing unstaged or
untracked entries; this improvement preserves them. `.local/` was untracked.
The full root checker has no `.local/` exclusion and automatically read
Markdown link text there during its full scans. No private text is reproduced
here. The representative request was the User's request to assess and improve
the Second Brain Harness. `README.md:1` identifies the repository as “Base Harness
Repository”. The full structural check command
`python -I .agents/skills/harness-check/scripts/harness_check.py --json`
returned `status=drift`, exit 1, with 283 failing links among 13,319. Six of
those failures were in `README.md`. The focused session check returned
`RESULT: clean`. Both full root scans automatically read Markdown link text
under `.local/`, contrary to the later User boundary. No private text is
reproduced here; do not repeat a full root scan.

## Proposed Improvement

Replace the Base-specific landing text with a concise BaleSBH purpose, entry
route, Vault boundary, and current check commands. Remove the README's direct
links to deleted Base-only documentation. Keep personal note content in the
Vault and leave the User's existing uncommitted work untouched.

## Scope

May change root `README.md`, this record, and its entry in
`harness-improvements/README.md`. Do not change `.local/`, existing uncommitted
files, the Vault contents, or Git state beyond these file edits.

## Progress

- 2026-12-20: recorded the reproducible baseline before the README edit.
- 2026-12-20: replaced the Base-specific landing page with BaleSBH purpose,
  selected-domain routing, current checks and the Vault data boundary.

## Validation

The post-change full command returned `status=drift`, exit 1, with 278 failing
links among 13,314. The root README failures fell from 6 to 0. That full scan
also automatically read Markdown link text under `.local/`; do not rerun it.
The safe root checks are
`python -I .agents/skills/harness-check/scripts/harness_check.py --quick --session --model gpt-6`
and targeted assertions over named files or the isolated replay snapshot, which
has no `.local/`. The focused check returned `RESULT: clean`, the root README
links passed in the isolated snapshot, `--record` returned `RESULT: clean`,
and `git diff --check` passed. The existing `tests/routes.tsv` is a scenario
table, not an executable README test; no dedicated README regression test
exists. Fresh agents walked the before/after snapshots, but their prompts named
the exact destinations and pass criteria. The after-direct prompt also stated
that the INDEX had direct links to all four English notes. These were guided
walkthroughs, not independent discovery tests. The system-design route reached
the course in both versions: six route files before the mentor in the baseline,
three after (two before the course README). This prompted result does not prove
normal-use effectiveness.

## Risks

The root README could imply access to private Vault notes. Describe the Vault
boundary without quoting or exposing note content. Do not use the full root
link checker because its default scan reads Markdown link text under `.local/`.

## Decision and Result

Keep. The root README is correctly named and its links resolve in the
`.local/`-free snapshot. The earlier guided walkthroughs reached the course in
both versions and counted six versus three route files before the mentor; they
are not independent-discovery evidence. A later label-blind replay used two
verified snapshots from the same baseline with exactly seven route-facing
overlay differences. The baseline agent failed all three navigation scenarios;
the route-change agent passed all three, including finding the SDH System
Design course and mentor. Its task-local route to the mentor had three
README/INDEX files before `MENTOR.md`. The traces show a group README on the
reported routes for scenarios 2 and 3, but they do not support the rubric's
cumulative distinct-file counts before those targets. Agents could infer
snapshot identity from content, and traces were grouped by scenario. This small
replay supports improved discoverability in those scenarios; it does not
establish real-world or production effectiveness. Full manifest hashes,
snapshot paths, prompt, per-scenario
results and trace limits are recorded in the [SDH route replay log](../harness-vault/10%20-%20Harnesses/SDH/docs-harness/harness-improvements/general/2026-12-20-route-index-readmes.md).
