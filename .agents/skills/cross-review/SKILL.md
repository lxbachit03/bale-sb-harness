---
name: cross-review
description: "Have a reviewer agent from another AI provider (Gemini first) review the current code change alongside Claude, then have the reviewers critique each other and leave every disputed finding to the User."
disable-model-invocation: true
---

Run this after a code change: a finished edit, or a ticket or feature whose work changes code. Two reviewers look at the same change on their own: you and one or more **outside reviewers** from [`docs-harness/AGENTS-CODE-REVIEW.md`](../../../docs-harness/AGENTS-CODE-REVIEW.md). Then each reviewer **critiques** the other reviews, and the User gets one merged review and rules on every finding still disputed.

When the User calls this skill, they approve sending this change's packet, the critique requests, and the repository files the reviewer reads, to the chosen provider. Nothing else leaves the machine.

## Steps

1. **Scope the change.** The diff is, in order of preference: the commits or range the User names; the ticket's work; or the working tree against `HEAD`, untracked files included. Done when you have the base revision, the changed file list and the full diff. With no change, say so and stop.

2. **Write the packet.** The outside reviewer has seen nothing of this session, so the packet carries all the context it needs. Make a new folder in your scratchpad, or the system temp folder when you have no scratchpad. Write `packet.md` there from [Packet](#packet). Done when:
   - every field is filled from evidence: the User's words, the ticket's `ticket.md`, `ticket-DoD.md` and `decision/`, the session, and the repository's build and test commands;
   - the full diff is inside;
   - every key, password, token, piece of personal data and product secret is `<REDACTED>`.

3. **Launch the outside reviewers.** The models are the ones the User names in the request; otherwise every ticked box under Model choice in `AGENTS-CODE-REVIEW.md`; if none is ticked, ask. Start one reviewer per model by the Launch method ticked in that file, using that method's reviewer prompt. Every method starts reviewers without blocking you, so step 4 runs at the same time. Done when every reviewer is running and you know where each review will land.

4. **Review it yourself first.** Work from the same packet and use its output format. Read each changed file around every hunk, and the callers and tests the packet names. Write `review-claude.md` beside the packet **before** you open the outside result: two independent reviews are worth more than one review and an echo. Done when every changed file is covered and each finding has a location, severity, evidence and fix.

5. **Collect.** When the runs end, read each review where the launch method says it lands. For a run that failed, by that method's failure signs, tell the User in one line, quoting the error, and offer a rerun. Done when every review that succeeded is beside your own.

6. **Cross-critique.** Every reviewer reads every other review and takes a position on each of its findings. Skip this step when fewer than two reviews succeeded or no review has a finding.
   - Write one [critique request](#critique) per outside reviewer, carrying every review but its own, and send it as the launch method's cross-critique follow-up, in that reviewer's own conversation and without blocking you.
   - Meanwhile write `critique-claude.md` beside the packet, in the same format, before you open any outside critique. Check each finding against the code, and run the repository's build or tests when the task authority covers it.
   - One round only: each round costs the provider's quota and minutes, and a second round rarely moves a finding that evidence did not move in the first. A critique run that fails is reported like a failed review.

   Done when each reviewer has a position on every finding of every other review, or its failed run is named.

7. **Merge.** Join findings that name the same defect into one. Each reviewer's latest word counts: its critique position or revision over its first review. Give each finding one status:
   - **agreed**: no reviewer disputes it, and every position gives the same severity;
   - **withdrawn**: its finder withdrew it, and no other reviewer holds it;
   - **disputed**: any reviewer disputes it or gives another severity.

   A disputed finding gets each side's position and evidence and no verdict: the User rules on it. Your review and critique are one side, with the same weight as each outside one. Done when every finding has a status and each disputed one shows every side.

8. **Report.** Give the User the [merged review](#merged-review), the disputed findings first. When a ticket is in play, also save it as `cross-review.md` in that ticket's folder, and add each ruling there as the User gives it. Fix only agreed findings the User picks, or all of them when the request already asked for fixes, and fix a disputed finding only as the User rules. Done when the User has the merged review, with every finding's status, each disputed finding waiting on their ruling, and each failed run named.

## Packet

````markdown
# Review packet: <change title>

## Your role

You are an independent code reviewer. Other agents review the same change at the same time. Afterwards you will read their reviews and take a position on each of their findings, and they on yours. Review only.

## Goal of the change

<What the change must do, in the User's words; the ticket's requirement and each DoD item.>

## Repository

- Root: <absolute path>; revision <commit>; branch <name>; diff base <commit or "working tree vs HEAD">
- Stack: <languages and frameworks>
- Build and test: <commands from the repository, whether they ran, and the result>

## Rules the change must follow

<Project constraints and conventions that apply: quote them, or give their paths.>

## Changed files

- `<path>`: <one line on why it changed>

## Read further

- `<path>`: <caller, interface, test or schema the diff depends on, and why>

## Decisions already made

<Decisions from the session or the ticket's `decision/`, and what was left out on purpose, so they are not raised again. Write "None" if there are none.>

## Focus

<What the author is unsure of; the risks to check first.>

## Diff

```diff
<full diff>
```

## Output format

List findings, most severe first:

### <n>. <title>

- Severity: high | medium | low
- Location: `<path>:<line>`
- Evidence: <what is wrong, quoting the code>
- Fix: <the smallest change that fixes it>

Then add `Checked and correct:` with a short list of what you verified. If you found nothing wrong, say so.
````

## Critique

Write `critique-request-<model>.md` beside the packet for each outside reviewer. Your own `critique-claude.md` follows the format part.

````markdown
# Cross-critique: <change title>

Below are the other reviews of the change in <packet path>. Check each of their findings against the code and give one position:

### <reviewer> <n>. <title>

- Position: agree | dispute | agree, severity high | medium | low
- Evidence: <the code behind your position, quoted with `<path>:<line>`>

Then add `Revised:` with each finding of your own review whose severity you now rate differently, the new severity and why, and `Withdrawn:` with each finding of your own review that you now think is wrong, and why. Write "None" under either when it is empty. Review only.

## Review by <reviewer>

<that review in full, one section per other reviewer>
````

## Merged review

```markdown
# Cross review: <change title>

- <YYYY-MM-DD HH:MM time zone>; revision <commit>; packet <path>
- Reviewers: Claude <model>; <provider> <model> (<conversation_id>) for each outside run
- Failed runs: <none, or each with its error>

## For you to rule

### <n>. <title> `<path>:<line>`

- <reviewer> (found it, <severity>): <position and evidence>
- <reviewer> (<dispute, or another severity>): <position and evidence>
- Proposed fix: <fix>
- Ruling: <pending, or the User's ruling and date>

## Findings

| # | Finding | Severity by reviewer | Found by | Status | Fix |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | <title> `<path>:<line>` | Claude high; <model> high | Claude, <model> | agreed / withdrawn: <reason> / disputed | <fix> |

## Details

<For each agreed finding: the evidence and the proposed fix.>

## Recommendation

<What to change, in order, from the agreed findings and the rulings given so far.>
```
