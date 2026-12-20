# Harness Improvement Resource

ID: #147_IMPROVE_HARNESS_1219
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Retro the current session without a ticket
CREATED: 2026-12-19
STATUS: active
REFERENCES:
- .agents/skills/harness-retro/SKILL.md
- .claude/skills/harness-retro/SKILL.md
- docs-harness/harness-handoff.md

## Objective

When the User asks for a retrospective of the current session without naming a
ticket, `harness-retro` proceeds using the current conversation and writes the
no-ticket handoff without asking for a ticket.

## Purposes

- [x] Let a clearly scoped current-session retrospective proceed directly while
  preserving clarification for ambiguous or different-session requests.

## Current State

Baseline: `b764fca` on `main`; the routing session check returned `RESULT:
clean`. `.agents/skills/harness-retro/SKILL.md` required asking which ticket
when none was named, while its Handoff section already supported
`docs-harness/harness-handoff.md` for a no-ticket run. In this conversation the
User redirected the ticket question by explicitly requesting a retrospective
of the current work.

## Proposed Improvement

Update both Codex and Claude copies of `harness-retro` so a clearly identified
current-session request is sufficient evidence. Retain clarification when the
session or scope is unclear or a named ticket's session cannot be found.

## Scope

May edit the two `harness-retro` skill copies, this record and its index entry.
Do not alter other retrospective skills, Vault content, or unrelated worktree
changes.

## Progress

- 2026-12-19: recorded the gap and updated both host copies and the handoff
  destination rule.
- 2026-12-19: fresh worker confirmed the current-session, no-ticket and
  clarification branches by inspecting the instructions; no end-to-end task
  replay was performed.

## Validation

Baseline `harness-check --quick --session --model gpt-6 --host other` returned
`RESULT: clean`; both `--record` checks pass and the Codex/Claude skill copies
match byte for byte. A fresh worker confirmed that the instructions route an
explicit current-session/no-ticket request to `docs-harness/harness-handoff.md`
and retain clarification for ambiguity or another session. This was instruction
inspection, not an end-to-end request replay. Full Harness check still reports
repository-wide pre-existing link and skill-mirror drift; no new broken link is
introduced by these edits.

## Risks

An unclear reference to “this” could be mistaken for the current session. The
rule limits automatic continuation to explicit current-session or current-task
requests.

## Decision and Result

Keep pending end-to-end replay. Next cases: process a current-session request
without a ticket, then an ambiguous/different-session request; owner: this
Harness improvement.
