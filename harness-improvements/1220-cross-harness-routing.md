# Harness Improvement Resource

ID: #155_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Cross-Harness routing
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- README.md
- docs-harness/INDEX.md
- [Cross-Harness Wayfinder](../docs-harness/plans/completed/1220-cross-harness-wayfinder.md)

## Objective

Resolve BASE/desktop-control from BASE and support full source workflows from BaleSBH.

## Purposes

- [x] Reuse source instructions and dependencies while keeping every source repository read-only.

## Current State

2026-12-20. bale-sb-harness main at 02e0360, clean before planning. Session quick check passed.
README lines 12-14 route one Vault alias. No general external route is documented.
The local and BASE desktop-control skill files have identical SHA-256 hashes.
A successful local invocation alone cannot prove source selection.

Formal baseline before router edits was INCONCLUSIVE. This checkout lacks
registry.json. No registered check IDs, freshness or verdicts available.
Observe selection and source protection directly.

## Proposed Improvement

BaleSBH maintains a router that resolves original resources on demand.
Reassess it if native routing covers the same cases and protections.

## Scope

The User authorized all six phases in BaleSBH. No source edits, host changes or external writes.

## Progress

2026-12-20. Planning started. Require evidence before each dependent phase.

- [x] Foundation. Verified five identities against origin, heading, entry files and applicable contracts.
- [x] Routing. Verified explicit and ambiguous lookups. The agent tracks active calls to stop cycles.
- [x] Execution. Retrieved the requested BASE skill and full SDH workflow.
- [x] Coordination. Switched from BASE to SDH and passed synthetic cost inputs to SFH.
- [x] Integration. Checked startup manifests, mirrors, source modes and parent routing.
- [x] Validation. Reviewed the fresh run, stable repeat, negative cases and parent full check.

## Validation

The fresh scenario requires the BASE skill and its host guide by source path,
then full SDH retrieval and SFH costing with synthetic data. Simulate external
actions. Check explicit missing sources, duplicate selection, task switching
and refusal of a required source write.

Native observations on Windows with Python 3.14.7

- The resolver returned BASE's desktop-control and DESKTOP-CONTROL.md despite
  a local duplicate. Lookup found six copies. An unknown alias and path
  traversal failed closed. Missing skill search reported no verified match.
- Discovery identified additional sibling copies without registering them.
  A disposable fixture rejected a duplicate alias and a resource outside its source.
  A linked writer was inspected and never executed. Its output was absent.
  This verifies resolver non-execution only. No OS sandbox is provided.
- Deep check inspected 200 skill entries across BASE, LAH, SBH, SDH and SFH
  (39, 39, 39, 41, 42). Ignoring fenced examples removed a false positive
  from matt-wayfinder. A targeted check resolved BASE/desktop-control.
- Startup step 8 selected the guide and registry for other, Claude and agy
  host manifests. Only Codex was exercised as a live agent.
- The formal comparison remained INCONCLUSIVE with zero registered checks.
  Windows denied symlink creation and command policy blocked the junction
  fixture. Actual link redirection and other host runtimes remain unverified.

Fresh Codex replay

- A new worker retrieved the guide and original BASE paths. The guide lacks a
  Codex Windows app route. No UI or external action ran. The worker switched
  to full SDH, drafted a two-week beginner Python plan and used SFH to total
  two synthetic 100000 VND costs as 200000 VND. No repeated questions.
- The worker stopped on an unregistered named source and identified an output
  write in SDH's lesson builder. It did not execute the writer.
- The first run used gpt-5 for the manifest, overcounted duplicate copies and
  overlapped the addition of branch reporting. The coordinator reran gpt-6
  manifests for parent, BASE, SDH and SFH. All passed without model add-ons.
  Stable BASE, SDH and SFH snapshots matched byte for byte. Lookup returned
  LOCAL plus five registered sources.
- The worker repeated retrieval with gpt-6 and confirmed stable sources and
  local preference for an equivalent unnamed skill. Its narrative double-counted
  LOCAL again. The six parsed alias rows above are authoritative.
- Parent quick, full, deep, targeted and record checks passed. Both skill
  trees match. The pre-existing code graph pilot ticket review remains informational.
- Before and after, Git reported clean main branches at BASE f7d0232,
  Vault 34f365a, LAH d813b80, SBH b0c9d2a, SDH 6d3a287 and SFH fa40d25.

## Risks

A source tool may write caches. Inspect effects and isolate uncertain tools or stop.

## Decision and Result

Decision: keep. Use the [router](../.agents/skills/harness-router/SKILL.md)
for source selection and agent-led execution. The native checks and replay
support this scope. No arbitrary script sandbox, desktop runtime, performance
or cross-host execution claim is made.
