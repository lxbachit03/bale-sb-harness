# Harness Improvement Resource

ID: #160_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Default research to Vault BASE
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- docs-harness/harness-routing/README.md

## Objective

Route research without a named source through the full Vault BASE workflow.

## Purposes

- [x] Let the User ask for repository or topic research without naming a Harness.

## Current State

bale-sb-harness main 7f443c8, clean. Quick check clean. No registered formal claims. Local equivalents previously took priority.
Navigation 1. Capability, always-loaded text, tool economy, no-ops, information access and memory 0.

- `.agents/skills/rnd/SKILL.md:3` — "Use when the User asks to research, evaluate or vet a GitHub repo, skill, plugin or tool before adopting it, or asks whether one suits the Harness." — prioritize BASE for research.

## Proposed Improvement

A research default before local preference should resolve "Research this repo".
BASE/rnd is limited to adoption. Keep general analysis on the full workflow.

## Scope

Parent routing and local skill entry points only. All sources read-only.

## Progress

2026-12-20 User confirmed default. Resolver found BASE and rnd at d887f75.

## Validation

Replay unnamed research, adoption, explicit override and ordinary maintenance.
Expect BASE, BASE with rnd, named source and local handling respectively.

Fresh read-only replay retrieved the guide and selected BASE for repository
study and deep vector database research, BASE/rnd for plugin adoption, SDH
for an explicit override and local handling for a typo. All five routes matched
without repeated questions or routing mistakes. Findings returned in chat.
Resolver, BASE/rnd target, findings, full check and diff check passed.
This simulation did not execute research or test the quality of its results.

## Risks

Avoid triggering on incidental lookups. Retire the exception if the User changes the default.

## Decision and Result

Decision: keep. The routing guide and mirrored skill entries now prioritize Vault BASE.
