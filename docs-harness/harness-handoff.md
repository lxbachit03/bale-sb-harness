# Harness handoff: current-session retrospective

## 2026-12-19 22:25 Asia/Bangkok

Every claim was true when written and may have moved on: recheck it before acting.

- Repository: BaleSBH, `D:\repos\harness-repos\bale-sb-harness`, revision `b764fca` on `main`.
- Tickets: none; the User asked to review the current session. No ticket folder was named.
- Sessions: current ChatGPT conversation; no local session log file is available.

### Finding counts by area

- Navigation: 0. Original target `AGENTS.md` and `docs-harness/INDEX.md` files were available in each pre-copy commit.
- Automated checks: 0. Existing checks cover structure and links; domain identity is a judgment call.
- Coding standards: 0.
- Global AGENTS.md: 1. No instruction preserves an existing domain Harness identity during a Base import.
- Tool economy: 0. The rough link count was corrected with a path-aware audit and did not reveal another persistent tool gap.
- No-ops: 0.
- Information access: 0. The original target guidance was recoverable from Git history.
- Memory location: 0.

### 1. Preserve domain identity during Base imports

- Category: Global AGENTS.md
- Severity: high
- Evidence: Before identity repair, all four imported README files began with `# Base Harness Repository`; for example, `git -C "harness-vault/10 - Harnesses/SDH" show 4483412:README.md` returned that heading. The User then corrected the outcome: “mỗi harness repo phải có một cái ý nghĩa riêng và có một cái harness riêng chứ không phải là copy nguyên cái harness từ base harness repo qua, sang hết luôn”. Each repo required a follow-up to restore its own `AGENTS.md`, `README.md`, `docs-harness/INDEX.md`, and `BALE.json`.
- Harness owner: root `AGENTS.md`, domain/import guidance.
- Proposal: When importing shared Base material into existing Harnesses, read and preserve each target's domain purpose, boundaries, routing and BALE contract. Merge common tools and rules while retaining each repo's distinct identity; verify those identity surfaces after the import.
- Scope: Harness-wide.

### 2. Use the no-ticket handoff for a clearly identified current session

- Category: Rules
- Severity: medium
- Evidence: `.agents/skills/harness-retro/SKILL.md:24` says “If the user names no ticket, ask which.” Its Handoff section at line 44 also provides `docs-harness/harness-handoff.md` for a no-ticket run. After being asked for a ticket, the User clarified: “vậy dùng dùng skill harness-retro để nhìn lại và tự cải thiện đi”, referring to the current session.
- Harness owner: `.agents/skills/harness-retro/SKILL.md`, retrospective intake.
- Proposal: If the User asks to retro the current session and names no ticket, use the current conversation as session evidence and write the no-ticket handoff. Ask only when the session or scope cannot be identified, or the User requests a different session.
- Scope: Harness-wide.

[Harness index](INDEX.md)
