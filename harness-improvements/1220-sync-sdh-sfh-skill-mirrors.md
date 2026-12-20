# Harness Improvement Resource

ID: #154_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Sync SDH and SFH skill mirrors
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- harness-improvements/1220-repair-vault-links.md

## Objective

Restore the missing Claude copies in SDH and SFH.

## Purposes

- [x] Make each host see the same files within each Harness.

## Current State

BaleSBH main 8e45d60 with prior P1-P3 work. SDH 7747ffc lacked 21
copies and SFH 4a2d8da lacked five. All sources were locally tracked.

## Proposed Improvement

Copy only missing files from the same checkout. Keep existing copies intact.

## Scope

Claude skill mirrors only, plus this record and its index. No policy,
registered claim or checker changes.

## Progress

2026-12-20: Confirmed all 26 destinations were missing and visible to Git.

## Validation

Compare bytes and run the four nested full checks and coordinator check.
Replay a read-only verification of the SFH skill copies from a fresh session.

## Risks

The self-development skill already exists in SFH. Preserve the source
verbatim and review its domain suitability separately before invocation.

## Decision and Result

Decision: keep. All 26 new files matched byte for byte. A fresh read-only
SFH replay independently verified all five SHA-256 pairs. Full checks
passed for LAH, SBH, SDH, SFH and BaleSBH. Skill execution was outside scope.
