# Harness Improvement Resource

ID: #151_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Repair agent links and skill mirrors
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- docs-harness/INDEX.md
- .agents/skills/harness-check/SKILL.md

## Objective

Resolve broken links in live parent guidance and align both skill trees.

## Purposes

- [x] Give agents usable instructions across hosts while preserving Vault boundaries.

## Current State

BaleSBH main at 8e45d60 was clean. Full check found 274 broken links
including 18 in shared skills and 9 in live parent guidance. Three existing
lesson eval files were absent from Claude and bale-review was a forwarding stub.

## Proposed Improvement

Restore local workflow references and mirror the shared files. Keep historical
Base citations tied to their source revision. Replace these routes if the
underlying workflows move.

## Scope

Parent guidance and skill mirrors only. Leave Vault, R&D, completed records
and checker exclusions unchanged. No formal claim or registered input identified.

## Progress

2026-12-20: Reproduced the two failing checks and inspected Base f7d02329.

Restored domain and registry guides from Base f7d02329, adapted reviewer
instructions and linked host skills. Verified five historical citation paths
in that Base commit. Restored Claude copies from .agents and documented
the absent requirements source in both checker skills.

## Validation

Require matching mirrors and no live parent link failures. Replay a read-only
domain check routing request and a missing raw requirements request. Expect
the local check command and an explicit missing source report.

Quick and domain checks passed (zero parent claims). Full check found all
304 files across 40 skills identical. All 27 live link failures cleared,
plus one R&D reference to the restored registry guide. Exit 1 remains for
193 Vault, 42 R&D and 11 completed-record links, all present at baseline.
Review those separately within their owning scope. No external reviewer,
solver or requirements comparison ran.

## Risks

Base defaults may belong to a different project. Keep local authority and
reviewer selection separate.

## Decision and Result

Decision: keep. The fresh worker initially stopped after session retrieval
when asked for an update. With explicit file pointers on follow-up, it read
both guides, ran --domain successfully and confirmed the missing source.
It correctly left comparison unattempted and requested project sources.
This shows guided use only. Independent discovery remains unverified.
