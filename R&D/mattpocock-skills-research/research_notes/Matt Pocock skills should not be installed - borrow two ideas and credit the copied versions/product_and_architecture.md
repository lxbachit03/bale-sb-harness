# Matt Pocock's skills (mattpocock/skills): product and architecture

Read 2026-12-05. Commit `4536c43243015826ff5a107fa6379f3f2419ae6c` (2026-12-05 07:40 UTC),
plugin version 1.3.2. Sources: [page] = https://www.aihero.dev/skills (browser read,
signed out, 2026-12-05); [repo] = https://github.com/mattpocock/skills; [B] =
`https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c`
(files at the pinned commit, read from a `git clone --depth 1` in the session scratch
folder; nothing was installed or run).

## 1. What the page actually offers

### Takeaway
The page is a landing page for one GitHub repository, `mattpocock/skills`, plus a
seven-lesson email course that needs a name and email. It is not a course of its own
and not a separate product. The repository ships 27 promoted skills as one Claude Code
plugin, `mattpocock-skills`, and as editable files through `npx skills`.

### Cited Findings
- **Page content**: title "AI Skills for Real Engineers"; install commands
  `npx skills@latest add mattpocock/skills` and `claude plugins install mattpocock-skills`;
  "Claude Code · Cursor · Codex · Copilot · 27 skills · MIT"; skills grouped in six
  sections (Getting Started, Main Flow, Shaping, Engineering, Productivity, Reference). — [page]
- **Email course**: "This is a seven-lesson email course", with a First Name and Email
  form. It was not joined (it collects personal data). — [page]
