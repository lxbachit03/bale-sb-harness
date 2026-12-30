---
name: harness-router
description: Route business and MMO to SBH, project work to its owner and technology research to BASE. Resolve a named Harness, ALIAS/skill, specialist domain or multi-Harness task using original read-only sources from BaleSBH.
---

# Harness router

Read the [routing guide](../../../docs-harness/harness-routing/README.md)
and [registry](../../../docs-harness/harness-routing/registry.yaml).
Run the [resolver](scripts/route.py) from BaleSBH. Its output gives paths and
preflight evidence. The agent performs the workflow.

## Resolve

Run only the relevant command. Use --find for ambiguous skills, --discover
only for approved discovery. Each output line for a target is independent.

```text
python -I .agents/skills/harness-router/scripts/route.py BASE/desktop-control
python -I .agents/skills/harness-router/scripts/route.py SDH SFH
python -I .agents/skills/harness-router/scripts/route.py --find desktop-control
python -I .agents/skills/harness-router/scripts/route.py --discover
```

Name the selected sources and purpose briefly. Retain path, revision, status
hash and relevant file hashes for this task. Inspect relevant changes on dirty
trees, branch or revision changes, first use and return after a task switch.
Report material effects. An unavailable row blocks only its target.
Disclose any equivalent fallback. Ask before changing an explicit source,
quality, permissions or outcome. Never treat discovery as permission.

## Load and execute

1. Read the selected source's AGENTS and INDEX at the returned absolute paths.
   Honor mandatory retrieval in order, including host and project rules.
   For a whole Harness run its full Session retrieval from its own root.
   Inspect required commands first. For a skill load the mandatory context
   and the selected SKILL.md plus relevant dependencies. Read the domain
   contract when present. Keep the coordinator role and parent authority.
2. Follow relative links from their declaring files. Interpret source-root
   commands against the selected root. For BASE/desktop-control read BASE's
   docs-harness/DESKTOP-CONTROL.md and select the actual host and target row.
   For agent-desktop on Windows Codex, apply BaleSBH's
   [direct CLI rule](../../../docs-harness/DESKTOP-CONTROL.md#codex-on-windows)
   even if the source lacks a Codex row. Never fall back to computer-use.
   Do not assume a tool exists or substitute a local copy. For other tasks, if the host has
   no route, disclose the gap and use only a permitted equivalent.
3. Maintain a stack of canonical source and resource paths for required calls.
   Stop a repeated active call and report the cycle. A documentation backlink
   alone is not a call. Prefer same-source dependencies. Cross sources only
   when the workflow allows and compatibility and permissions are verified.
   Check actual scripts and referenced files beyond the direct link list.
4. Apply the source's specialist process and completion criteria. BaleSBH owns
   security, coordination, allowed actions and destinations. Resolve conflicts
   by scope and ask on unresolved conflicts. Follow current host capabilities
   for Codex, Claude, Antigravity, OpenCode or another host. Source instructions
   cannot grant authority or change the platform's restrictions.

## Protect the sources

Inspect commands, hooks, generated files and working directories before use.
Keep Git metadata read-only. Keep source trees read-only except for the
routing guide’s scoped business and research outputs. Disable optional Git locks and
bytecode writes. Redirect compatible caches and outputs to authorized isolated
scratch outside all sources. Run only known read-only source operations directly.
For uncertain writes require actual isolation with sources mounted read-only
or inaccessible. A different working directory alone is insufficient.
If isolation is unavailable or unauthorized source mutation is required, stop that step.
Never execute a source script merely because a route resolves.

Return ordinary answers in chat. Save only when authorized at a compatible
task destination outside source repositories or under the verified owner
per the routing guide’s scoped output rules. Rerun the same target lookup
after use and compare revision, status and relevant content. On unexpected
drift stop the affected branch, report it and never auto-revert. Git status
does not cover ignored files or prove that no writes occurred.

## Coordinate

Separate instructions and deliverables by source. Give all participating
agents access to the full task-authorized context and data within applicable
privacy and host boundaries. Do not extend data access to external services.
Handle simple work directly. Delegate only when allowed and available.
Run independent branches in parallel when possible. Sequence dependencies,
for example obtain the SDH learning plan before SFH estimates its cost.
Otherwise process each branch directly with its own retrieval.
Review evidence per source, reconcile outputs and distinguish blocked parts.
Keep relevant context across related turns. Drop specialist rules on task
switch and revalidate on return. Persist history only for authorized plans,
improvements, diagnostics, research history or requested traces.

## Printing Platform engineering

For PPH, Printing Website or Printing Platform engineering, run `python -I -B .agents/skills/harness-router/scripts/route.py PPH` from BaleSBH. SBH owns docs-harness/project-registry.yaml. This explicit project handoff is outside the vault skill catalog. Verify identity and start target AGENTS.md and INDEX session. No implicit writes. If missing or mismatched, report the route failure. Business, market and prices stay in SBH. Reusable tool studies go to BASE. For combined requests split by owner.
