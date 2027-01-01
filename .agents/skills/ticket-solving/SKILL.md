---
name: ticket-solving
description: Organize or solve supplied tickets using proportional evidence workspaces and explicit lifecycle tracking.
disable-model-invocation: true
---

# Ticket Solving

Use when the User invokes this skill. Follow AGENTS.md and docs-harness/INDEX.md, then
docs-harness/tickets/README.md, which owns layout, artifacts, and lifecycle.
Task authority persists across turns; intake, solving, and closure are distinct
requested outcomes.

## Intake

1. Locate the supplied source and read it completely. Preserve its wording.
   For PDFs use the [full source check](../prd-research/references/pdf-evidence.md#read-the-source).
2. Establish ticket count, source IDs or TBD, boundaries, and attachment owners.
   Clarify conflicting sources or identity collisions before creating records.
3. Use the guide's direct or batch-child layout and docs-harness/templates/ticket.md;
   create or reuse each ticket's decision/ index, `ticket-DoD.md` and folder
   READMEs as the guide specifies.
4. Add API/schema inventories and an artifact manifest only when applicable,
   reading each selected template first. Preserve existing files.
5. Record each unknown acceptance criterion as an open item in
   `ticket-DoD.md` instead of inventing requirements.

Run the [ticket check](../../../docs-harness/tickets/README.md#automated-ticket-checks)
for each ticket. Confirm the source and workspace match the request.
Stop here for intake-only work.

## Solve

1. Read the relevant active ticket, DoD, decisions and applicable inventories/manifest.
   Create or reuse its decision/ index for authorized solving. Retrieve
   completed history only for a named request or dependency.
   For known ACs in a current PDF research pair, read shared rules and topic
   notes once. From the root, batch related IDs from one report per call.

   ```text
   python -I -B .agents/skills/prd-research/scripts/prd_evidence.py "<source.pdf>" --report "<report-research.md>" --ac AC-01 AC-02
   ```

   Inspect flagged pages and relevant diagrams in the PDF. Follow dependencies
   and reconcile linked answers with the DoD. On failure or incomplete context,
   [review the source](../prd-research/references/pdf-evidence.md#review-incomplete-evidence).
   Without a current pair, use the source directly. Keep unresolved rules pending.
2. Establish acceptance proof, inherited task authority, and current state.
   For a rule, workflow transition, algorithm, model or registered input,
   [decide the scope](../formal-verification/SKILL.md#decide-the-scope).
   Map each affected criterion to its claim, observable effect and check
   IDs if any. Save the applicable baseline for this ticket before edits.
   Use ordinary checks for routine work. If acceptance depends on
   environment, persisted effects or a previous run, follow
   [runtime verification](../runtime-verification/SKILL.md) and the
   [ticket evidence guide](../../../docs-harness/tickets/README.md#runtime-evidence-when-solving).
3. Implement the scoped solution and run routine local verification under
   docs-harness/harness-constraints/0822-user-authority-operation-gate.md. Record each solution decision as it is made in the ticket's dated
   decision/ files and maintain its index per the workspace guide. Keep
   implementation code in its normal repository paths.
4. Compare any baseline with the final inputs. Match the impact to this
   ticket's diff, including unregistered behavior. For formal claims, pass
   the criterion, expected outcome and observations to
   [$formal-verification](../formal-verification/SKILL.md). Run relevant
   checks in dependency order and compare with the implementation.
   For every ticket, record progress, [acceptance evidence](../../../docs-harness/tickets/README.md#formal-evidence-when-solving)
   and applicable artifacts. Add a triaged `ticket-DoD.md` item whenever
   the work needs a User answer or action. Close items with the answer
   and where it was applied.
5. Run `harness_check.py --business` from [harness-check](../harness-check/SKILL.md).
   For drift that this ticket's code or decisions caused, follow
   [Review drift](../formal-verification/SKILL.md#review-drift): report it, and change a
   kept rule only after the User agrees.
   Pair every reported risk with an inline mitigation or investigation proposal.
6. Keep the ticket open while a required claim is contradicted or lacks
   adequate evidence. Separate unrelated registry drift from ticket scope.
   Before marking resolved, run the ticket check with `--check-resolution`
   and inspect the evidence for each criterion. Keep the ticket open
   while any required DoD item is open. Close remaining optional items as
   defaulted with the applied choice. Move to completed or correct metadata
   only within the guide's authorized maintenance boundary.

For a requested batch, continue another independent ticket when one is blocked.
Do not expand from source organization to implementation or external actions.

## Validate and report

Run `python -I .agents/skills/harness-check/scripts/harness_check.py --ticket "<path>"`
on each final ticket folder, including after an approved move. Follow
[the result rules](../../../docs-harness/tickets/README.md#automated-ticket-checks).
Verify count, identity, decision rationale, artifact ownership, actual
acceptance proof and final diff. Keep inspections read-only. Update INDEX
routes and folder tree when their structure changes. Tickets have no Harness IDs.

Report outcome, changed paths, checks and unresolved dependencies.
Present each open DoD item by its `U<n>` ID. Ask required questions first.
For optional items, state the default and invite an override without
waiting for a reply. Report any defaults applied at resolution.
A missing tool is not a failing test. Prepared intake is not a solved ticket.
