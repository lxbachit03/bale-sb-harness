# Boring Engineering (alvindemesadev/boring-engineering): product and architecture

Read 2026-12-05 at commit `34dae8c` (2026-08-26). Sources: [SKILL] = [SKILL.md@34dae8c](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/SKILL.md), [README] = [README.md@34dae8c](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/README.md), [TREE] = [decision-tree.md@34dae8c](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/assets/decision-tree.md). Clone: `git clone --depth 1` into the session scratch folder; no script run.

## 1. What it is and what it ships

### Takeaway
The target is one Agent Skills `SKILL.md` (122 lines, 764 words, 5,318 bytes) plus eight on-demand Markdown files in `references/`, `examples/` and `assets/` (3,435 words, 26,041 bytes). It ships no code, hook, MCP server or installer. The benchmark folder holds Node and PowerShell harness scripts, but they are not part of the installed skill.

### Cited Findings
- **Files**: 37 tracked files: `SKILL.md`, `README.md`, `LICENSE`, `assets/decision-tree.md`, `references/{decision-framework,kiss,yagni,dry}.md`, `examples/{bad-abstractions,good-abstractions,before-after}.md`, and `benchmarks/` (26 files). Measured with `git ls-files` and `wc` on 2026-12-05. — [TREE at commit](https://github.com/alvindemesadev/boring-engineering/tree/34dae8cd569039f544c34f9553ff33a45a6ce70f)
- **Frontmatter**: `name: boring-engineering`, `license: MIT`, `metadata.version: "1.1.0"`, `compatibility: ... Claude Code, Kiro, Cursor, GitHub Copilot, VS Code`. — [SKILL] lines 1–8
- **Install** is a manual copy: `mkdir -p .claude/skills/boring-engineering` and `cp SKILL.md`, optionally `references/` and `assets/`. Option 2 is `curl -O` of raw `SKILL.md` from `main` (unpinned). — [README] lines 63–161
- **Activation** is automatic via the description; "no slash command or explicit invocation needed". — [README] line 167

### Inferences
- Inference: the write surface is only the skill folder the User copies. The target itself writes nothing.
- Inference: the `curl` from `main` install path is unpinned; a pinned copy at `34dae8c` avoids drift.

### Gaps
- None for this sub-question.

## 2. How the gate works

### Takeaway
The skill is a sequential decision gate: Requirement filter (YAGNI), Reuse check, Simplicity check (KISS, "name the built-in"), Abstraction check (three questions), then a Final Review checklist. The README calls it a "4-step decision system", but the skill text has five steps; Step 5 is the review checklist. A "When Complexity Is Allowed" list protects security, validation, error handling, reliability, measured performance and existing conventions.

### Cited Findings
- **Step 1**: "is this explicitly required by the current task or an explicit stakeholder requirement? NO → Do not build it. Stop." Default when uncertain: do not build. — [SKILL] lines 14–21
- **Step 2**: "Search the codebase before implementing. Prefer extending an existing solution over creating a parallel one." — [SKILL] lines 23–30
- **Step 3**: "name the standard library or platform feature that already does it ... Hand-rolling a built-in is a defect"; prefer direct, flat, explicit, inline-when-used-once, compact; "existing project conventions win". — [SKILL] lines 32–51
- **Step 4** runs only when a shared utility, base class or abstraction is introduced. All three must be YES: logic already in multiple real places; all places need the same change; nameable without "and"/"or". — [SKILL] lines 53–63
- **Step 5** checklist: built-in replaceable? name/signature as asked? "Did I add anything the current requirement did not ask for?" abstraction without evidence? — [SKILL] lines 67–76
- **Output rule**: "Solution code first. Then at most three short lines ... Do not narrate which check fired." — [SKILL] lines 80–82
- **Avoid list** includes patterns for single use, config with one known value, premature optimisation, excessive file splitting, large layers for three-line features. — [SKILL] lines 84–94
- **Complexity allowed** for security, validation and error handling, accessibility, measured performance, reliability, "Existing project architecture and conventions", explicit requirements. — [SKILL] lines 96–106
- **Not covered by the text**: a search of `SKILL.md`, `references/`, `examples/`, `assets/` for test, refactor, unrelated, diff, scope and clarify found no rule on unrequested tests, drive-by refactors of untouched code, minimal diff, or asking the User when the requirement is unclear. The only test mention is "Test code has more tolerance for duplication". — [dry.md line 58](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/references/dry.md)

### Inferences
- Inference: the gate is strong against new structures (factories, config, layers) and weak against changes to existing code that the task did not ask for, because no step names that case. Step 5's "Did I add anything" is the only partial net.
- Inference: the "existing project architecture and conventions" exemption lets a project rule such as "write unit tests for handlers" override YAGNI, so the skill does not stop unrequested tests in such a project.
- Inference: the output rule (three lines after the code) conflicts with Harness completion reporting, which requires checks run and proof not attempted ([#075](../../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md)).

### Gaps
- Whether a real agent runs the steps as written, rather than reading them once, is not determinable from static text.

## 3. Hosts and context load

### Takeaway
It uses the Agent Skills format, so any host that reads `SKILL.md` folders can load it. The description is 497 characters (about 120 tokens) loaded every session; the body (about 1.3k tokens) loads on activation; references load on demand. The trigger is broad: any feature, refactor, review or design task.

### Cited Findings
- **Host table** lists Claude Code, Kiro, Cursor, Copilot, Codex (`.codex/skills/`), Gemini CLI, OpenCode, Windsurf, Goose, Roo, Amp; Antigravity is not listed. — [README] lines 87–100
- **Description** (line 3, 497 bytes measured with `wc -c`): "Use when the user asks to implement a feature, add an abstraction, refactor code, review a design ... Do not use for deployment, infrastructure configuration, or debugging runtime errors". — [SKILL] line 3
- **Self-reported** discovery cost "~100 tokens". — [README] line 31

### Inferences
- Inference: token figures are byte counts divided by about 4; not measured with a tokenizer.
- Inference: because the description matches almost every coding request, the body would load in most coding sessions.

### Gaps
- Behaviour on Antigravity is not documented.
