# Constraint Resource

ID: #144_CONSTRAINTS_1210
TAG: [CONSTRAINTS]
PRIORITY: [MEDIUM]
TITLE: Keep fresh-session replays cheap and state their cost and gaps first
CREATED: 2026-12-10
STATUS: proposed
REFERENCES:
- .agents/skills/improve-harness/SKILL.md
- .agents/skills/improve-harness/scripts/replay_arms.py
- harness-improvements/1210-move-memory-rules-into-harness.md

## Constraint

For an `improve-harness` fresh-session replay, use the cheapest bounded scenario that
exercises the change: no asset builds, a small model and few runs. Before the replay,
tell the User its estimated cost and what it leaves unverified.

## Applies To

Replays and test runs that start model sessions (`claude -p`, `agy`, subagents) for
Harness work in this repository, on every host.

## Rationale

The User's rule since 2026-11-16: the User is sensitive to time and usage, and had hit
the account's 5-hour usage limit twice that day; asked whether a replay meant building
the assets again, the User accepted two cheap scenarios and their coverage gap.

## Enforcement

1. Default: `replay_arms.py` with Haiku, 2 runs per arm and its per-run
   `--max-budget-usd` cap; reuse existing copies and fixtures; build no assets.
2. State the estimate (in USD or tokens) and the unverified branches in the message
   before the run.
3. A request to do an improvement covers its bounded replay at the stated estimate. A
   larger replay (asset builds, a larger model, many runs) waits for the User's yes.
4. When a replay is not run, keep the record `active` with the pending case, and do not
   re-offer a replay the User passed over.

## Validation

- Each replay result in a record states its model, run count and total cost.
- No replay builds assets or uses a larger model without the User's yes.
