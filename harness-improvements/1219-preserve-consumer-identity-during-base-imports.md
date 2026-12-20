# Harness Improvement Resource

ID: #146_IMPROVE_HARNESS_1219
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Preserve consumer identity during Base imports
CREATED: 2026-12-19
STATUS: active
REFERENCES:
- AGENTS.md
- docs-harness/harness-handoff.md
- docs-harness/templates/README.md

## Objective

When Base Harness content is imported into an existing domain Harness, its
purpose, boundaries, routing and BALE contract remain specific to that domain.

## Purposes

- [x] Prevent broad shared-Harness imports from erasing the distinct purpose and
  operating contract of existing consumer Harnesses.

## Current State

Baseline: `b764fca` on `main`; `harness-check --quick --session --model gpt-6
--host other` returned `RESULT: clean`. The current-session retrospective
handoff records the evidence and user correction: each Harness must retain its
own meaning rather than become a Base clone. The four imports first replaced
identity surfaces; a later repair restored each repository's `AGENTS.md`,
`README.md`, `docs-harness/INDEX.md` and `docs-harness/BALE.json`.

## Proposed Improvement

Add a compact root `AGENTS.md` rule requiring agents to read and preserve those
identity surfaces before a Base import, then verify them after merging shared
content. User-directed replacement remains possible when its new identity is
clear.

## Scope

May edit root `AGENTS.md`, this record and its index entry. Do not change domain
Harnesses, Vault content, or unrelated current-session work.

## Progress

- 2026-12-19: created the record from the retrospective evidence and added the
  import identity rule to root `AGENTS.md`.
- 2026-12-19: a fresh worker confirmed all four domain identity surfaces are
  present and distinct; replay was instruction inspection, not an import run.

## Validation

Baseline `harness-check --quick --session --model gpt-6 --host other` returned
`RESULT: clean`; `--record` passes. A fresh worker inspected the new rule and
confirmed that it names the target identity surfaces and the before/after
verification. This was not an end-to-end import simulation. Full Harness check
still reports repository-wide pre-existing link and skill-mirror drift; the
changed files introduce no new links. No production-effectiveness claim is made.

## Risks

The rule may preserve obsolete domain identity when the User intends a redesign.
The instruction permits replacement when the User explicitly directs it and the
new identity is clear.

## Decision and Result

Keep pending end-to-end replay. Next case: in a fresh agent session, simulate a
Base import into a domain Harness and verify it reads identity surfaces before
merge and preserves them afterward; owner: this Harness improvement.
