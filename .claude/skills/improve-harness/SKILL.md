---
name: improve-harness
description: Apply a scoped Harness improvement after an explicit request or acceptance of an evidence-backed rules review, then verify the changed behavior.
---

# Improve Harness

Use for an explicitly requested change to guidance, skills, tools, or validation
after observed reusable friction. A request to report friction remains read-only.
Read AGENTS.md, docs-harness/INDEX.md and its mandatory session retrieval,
docs-harness/harness-constraints/1120-work-shape-proof-completion.md, and the routed policy owners first.
Use writing-for-agents for instruction edits. docs-harness/harness-constraints/0822-user-authority-operation-gate.md owns task authority,
including routine local proof; the workflow name is not an external-write grant.

## 1. Preserve the baseline

Record repository root, revision, branch, status, representative request,
observed gap, relevant tool/authority conditions, and existing proof. A concrete
rules review accepted by the User supplies a baseline and change authority.
Do not invent runtime measurements or diagnose model limitations from one run.

A `harness-handoff.md` that `matt-retro` or `harness-retro` wrote in another repository is that request's
evidence: copy each candidate's evidence and source into the record, and recheck its
Harness owner here, since the other repository may hold an older or changed Harness.
Leave a candidate scoped to that project only for that repository.

When the request points at a session rather than a named gap, read that session's
evidence and check it at each place below. Record a finding only where the evidence
shows friction:

- **Navigation**: time spent finding a file or rule; a missing or weak pointer.
- **Checks**: a mistake a script could have caught. Look at existing scripts such as
  `harness-check` first: an unwired or broken check is the finding.
- **Rules**: a rule to add, remove or make clearer.
- **Always-loaded text**: `AGENTS.md`, INDEX Session retrieval or a file loaded at
  session start holding text that belongs in an on-demand file or a check.
- **Tool economy**: a tool call or read that cost many tokens and could be smaller.
- **No-ops**: an instruction that does not change behaviour from the default.
- **Information access**: information the agent needed and could not reach.
- **Memory location**: a project rule or decision held only in one host's memory
  (Claude auto memory, a personal skill, app settings), so other hosts and machines
  never load it. Read that memory; propose moving the rule to a project document
  and leaving a pointer in memory.

Report every place above with its finding count; 0 is a complete answer for a place
the evidence clears. Write each finding in this shape:

```text
- `path:line` — "the line quoted from that place" — proposal
```

For command output, `path:line` is the command and the quote its output line; for
something missing, it is the line that should hold it. A file outside the repository,
such as host memory, is cited by its full path. Before reporting, pipe the finding
lines to `python -I .agents/skills/harness-check/scripts/harness_check.py --findings`
and run it until its RESULT is clean: fix each line it lists, or drop a finding that
has no source line.

For a mechanical mistake (a fixed pattern, naming rule or file location),
propose a deterministic check in an existing script before adding a written
rule. Prefer checks that run independently of the agent's model or provider.
Return a short verdict and point to the evidence. Ask the User about any
unresolved policy choice before encoding it.

Every new authorized improvement, including a small single-session change,
gets one Markdown record directly under harness-improvements/ at the repository root.
Create it before intervention edits from docs-harness/templates/harness-improvement.md.
Name it MMDD-lowercase-kebab-case-description.md, using the creation date in
Asia/Bangkok with zero-padded month/day, for example 0906-update-index-routing.md.
Follow docs-harness/templates/README.md for the global ID, metadata and collision
checks: take the ID, CREATED and file name from
`python -I .agents/skills/harness-check/scripts/harness_check.py --next-id IMPROVE_HARNESS --slug <description>`.
Use TAG: [IMPROVE_HARNESS] and list the record in
harness-improvements/README.md, the route INDEX keeps for that
classification.

Every new or continued improvement record must include a `## Purposes` section
directly after `## Objective`. `Objective` states the observable change;
`Purposes` records why the improvement exists and what intended value it should
preserve or create. Write at least one concrete purpose as a checklist item
using `- [ ]` or `- [x]`. Mark an item `[x]` only when that purpose is accepted
or explicitly intended; leave `[ ]` for a candidate purpose awaiting User
clarification. Checkbox state records intent, not implementation proof or
completion. Preserve the section through reruns and completion, and do not
invent purposes when continuing a legacy record without supporting evidence.

On continuation, identify the same intervention by its objective, scope and
existing record; update that record and preserve its ID, creation date and path.
A different improvement gets a new record even on the same day. If its intended
filename is occupied by another improvement, use a distinct meaningful slug or
a numeric suffix such as -2; never overwrite it. Pause if identity is ambiguous.
An existing legacy record under plans/ is continued in place; migration requires
User authority. This record holds baseline, progress, decisions, proof and result;
do not create a duplicate plan merely to record the same improvement.

An explicit request to perform an improvement includes its bounded record.
A question about the skill or an explicitly read-only review does not start a
new improvement and creates no record. If the requested change lacks evidence,
record the gap and proposed investigation before pausing the intervention.

