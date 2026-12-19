# Caveman (JuliusBrussee/caveman): product and architecture

Read 2026-12-06 at commit `c1b12c1` (2026-12-04, plugin version 5.1.0), shallow clone in
the session scratch folder. Sources: [README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md),
[SKILL](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/skills/caveman/SKILL.md),
[plugin.json](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/.claude-plugin/plugin.json),
[hooks README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/src/hooks/README.md),
[INSTALL](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/INSTALL.md),
[trim-2](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/docs/technical/trim-2.md),
[agent-wrapping](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/docs/technical/agent-wrapping.md),
[docs](https://docs.caveman.so/caveman) (read 2026-12-06 with curl; the page is server-rendered).

## 1. What is Caveman today?

### Takeaway
Caveman started in April 2026 as one output-style skill ("talk like caveman"). At `c1b12c1`
it is a product suite of six "rocks": the voice skill, a local proxy that compresses what the
agent reads, model routing ("Auto", needs a cloud account), "Blocks" (stored Code Mode
scripts), waste fixes (cache warming, `caveman learn`), and a compressed browser. A hosted
commercial "Caveman Cloud" and a desktop app ("Caveman Code") sit beside it. The repository
has 1,948 tracked files; the skill is a small part of it.

### Cited Findings
- **Six rocks, all on after the CLI install**: Say less, Read less, Auto, Blocks, Waste fixes, Browse. — [README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md) "Six rocks, one install"
- **Repository size**: 1,948 tracked files at `c1b12c1`; largest folders `proxy/` 476, `packages/` 474, `engine/` 299, `tests/` 117, `skills/` 63. — `git ls-files` on the clone, 2026-12-06
- **Two install paths**: `npx skills add JuliusBrussee/caveman -g` (skill only, "no proxy") and `npx @caveman-ai/cli@latest` (full CLI, Node.js 22.13+). — [README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md) "Install"
- **Hosted parts are commercial**: "Caveman Cloud, the hosted service, is separate commercial software." — [LICENSING.md](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/LICENSING.md)
- **Docs lag the README**: docs.caveman.so states the proxy cuts "33.2%" input tokens; the README at the same date states 16.3% input and 42.9% cost on a different 32-task run. — [docs](https://docs.caveman.so/caveman), [README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md)

### Inferences
- Inference: "Caveman" now names a vendor platform, not only a skill. An adoption decision must say which part.
- Inference: the voice skill is the only part small enough to read in full and copy as text.

### Gaps
- The desktop app "Caveman Code" and Caveman Cloud are not in the repository; not assessed.

## 2. How does the voice skill work, and what does it load?

### Takeaway
The voice is a 4,678-byte `SKILL.md` with nine rules, a "when to break the rules" list and a
pre-send check. It is explicitly built on ASD-STE100, the same base as this Harness's
"Plain / Controlled (STE-lite)" persona. It applies to chat only: anything persisted (code,
commits, docs, memory files) gets plain prose.

### Cited Findings
- **Rules**: answer first; kill ceremony; short words; articles optional, negations never; one idea per sentence with "ASD-STE100 is the floor: 20 words max, active voice"; payload verbatim; bounded tool-run status; user's language; never perform caveman. — [SKILL](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/skills/caveman/SKILL.md)
- **Break-the-rules list**: security warnings, irreversible actions, step order, confused user, anything persisted outside chat, harness status lines, questions to the user. — same file
- **Pre-send check**: delete an opener that announces the plan, delete a closer that recaps, verify every negation, code span, path, number and error. — same file
- **Size**: `skills/caveman/SKILL.md` is 4,678 bytes; the README says "The rules cost about 1,160 tokens of input" (self-reported). — clone `wc -c`, [README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md) "Say less"
- **22 skills ship in `skills/`**, with 4,004 characters of descriptions in total (about 1,000 tokens at 4 characters per token, an estimate). — clone, measured 2026-12-06
- **Modes**: `/caveman`, `/ultracave` (grunt), `/megacave` (Classical Chinese). — [README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md) "Pick your club"

### Inferences
- Inference: the rules overlap almost fully with the Harness persona; the new parts are the pre-send check, the bounded tool-status rule and the explicit break-the-rules list.

### Gaps
- Which of the 22 skills `npx skills add ... -g` installs was not determined; the `skills` CLI was not run.

## 3. What does it install or write (write surface)?

### Takeaway
The Claude Code plugin registers four hooks (SessionStart, SubagentStart, UserPromptSubmit,
SessionEnd) that inject the skill as hidden context, add a per-turn reminder and write state
files under `~/.claude/`. It also nudges Claude to offer a `statusLine` setup. The full CLI
goes much further: it writes `ANTHROPIC_BASE_URL` into `~/.claude/settings.json`, routes
Claude Code through a local proxy, and can write rule blocks into `AGENTS.md` and other repo
rule files.

### Cited Findings
- **Plugin hooks**: four `node` commands under `SessionStart`, `SubagentStart`, `UserPromptSubmit`, `SessionEnd`. — [plugin.json](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/.claude-plugin/plugin.json)
- **Hidden context and reminders**: SessionStart "Emits the active mode's skill ... as hidden SessionStart context", re-injected after compaction; UserPromptSubmit "Emits a small per-turn reinforcement reminder". — [hooks README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/src/hooks/README.md)
- **State files**: `~/.claude/.caveman-sessions/<id>.mode`, `.caveman-active`, `.caveman-history.jsonl` and others. — same file
- **Statusline nudge**: "Detects missing statusline config and emits setup nudge (Claude will offer to help)". — same file
- **Routing write**: `caveman setup --install` / `caveman enable` write "`ANTHROPIC_BASE_URL` and `_CLAUDE_CODE_ASSUME_FIRST_PARTY_BASE_URL` in `~/.claude/settings.json`". — [INSTALL](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/INSTALL.md) "Uninstall"
- **Remote Control lost while routed**: "A proxied session therefore cannot start Remote Control." — [agent-wrapping](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/docs/technical/agent-wrapping.md)
- **Repo rule files**: `--with-init` writes `.cursor/`, `.windsurf/`, `.clinerules/`, `.github/copilot-instructions.md`, `.opencode/AGENTS.md`, `AGENTS.md`; `caveman-blocks init` writes "rules and block index into this repo's AGENTS.md". — [INSTALL](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/INSTALL.md), [README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md) "Blocks"
- **`/caveman-compress` rewrites memory files** such as `CLAUDE.md` and keeps a backup; it sends the file to the model provider. — [README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md) "Smaller rocks", "Privacy"

### Inferences
- Inference: the plugin writes only to the user's Claude config folder; the CLI writes global settings and, with flags, repository rule files. Both need explicit User authority under #009.

### Gaps
- No hook or installer was run, so actual file writes on this machine were not observed.

## 4. Does it touch what the agent reads (session retrieval)?

### Takeaway
The skill does not block or reroute Read or Grep. The proxy does: in its default `compress`
mode it rewrites every live `tool_result` block, including Claude Code Read output, keeping
the lines it scores as relevant to the current ask. Originals stay on disk and the agent can
fetch them with `caveman_retrieve`, but the model sees the trimmed block first.

### Cited Findings
- **Proxy prunes tool results**: "Prunes `tool_result` blocks", on Anthropic, OpenAI, Azure, OpenAI-compatible and Gemini requests. — [trim-2](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/docs/technical/trim-2.md)
- **Query-driven line selection**: each block is scored against a query from the tool call's `file_path`, `pattern`, `command` and the preceding human ask; on the default levels trim-2 runs "best-of on line-oriented text, logs, diffs, terminal and search output". — same file, "How the proxy uses it"
- **Read gutter handled**: test `TestClaudeReadGutterIndent` covers "Claude Code's `N→` read gutter". — same file
- **Escape hatches**: "continue" or a whole-file review ask keeps everything; "A `tool_result` that answers the agent's own `caveman_retrieve` call is never compressed." — same file

### Inferences
- Inference: under the proxy, the mandatory session-start reads (INDEX, constraints, PERSONA) could reach the model trimmed to the lines that match the first ask. That conflicts with INDEX's rule to read every listed file in full.

### Gaps
- Whether Markdown Read output is classed as "line-oriented text" or "config" was not traced in Go code; not run.

## 5. Host coverage

### Takeaway
Caveman supports all four Harness hosts, with different depth: Claude Code (plugin with hooks),
Codex (plugin and SessionStart hook), OpenCode (native plugin plus a fenced `AGENTS.md`
block), Antigravity (CLI plugin; IDE skills only).

### Cited Findings
- **Codex**: `.codex/hooks.json`, `.codex/codex-sessionstart.js`, `plugins/caveman/.codex-plugin/plugin.json` in the tree. — clone file list
- **OpenCode**: "Native plugin in `$OPENCODE_CONFIG_DIR/plugins/caveman/` plus a fenced `AGENTS.md` block"; subagents get fixed rules, so "stop caveman" does not switch them off. — [skills-hooks-and-plugins](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/docs/technical/skills-hooks-and-plugins.md), [INSTALL](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/INSTALL.md)
- **Antigravity**: CLI via `agy plugin install`; IDE and 2.0 "copy skills only", no auto-start. — [INSTALL](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/INSTALL.md)
- **Windows**: `install.ps1` and `caveman-statusline.ps1` ship; plugin hooks convert `/c/` paths for Git Bash. — clone, [plugin.json](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/.claude-plugin/plugin.json)
- **Headless sessions start off**: `claude -p` and SDK sessions get nothing injected until `/caveman`. — [hooks README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/src/hooks/README.md)

### Inferences
- Inference: on OpenCode the install writes a global `AGENTS.md` block that every session loads, which the Harness does not control.

### Gaps
- No host install was tested.