- **Counter**: the page shows "339,980" under a "GITHUB STARS" heading next to a "Total
  skill installs" label; the layout makes the label ambiguous. The GitHub API gave
  339,989 stars at read time, so the figure is the star count. — [page],
  [api](https://api.github.com/repos/mattpocock/skills)
- **Changelog on page**: v1 (2026-06-18, self-reported "63% Token Reduction"), v1.1
  (2026-07-08), v1.2 (2026-08-05, Claude Code plugin), v1.3 (2026-10-05). — [page]
- **Plugin manifest**: `name: mattpocock-skills`, `version: 1.3.2`, `license: MIT`, a
  `skills` array of 27 paths (20 under `skills/engineering/`, 7 under
  `skills/productivity/`). No hooks, MCP servers, commands or agents are declared. —
  [B/.claude-plugin/plugin.json](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/.claude-plugin/plugin.json)
- **Repo layout**: 40 `SKILL.md` files in total; the 13 outside the plugin sit in
  `misc/` (frozen), `in-progress/` (beta) and `deprecated/`. — [B/CLAUDE.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/CLAUDE.md)

### Inferences
- Inference: the research target is the repository at the pinned commit; the page adds
  only marketing, the changelog and the email funnel.

### Gaps
- The email course content was not read, because joining needs personal data.

## 2. How the skills work

### Takeaway
Each skill is a plain Markdown `SKILL.md` with optional sibling reference files and an
`agents/openai.yaml` for Codex. Skills are either user-invoked
(`disable-model-invocation: true`, 16 of 27) or model-invoked (11 of 27). Skills call
each other by naming the Skill tool. Most engineering skills assume an issue tracker
and a per-repo setup that the user-invoked `setup-matt-pocock-skills` writes.

### Cited Findings
- **Invocation split**: user-invoked skills set `disable-model-invocation: true` and
  `policy.allow_implicit_invocation: false`; model-invoked skills keep a trigger-rich
  description. Dependencies are written as "Call the Skill tool with ...". —
  [B/.agents/invocation.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/.agents/invocation.md)
- **Model-invoked set (11)**: diagnosing-bugs, tdd, prototype, research,
  domain-modeling, codebase-design, code-review, pr, wizard, grilling,
  writing-for-agents. Their `name` and `description` lines total 2,497 bytes; all 27
  total 4,746 bytes (measured 2026-12-05 from the frontmatter at the pinned commit). —
  [B/skills](https://github.com/mattpocock/skills/tree/4536c43243015826ff5a107fa6379f3f2419ae6c/skills)
- **Main flow**: `grill-with-docs` → `to-spec` → `to-tickets` → `implement` →
  `code-review` → `retro`; `to-spec` publishes the spec "to the project issue tracker"
  and tells the user to run `/setup-matt-pocock-skills` when the tracker is unknown. —
  [B/skills/engineering/to-spec/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/to-spec/SKILL.md)
- **Setup writes the repo**: `setup-matt-pocock-skills` edits `CLAUDE.md` (else
  `AGENTS.md`) to add an `## Agent skills` block, and writes `docs/agents/issue-tracker.md`,
  `docs/agents/triage-labels.md` and domain-doc config; it may run `git init` and
  `git remote add origin`. —
  [B/skills/engineering/setup-matt-pocock-skills/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/setup-matt-pocock-skills/SKILL.md)
- **Other writes**: `research` saves a Markdown file "where the repo already keeps such
  notes"; `handoff` writes to the OS temp folder; `to-questionnaire` writes
  `to-questionnaire-<slug>.md` in the current directory; `domain-modeling` creates
  `GLOSSARY.md` and `docs/adr/` lazily. — [B/skills/engineering/research/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/research/SKILL.md),
  [B/skills/productivity/handoff/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/productivity/handoff/SKILL.md),
  [B/skills/productivity/to-questionnaire/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/productivity/to-questionnaire/SKILL.md),
  [B/skills/engineering/domain-modeling/SKILL.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/domain-modeling/SKILL.md)
- **Subagents**: `research`, `code-review`, `grilling` and `implement-spec` dispatch
  subagents "with a fresh context window". — [B/CLAUDE.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/CLAUDE.md)
- **Name collisions accepted by design**: renaming to avoid harness built-ins
  (`/code-review`, `/research`, `/prototype`) is out of scope; users reach the plugin's
  copy as `/mattpocock-skills:<name>`. —
  [B/.out-of-scope/harness-name-collisions.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/.out-of-scope/harness-name-collisions.md)

### Inferences
- Inference: the always-loaded cost of the plugin in Claude Code is about 2.5 KB of
  descriptions (roughly 600–700 tokens) for the model-invoked skills, assuming Claude
  Code hides user-invoked descriptions from the model.
- Inference: the skills are designed for a code product tracked in GitHub or GitLab
  issues. Several (to-spec, to-tickets, triage, wayfinder, implement-spec, code-review)
  stop or degrade without that setup.

### Gaps
- Token count of the descriptions was estimated from bytes, not measured with a tokenizer.

## 3. Hosts and install routes

### Takeaway
Claude Code installs the plugin from the official marketplace with auto-update. Codex
and Copilot install from the repo's own marketplace. Gemini CLI and other agents copy
files through their installers or `npx skills`. The README warns against installing
both a plugin and `npx skills` files.

### Cited Findings
- **Routes**: Claude Code `claude plugin install mattpocock-skills@claude-plugins-official`
  ("Updates itself by default"); Codex `codex plugin marketplace add mattpocock/skills`;
  Copilot needs a one-time `~/.copilot/settings.json` edit with `"autoUpdate": true`;
  `npx skills@latest add mattpocock/skills -a <agent>` for cursor, opencode, devin,
  windsurf, amp, pi; "installing both gives you every skill twice". —
  [B/README.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/README.md)
- **Official listing pins a SHA**: "the sha is pinned, so a release reaches installed
  users when that pin moves" (verified by the author on Claude Code 2.1.222,
  2026-08-05; self-reported). — [B/.agents/adr/0002-ship-as-a-claude-code-plugin.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/.agents/adr/0002-ship-as-a-claude-code-plugin.md)
- **Antigravity**: not named in the README or on the page. — [B/README.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/README.md), [page]

### Inferences
- Inference: OpenCode is covered only through `npx skills` (manual updates);
  Antigravity coverage is not documented.

### Gaps
- No install was run, so install behaviour on Windows was not observed.
