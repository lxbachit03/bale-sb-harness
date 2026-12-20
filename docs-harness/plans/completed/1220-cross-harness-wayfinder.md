# Execution Plan Resource

ID: #156_PLAN_1220
PRIORITY: [MEDIUM]
TITLE: Cross-Harness Wayfinder
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- harness-improvements/1220-cross-harness-routing.md

## Outcome

Agree how BaleSBH uses source skills and whole Harness workflows without modifying sources.

## Context and Authority

The User approved local planning. The [improvement record](../../../harness-improvements/1220-cross-harness-routing.md) owns baseline and implementation evidence.

## Scope and Approach

Use matt-wayfinder for decisions and improve-harness for subsequent changes.
These are design decisions. Existing runtime rules remain in force.

## Risks and Recovery

Discovery could reach unrelated repositories. Keep discovery disabled outside approved roots.

## Progress

- [x] Capture prior User choices.
- [x] Confirm discovery boundaries.
- [x] Choose where to store machine-specific settings.
- [x] Decide how machines with different paths use shared settings.
- [x] Decide how discovery handles links outside approved roots.
- [x] Confirm the handoff from planning to implementation.

## Validation

Compare ticket answers with the conversation. The User selected B for Data sharing and C elsewhere.

## Result

Design accepted. Implementation and proof continue in the improvement record.

## Decisions so far

