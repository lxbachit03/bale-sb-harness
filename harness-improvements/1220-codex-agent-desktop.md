# Harness Improvement Resource

ID: #157_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Direct agent-desktop CLI on Codex
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- docs-harness/DESKTOP-CONTROL.md
- docs-harness/harness-routing/README.md

## Objective

Run agent-desktop directly from Codex on Windows for local and routed tasks.

## Purposes

- [x] Preserve the requested desktop tool and prevent computer-use substitution.

## Current State

Clean main at 147cbb1. The missing Codex row led to an embedded browser for
a Wikipedia request. Direct CLI 1.3.1 subsequently verified Wikipedia in Brave.
Formal baseline INCONCLUSIVE, missing registry.json, no check IDs or verdicts.

## Proposed Improvement

Give the desktop guide one Codex rule and route source gaps to it.

## Scope

BaleSBH guidance and skill mirrors only. Leave external repositories unchanged.

## Progress

2026-12-20: Captured both outcomes and the requested tool boundary.
Updated the desktop guide, routing guide and both skill mirrors.

## Validation

Fresh simulated Wikipedia request locally and via BASE must select direct CLI,
verify the browser window, keep it open and stop on missing CLI or refusal.

Fresh Codex worker retrieved both guides and selected direct PowerShell CLI
in both cases. It specified window and address verification, preserved the
visible result and stopped on both failure cases without fallback. No live UI
rerun. CLI version 1.3.1 and platform guide responded. BASE/desktop-control
target check and full harness-check passed. Formal comparison remained
INCONCLUSIVE because the registry is absent.

## Risks

Revisit the local override if source guidance and host support converge.

## Decision and Result

Keep. Both simulated routes honored the tool choice. This is instruction
routing, with no enforcement outside BaleSBH.
