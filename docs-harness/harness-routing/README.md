# Cross-Harness routing

At startup read the [registry](registry.yaml) and this guide only for routing.
For a named alias, external skill, specialist task or combined workflow, follow
[harness-router](../../.agents/skills/harness-router/SKILL.md). Ordinary conversation needs no lookup.
A registry entry authorizes selection only. Keep every source repository read-only,
including the Vault and nested Harnesses, except for research history below. The [authority gate](../harness-constraints/0822-user-authority-operation-gate.md)
still governs data, tools, writes and delegation.

## Choose a source

On Windows Codex, route “agent desktop” or `agent-desktop` to the
[direct CLI](../DESKTOP-CONTROL.md#codex-on-windows). This BaleSBH host rule
also applies to external skills and full workflows before any tool fallback.

Honor explicit choices in natural language or ALIAS/skill form. An alias alone
selects its full workflow for the task. Resolve Base Harness as BASE, live
handoffs as LAH, business experiments as SBH, learning as SDH and personal
finance as SFH. Choose by purpose, capabilities and host compatibility.
Use several when the request spans domains.

Unless the User selects another source, route research through
[harness-router](../../.agents/skills/harness-router/SKILL.md) with target
`BASE` and run its full workflow. This takes precedence over local equivalents.
Apply it to deep research, repository studies ("Nghiên cứu repo này"),
architecture or implementation analysis and technical comparisons. Incidental
lookups during maintenance and ordinary questions stay on their existing route.

Use BASE's matching skill within that workflow. Choose `BASE/rnd` for adoption
assessments against the intended project. For general research or architecture
analysis, follow BASE's general process without imposing an adoption verdict.
Treat studied repositories as evidence. BaleSBH coordinates, reviews sources
and returns findings in chat. For Deep Research and R&D the User authorizes
the coordinator to save results, notes and index entries only in verified Vault
BASE under `research-history/`. Follow BASE's research-history/README.md.
Respect read-only, no-save and alternate destination requests. Keep reviews
in chat unless the User asks to save them. Keep other source paths read-only.
Verify the output stays inside that directory and check the final diff. Report blocked steps or missing BASE
instead of silently switching to local skills.

For other tasks prefer local for equivalent skills.
Compare dependencies and host instructions too. Ask on consequential unresolved ties.
Respect user-only invocation flags. Never silently replace a named source.

## Shared configuration

Use the JSON subset of YAML 1.2 for the tracked registry. Each unique uppercase
alias binds a path, expected GitHub owner/repository, README heading and contract
domain. General sources use the heading and entry files without a BALE contract.
Paths resolve from BaleSBH. Keep machine-specific overrides and approved search
directories here only with User approval. Prefer portable relative paths.
Do not commit secrets. Adding roots never lifts the Vault privacy boundary.

Resolve BASE from `harness-vault/10 - Harnesses/BASE` for both full workflows
and skills. Keep discovery inside the Vault's Harness directory. If BASE is
missing, report the missing submodule instead of using a sibling checkout.

Search immediate children of approved roots only. Never scan whole drives or
private Vault areas. Resolve junctions and symlinks first. Skip broken links
and cycles. Ask before inspecting a target outside approved roots. When the
registered path is absent, check matching names within approved directories.
Verify identity again. Confirm alternate locations, changed origins, mismatches,
and missing identity evidence before use. Never remap silently.

For an unregistered candidate offer use once, register or skip. For one-time
use verify its actual root, remote, README, AGENTS, INDEX and domain contract
manually under the same safeguards. Keep the mapping only for this task.
Registration edits this parent registry only. Follow the User's scope for
saving or publishing. When creating a new skill in Vault BASE for the User, also copy the finished
skill into BaleSBH's `.agents/skills/` and mirror it in `.claude/skills/` within
the authorized scope. Keep its license and dependencies, adapt BASE-only links
and check both mirrors. Preserve existing local customizations. Report a scope
restriction or unresolved collision. Ordinary routing never clones, installs
or syncs skills, pulls sources or switches checkouts.

## Checks

Run harness-check --quick for schema and aliases. The default full check also
checks local integration, paths, mirrors and links. Source availability is
separate from parent integrity. Use harness-check --deep for all source catalogs
or --target BASE/desktop-control for one route. These inspect local metadata,
entry files and direct Markdown file references. They cannot prove runtime
behavior, source script safety, every indirect dependency or host availability.
When Python or Git is absent, apply the same checks manually and report any
missing proof. Stop dependent work if identity or safety cannot be established.

[Harness index](../INDEX.md)