- [Discovery](#ticket-01-discovery)
- [Selection](#ticket-02-selection)
- [Inheritance](#ticket-03-inheritance)
- [Conflicts](#ticket-04-conflicts)
- [Coordination](#ticket-05-coordination)
- [Versions](#ticket-06-versions)
- [Outputs](#ticket-07-outputs)
- [Registry](#ticket-08-registry)
- [Fallback](#ticket-09-fallback)
- [Visibility](#ticket-10-visibility)
- [Name collisions](#ticket-11-name-collisions)
- [Invocation](#ticket-12-invocation)
- [Lifetime](#ticket-13-lifetime)
- [Dependencies](#ticket-14-dependencies)
- [Data sharing](#ticket-15-data-sharing)
- [Agents](#ticket-16-agents)
- [Startup](#ticket-17-startup)
- [Paths](#ticket-18-paths)
- [Enrollment](#ticket-19-enrollment)
- [Compatibility](#ticket-20-compatibility)
- [Initial sources](#ticket-21-initial-sources)
- [Protection](#ticket-22-protection)
- [Platforms](#ticket-23-platforms)
- [Architecture](#ticket-24-architecture)
- [Checks](#ticket-25-checks)
- [History](#ticket-26-history)
- [Identity](#ticket-27-identity)
- [Acceptance](#ticket-28-acceptance)
- [Rollout](#ticket-29-rollout)
- [Documentation](#ticket-30-documentation)
- [Discovery boundaries](#ticket-31-discovery-boundaries) covers approved search directories.
- [Machine-specific settings](#ticket-32-machine-specific-settings) covers shared storage.
- [Path selection across machines](#ticket-33-path-selection-across-machines) covers portable lookup.
- [Links outside approved directories](#ticket-34-links-outside-approved-directories) covers discovery through symlinks and junctions.
- [Implementation handoff](#ticket-35-implementation-handoff) authorizes the six phases.

## Not yet specified

Registry field names are implementation details.

## Out of scope

Changing source repositories or granting additional data access.

## Ticket 01: Discovery

Type: grilling
Status: resolved

What policy governs discovery?

### Answer

Prefer registered sources. Discover others on demand and ask before first use.

## Ticket 02: Selection

Type: grilling
Status: resolved

What policy governs selection?

### Answer

Honor explicit sources, then match purpose, domain and capability. Ask on unresolved ties.

## Ticket 03: Inheritance

Type: grilling
Status: resolved

What policy governs inheritance?

### Answer

Load relevant instructions and mandatory dependencies. Run full session retrieval for whole Harness requests.

## Ticket 04: Conflicts

Type: grilling
Status: resolved

What policy governs conflicts?

### Answer

BaleSBH controls authority, security, coordination and writes. Sources own specialist workflows. Escalate unresolved conflicts.

## Ticket 05: Coordination

Type: grilling
Status: resolved

What policy governs coordination?

### Answer

Separate specialist roles. Run independent work in parallel when allowed and sequence dependencies.

## Ticket 06: Versions

Type: grilling
Status: resolved

What policy governs versions?

### Answer

Use current local content. Record revision and assess relevant uncommitted changes. Never pull or switch branches.

## Ticket 07: Outputs

Type: grilling
Status: resolved

What policy governs outputs?

### Answer

Default to chat. Route authorized saves by task and isolate temporary files outside sources. Stop if redirection is incompatible.

## Ticket 08: Registry

Type: grilling
Status: resolved

What policy governs registry?

### Answer

Store minimal approved routes in BaleSBH. Discover capabilities from source on demand.

## Ticket 09: Fallback

Type: grilling
Status: resolved

What policy governs fallback?

### Answer

Disclose equivalent permitted substitutions. Ask before changing a named source or expected result. Never auto-install or clone.

## Ticket 10: Visibility

Type: grilling
Status: resolved

What policy governs visibility?

### Answer

Briefly name source and purpose. Explain material changes, conflicts and substitutions or provide detail on request.

## Ticket 11: Name collisions

Type: grilling
Status: resolved

What policy governs name collisions?

### Answer

Honor the named source. Prefer local on equivalence. Ask if material differences remain ambiguous.

## Ticket 12: Invocation

Type: grilling
Status: resolved

What policy governs invocation?

### Answer

Accept ALIAS/skill, aliases, full workflow requests and natural language.

## Ticket 13: Lifetime

Type: grilling
Status: resolved

What policy governs lifetime?

### Answer

Keep context for related turns, reassess on task changes and recheck sources on return.

## Ticket 14: Dependencies

Type: grilling
Status: resolved

What policy governs dependencies?

### Answer

Resolve locally at source first. Cross sources only when compatible and permitted. Stop cycles.

## Ticket 15: Data sharing

Type: grilling
Status: resolved

What policy governs data sharing?

### Answer

All participants may use the full task-authorized context and data within existing permissions.

## Ticket 16: Agents

Type: grilling
Status: resolved

What policy governs agents?

### Answer

Handle simple work directly. Delegate specialized work when permitted and supported. Otherwise coordinate directly.

## Ticket 17: Startup

Type: grilling
Status: resolved

What policy governs startup?

### Answer

Read registry and routing rules at startup. Load source resources on demand.

## Ticket 18: Paths

Type: grilling
Status: resolved

What policy governs paths?

### Answer

Prefer relative paths, support machine overrides and discover only within permitted roots.

## Ticket 19: Enrollment

Type: grilling
Status: resolved

What policy governs enrollment?

### Answer

Offer one-time use, durable registration in BaleSBH or skip.

## Ticket 20: Compatibility

Type: grilling
Status: resolved

What policy governs compatibility?

### Answer

Check required resources quickly. Inspect new or changed sources more deeply. Block only affected work.

## Ticket 21: Initial sources

Type: grilling
Status: resolved

What policy governs initial sources?

### Answer

Register BASE at ../base-harness-repo and LAH, SBH, SDH, SFH under harness-vault/10 - Harnesses/. All are read-only.

## Ticket 22: Protection

Type: grilling
Status: resolved

What policy governs protection?

### Answer

Inspect commands, redirect caches, isolate uncertain effects or stop. Compare source state before and after. Report drift without reverting.

## Ticket 23: Platforms

Type: grilling
Status: resolved

What policy governs platforms?

### Answer

Share routing across hosts and adapt tools to host capabilities.

## Ticket 24: Architecture

Type: grilling
Status: resolved

What policy governs architecture?

### Answer

Use minimal core routing, a routing guide, registry.yaml and a harness-router skill with supporting scripts.

## Ticket 25: Checks

Type: grilling
Status: resolved

What policy governs checks?

### Answer

Quick validates registry structure. Full checks routing consistency and dependencies. Deep checks sources. Targeted checks one source or skill. Separate unavailable sources from local defects.

## Ticket 26: History

Type: grilling
Status: resolved

What policy governs history?

### Answer

Keep task context by default. Persist only authorized plan, improvement, diagnostic or requested evidence.

## Ticket 27: Identity

Type: grilling
Status: resolved

What policy governs identity?

### Answer

Compare contract, structure, identity and remote. Reassess changes and confirm ambiguity. Never silently remap.

## Ticket 28: Acceptance

Type: grilling
Status: resolved

What policy governs acceptance?

### Answer

Require structural checks and fresh behavior evidence for explicit BASE, full SDH, SDH with SFH, collisions, fallback, blocked writes, context changes and Git state. Flag untested hosts.

## Ticket 29: Rollout

Type: grilling
Status: resolved

What policy governs rollout?

### Answer

Gate six phases on evidence in the improvement record.

## Ticket 30: Documentation

Type: grilling
Status: resolved

What policy governs documentation?

### Answer

Keep decisions here and implementation evidence in the linked record. No GitHub issues, commits or pushes.

## Ticket 31: Discovery boundaries

Type: grilling
Status: resolved

Which directories may BaleSBH inspect for unregistered sources?

### Answer

Use a configurable allowlist. Default to the parent directory of BaleSBH
and its `harness-vault/10 - Harnesses/` directory. Exclude private Vault data
and whole-drive scans. Only the User may add search directories.
Read only identification metadata during discovery. Ask before first use.
Keep all source repositories read-only.

## Ticket 32: Machine-specific settings

Type: grilling
Status: resolved
Blocked by: 31

Where should BaleSBH store local path overrides and additional approved search directories?

### Answer

Store custom paths and approved discovery directories in shared, Git-tracked
configuration inside BaleSBH. All machines use the same configuration.

## Ticket 33: Path selection across machines

Type: grilling
Status: resolved
Blocked by: 32

How should machines with different directory layouts select paths from shared configuration?

### Answer

Resolve shared relative paths from the BaleSBH root first. For example,
BASE uses `../base-harness-repo`. If the path is missing, search only approved
directories. Verify source identity before use and honor explicit source selection.

## Ticket 34: Links outside approved directories

Type: grilling
Status: resolved
Blocked by: 33

During discovery, how should BaleSBH handle a symlink or junction whose target
lies outside all approved directories?

### Answer

Resolve the actual target before reading its contents. Follow links inside approved
roots subject to existing exclusions. Ask before inspecting an outside target.
Never auto-discover private Vault data. Skip broken links, report relevant ones
and stop cyclic branches. Every source remains read-only.

## Ticket 35: Implementation handoff

Type: grilling
Status: resolved
Blocked by: 34

Should work stop at the design, proceed through Foundation only, or continue
through all six phases as each prerequisite passes?

### Answer

Implement all six phases in BaleSBH, keep external repositories read-only and rerun the parent full check.
