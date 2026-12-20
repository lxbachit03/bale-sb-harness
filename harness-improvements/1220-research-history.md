# Harness Improvement Resource

ID: #162_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Preserve research history for independent review
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- docs-harness/harness-routing/README.md

## Objective

Route Deep Research and R&D results to BASE research-history with model attribution.

## Purposes

- [x] Let another model or Claude Code assess evidence and method without the original chat.

## Current State

. main f5fb61a, clean quick check and worktree. The User requested durable results.
BaleSBH restricted output to chat. BASE selected a researcher but lacked a run index.

## Proposed Improvement

Use one Markdown archive with links to evidence and separate reviews. Retire if the User replaces the archive.

## Scope

docs-harness/harness-routing/README.md and its consumers. No changes to external checkouts or model defaults.

## Progress

2026-12-20 Captured both registry baselines and the existing Visual Explainer benchmark.

## Validation

Both full checks and diff checks passed. Mirrors match. Checked local links, three CSV totals and 14 source ranges at 916b212.
BASE registry stayed current across six checks with zero changes. Parent registry absent before and after. No formal claim for history.
Fresh scenario criteria: attribute a new run, contain routed R&D notes, preserve original on read-only review.
Findings: rules 1 (missing history destination), navigation 0, checks 0, always-loaded text 0, tool economy 0, no-ops 0, information access 0, memory location 0.

## Risks

Protect private data by redacting sources and enforcing explicit read-only requests.

## Decision and Result

Decision: keep. A fresh read-only worker retrieved BASE and selected research-history for the Codex study, a dated subfolder for routed R&D and chat for Claude review. No repeat questions or writes. Attribution verified on the archived study. Simulation did not run Claude Code, delegate Claude searches or generate new research.
