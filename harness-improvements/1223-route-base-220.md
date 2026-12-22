# Harness Improvement Resource

ID: #163_IMPROVE_HARNESS_1223
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Route Vault BASE 2.2.0
CREATED: 2026-12-23
STATUS: completed
REFERENCES:
- docs-harness/harness-routing/registry.yaml
- docs-harness/harness-routing/README.md

## Objective

Resolve BASE and its desktop-control skill at Vault revision 1c8248d.

## Purposes

- [x] Restore access to BASE 2.2.0 from BaleSBH while keeping source identity checks.

## Current State

BaleSBH root on main at cefca97 had only a modified harness-vault submodule.
The local Python resolver returned "README identity mismatch" for BASE.
The registry expected 2.1.0 and the Vault README identified 2.2.0.

## Proposed Improvement

Match the expected heading to the installed release. Keep exact matching.

## Scope

Only the BaleSBH registry and improvement records. Read nested repositories only.

## Progress

2026-12-23 — Reproduced the failure before changing the heading.

## Validation

Both target checks and the parent full check returned clean. A fresh read-only
agent read the registry, matched the README and resolved the session entries
and desktop-control skill inside Vault BASE at 1c8248d without clarification.
The existing dirty source status persisted. No desktop workflow ran.

## Risks

Another heading change could block routing. Verify the release and update the
parent registry when upgrading BASE.

## Decision and Result

Decision: keep. The new title restored both routes with unchanged identity checks.