**Formal scope.** For a decision rule, transition, algorithm, model or
registered input, [decide the scope](../formal-verification/SKILL.md#decide-the-scope).
Before editing, identify the observable claim and save a
[registry baseline](../../../docs-harness/formal-verification/README.md#compare-an-improvement).
Include changes to a cited record or verifier. Note relevant check IDs,
freshness and recorded verdicts under Current State. Preserve prior gaps.
For editorial changes clearly outside the catalog with no formal claim,
continue with ordinary checks and the fresh replay.

Done when the record exists, is listed, and the accepted outcome and evidenced
gap are concrete. If no gap is established, propose an investigation before
intervention edits; keep the record's status and missing evidence explicit.

## 2. Change the owning contract

Locate the earliest preventable gap: context, capability, domain ownership,
authority, proof, or environment. State the smallest hypothesis, contrary
evidence, maintenance owner, and removal condition.

Apply the accepted scope at its existing owner and update direct consumers.
A User-approved consistency review may span several files; it remains one
coherent intervention. Preserve consumer policy and unrelated work.

**Check impact.** For work in formal scope, run the registry after edits
with `--baseline` against the original report. Match affected checks to the
diff, including new or removed inputs. Separate unrelated drift. If scope
expanded or the baseline is missing, inspect the original sources and
report any attribution gap. Recheck impact after revisions.

A file outside this repository's git (host settings, host memory, MCP or agent
config) has no history to return to. Before its first edit, copy it into
`~/.harness-backup/<YYYYMMDD-HHMM>/`, record its SHA-256, and write a `RESTORE.md`
there naming each original path, its backup copy and that hash:
`python -I .agents/skills/improve-harness/scripts/backup_host_files.py <file>...`
does all three and prints the folder; without Python, do them by hand. Name the
backup folder in the record; a restore copies the backup back and checks the hash.

Done when contradictory current guidance is reconciled, local checks pass, and each
edited file outside git has its backup and `RESTORE.md`.

## 3. Exercise the changed behavior

For affected formal claims, follow [$formal-verification](../formal-verification/SKILL.md)
with the scoped diff, expected behavior, prior verdicts and registry impact.
Run relevant checks in prerequisite order. For unregistered behavior,
use native observations and add a method for a specific unresolved claim
or an explicit request. Report gaps. Preserve the saved evidence unless
recording new results is in scope. Keep native checks and the fresh replay below.

Use a fresh agent session with equivalent task, tools, authority, and relevant
conditions. Match the replay to the change: instruction routing/permission
changes can use bounded scenarios, including a real isolated local edit/check
where execution authority is being tested. Keep external actions simulated.
Before running, define the scenario, required observations and criteria.
For an A/B comparison, multiple agents or saved runs, follow
[replay scoring](references/replay-scoring.md). Use the same criteria
across hosts. `scripts/replay_score.py` reads local evidence without a
model call. A completed process alone establishes no task outcome.

When an improvement claims a runtime effect, use
[runtime verification](../runtime-verification/SKILL.md) to check the
receiver independently. In Validation separate what the fresh Agent did
from the target, expected and observed effect, freshness and limits.
A replay of stored observations cannot replace a fresh Agent session.
Leave a required effect open if the evidence is stale or conflicting.

For a single fresh replay, record the observations directly in Validation
or use the same scorer. Keep each run isolated. The guide covers preparing
copies, running the optional Claude CLI and importing earlier results.
Without Python, apply the same criteria manually and report that gap.

Record whether the intervention was available, retrieved, and exercised; report
observed outcome, repeated questions, mistakes, and remaining limits. Review
returned work. Do not infer production effectiveness or speed from scenario
results. A separate reviewer may independently check consistency while the
main agent finishes native validation.

If a relevant fresh replay cannot run, keep the experiment active with
Decision: pending fresh rerun, a concrete replay task and owner. Implementation
may be reported finished; effectiveness remains unverified.

## 4. Decide and report

In Validation, when applicable, record each affected claim, before/after
freshness, method, actual verdict, evidence and limits. A stale snapshot
can coexist with a successful new run. A current snapshot can record a
failure. Resolve a counterexample before keeping the change. If required
proof is missing, keep STATUS: active and name the pending check and owner.

Choose keep, revise, or remove from the evidence. After native checks,
applicable verification and the relevant replay decision, record the result
and set STATUS: completed in the same file under harness-improvements/.
Retain its path, ID and creation date.
Pending replay keeps STATUS: active with the missing proof and next case.
Legacy experiments already under plans/ retain that plan lifecycle. Preserve
their history without retroactively claiming they passed earlier reruns. Before
completion, confirm the `Purposes` checklist remains intact and distinct from
the Objective, Scope, Validation and Result sections. Before reporting, run
`python -I .agents/skills/harness-check/scripts/harness_check.py --record <record path>`
and fix each drift row: it checks the record's metadata, template sections,
README entry, STATUS against its decision and the backup hashes.

Report the record path, baseline, changed owners, checks, fresh scenario results, decision, and
limitations. If a replay exposes a defect, revise and rerun the affected case.
