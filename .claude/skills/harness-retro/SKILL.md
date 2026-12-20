---
name: harness-retro
description: "Plan a read-only Harness sync or conduct a ticket retrospective and carry its handoff to the base Harness repo in a two-session loop."
disable-model-invocation: true
---

For a sync plan alone, follow [Preview a sync](LOOP.md#preview-a-sync)
and stop. Use the supplied base and consumer paths. Ask only for a
missing root that the current checkout and request cannot identify.

For an authorized trial on a copy, follow [Rehearse an upgrade](LOOP.md#rehearse-an-upgrade).
Leave the working consumer and its Git state unchanged.

For a **retrospective**, suggest improvements to the coding agent's environment to improve future runs.

## Steps

1. Call the Skill tool with `writing-for-agents` for the style guide to steering files.

2. Read both primary sources for each ticket the user names. Each ticket is worked in its own session, so a candidate needs the two together:
   - **Ticket**: its folder under `docs-harness/tickets/` (`ticket.md`, `ticket-DoD.md`, `decision/`, `docs/`).
   - **Session**: the session that worked it, the current one unless the user names another; read another session from its log on this machine (Claude Code keeps it in `~/.claude/projects/<project-folder>/<session-id>.jsonl`).

   When the User asks to review the current session or task and names no ticket, use the current conversation as the session source and proceed without a ticket. Ask only when the session or scope is ambiguous, or the User requests a different session. If a named ticket's session cannot be found, ask the User for it.

3. Look for candidates for improvement in these categories.

- **Navigation**: how easy was it for the agent to find the right files? Are there hidden dependencies between files? Would a **navigation pointer** make it easier? _Use when_ the session took a long time to find a piece of information.
- **Automated checks**: are there automated checks that could catch errors the agent made? Linting, typing, tests, filesystem linters? Read the repo's own check command first (its `package.json`/build-tool `lint`/`check` scripts, its CI workflow), so a check that already exists but sits unwired or silently broken is the finding, not a reinvention. A repo with no **guardrail** (no pre-commit hook and no CI job running its lint/typecheck/test command) is itself a finding: an un-linted repo is a standing missed opportunity, not a neutral default. _Use when_ the agent made a mistake an automated check could have caught, or the repo has no guardrail at all.
- **Coding standards**: should the **reviewer agent** be given a new rule to enforce? Should an existing rule be removed or clarified? Classify the violation first: a **mechanical** one (a fixed syntactic pattern, a banned API, an import shape, a file-location rule) gets a deterministic check, full stop: a custom rule in the repo's own linter, a new pre-commit hook, or a new CI job, whichever the repo's language and existing guardrail make cheapest. Default to building the check over writing the rule. Reserve `CODING_STANDARDS.md` for genuine **judgement calls** (cross-file consistency, "matches the surrounding style," anything no guardrail could ever substitute for). _Use when_ the reviewer agent failed to catch a mistake.
- **Global AGENTS.md**: are there any steering instructions that should be moved to coding standards (or automated checks) instead? _Use when_ the AGENTS.md file is particularly large - in the repo OR the user's global scope.
- **Tool economy**: did the agent make expensive tool calls that could be streamlined? Is there any custom tooling (CLI's, MCP's) that is particularly token-inefficient? _Use when_ the agent made an expensive tool call.
- **No-ops**: look for instructions in steering files that don't modify the agent's behavior. _Use when_ the steering files are large and unwieldy.
- **Information access**: look for opportunities to increase the agent's access to information. Teeing dev server logs, readonly access to third-party services. _Use when_ a crucial piece of information was not available to the agent.

4. Write every candidate, most severe first, to the **handoff** (see [Handoff](#handoff)), then show the user its path and one line per candidate.

5. Change this repo's own Harness only when the user asks for it; that is an `improve-harness` request (`docs-harness/harness-constraints/0822-user-authority-operation-gate.md`).

6. In a consumer repository (git there does not track `docs-harness/`), ask the user whether to carry the handoff to the base Harness repo in a two-session loop. A yes authorizes local, unstaged, uncommitted drafts in both repositories; the user decides on them at the loop's end. On yes, read [LOOP.md](LOOP.md) and follow it. On no, the run ends with step 4's report.

## Handoff

The handoff carries the candidates back to the base Harness repo, where the user gives it to `improve-harness`. One run writes one file: `harness-handoff.md` in the folder of the first ticket the user named, or `docs-harness/harness-handoff.md` when the User asks to review a current session or explicitly chooses no ticket, listing every ticket reviewed. If the file exists, add a new section headed with this run's date; keep earlier sections.

The reader works in another repository and has none of this one, so every candidate stands on its own: quote the evidence it needs, give every number its source (a command and its output line, `path:line`, or the user's words), name files by path, and write `<REDACTED>` in place of every key, password, token, piece of personal data and product secret.

```markdown
# Harness handoff: <first ticket id and title>

## <YYYY-MM-DD HH:MM time zone>

Every claim was true when written and may have moved on: recheck it before acting.

- Repository: <name or remote>, revision <commit>
- Tickets: <path of each ticket folder>
- Sessions: <id or log path of each session read>

### 1. <candidate title>

- Category: <one of the step 3 categories>
- Severity: <high | medium | low>
- Evidence: <what happened, with quotes, paths and the source of each number, from the session and the ticket>
- Harness owner: <the Harness file, skill or script the change belongs in>
- Proposal: <the smallest change that would have prevented it>
- Scope: <Harness-wide, or this project only (its `docs-harness/project-constraints/`)>
```

## Reference

### Implementation vs Review

Remember that all work goes through two stages: implementation and review. The implementation agent has the most **context pressure**. They are responsible for exploration, writing code, and debugging failures.

The review agent has the least context pressure - it receives a diff, so no exploration needed. It often does not need to write code or debug.

This means that the review agent should be responsible for imposing coding standards, not the implementation agent.

### Files

You have access to several files in the repo:

- `CLAUDE.md`/`AGENTS.md`: these files are pushed to the context window of any agent working in this repo. They should be used incredibly sparingly, usually only for **navigation pointers** to other files.
- `CODING_STANDARDS.md`: this file is read during review, not implementation. Add **navigation pointers** to docs folders if the standards file gets more than 1,000 lines long. In this Harness, `AGENTS.md` points to `docs-harness/INDEX.md`, and rules live in `docs-harness/project-constraints/` (or the project's `CODING_STANDARDS.md` where it keeps one).
- Docs: use docs as references files, pointed to by other files. Look for existing docs before writing new ones.
- Skills: use skills for docs (since their description goes into the agent's context window), or for user-invoked commands. Follow the advice in the `writing-for-agents` skill.
