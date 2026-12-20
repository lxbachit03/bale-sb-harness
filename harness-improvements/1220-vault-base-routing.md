# Harness Improvement Resource

ID: #158_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Route BASE through the Vault
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- docs-harness/harness-routing/registry.yaml
- docs-harness/harness-routing/README.md

## Objective

Resolve BASE and its skills from the new Vault submodule.

## Purposes

- [x] Keep all five sources in one discovery directory and avoid sibling copies.

## Current State

At 147cbb1 on main with existing desktop edits, BASE pointed outside the Vault.
The staged Vault entry at c5ce828 has a versioned README heading.
Formal baseline INCONCLUSIVE, no registry.json or registered verdicts.

## Proposed Improvement

Use the actual heading and path and remove the parent search root.

## Scope

BaleSBH routing and this record only. Preserve Vault staging and source checkouts.

## Progress

2026-12-20: Verified the new source title and the resolver's exact comparison.
Updated the shared registry and missing-source guidance.

## Validation

Replay BASE and BASE/desktop-control from a fresh session. Require both to
resolve under the Vault at c5ce828 with no sibling fallback. Check discovery
and run the full parent check.

Both direct lookups returned the clean Vault checkout. Discovery listed
only the five Vault sources. Deep check passed. The full check reported
three unresolved template links in BASE/docs-harness/templates/ticket-docs-README.md
at lines 11 and 23. The parent skip list is root-relative. Leave the source
and checker unchanged. Formal comparison remained INCONCLUSIVE.

## Risks

Recheck the registered title when upgrading BASE. Publish the Vault entry
and update the parent pointer before relying on this route on another machine.

## Decision and Result

Keep. A fresh Codex session independently confirmed both routes at c5ce828
and the missing-submodule rule. The separate template findings remain open.
