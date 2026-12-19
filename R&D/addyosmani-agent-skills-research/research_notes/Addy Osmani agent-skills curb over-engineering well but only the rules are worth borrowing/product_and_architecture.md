# Agent Skills (addyosmani/agent-skills): product and architecture

Read 2026-12-05 at commit `57d90c8` (v0.6.19, committed 2026-12-02). Sources: [repo@57d90c8](https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488) (files read from a `git clone --depth 1` in the session scratch folder), [README](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/README.md).

## 1. What it is and what it ships

### Takeaway
A Markdown-only skill pack: 26 `SKILL.md` workflows, 10 slash commands, 5 reviewer personas, 8 shared checklists, 3 opt-in hook sets and a Node eval/lint toolchain for its own CI. It organises an agent's work by lifecycle phase (Define, Plan, Build, Verify, Review, Ship). Nothing runs at install time on Claude Code; the skills are text the host loads.

### Cited Findings
- **290 tracked files** at the pinned commit (`git ls-files`, 2026-12-05). — [repo@57d90c8](https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488)
- **26 skills** under `skills/` ("25 lifecycle skills plus the `using-agent-skills` meta-skill"). — [README](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/README.md)
- **10 commands**: `/spec /plan /build /test /constraints /review /webperf /a11y /code-simplify /ship`, each a thin wrapper that says "Invoke the agent-skills:<skill> skill" plus a checklist. Each Claude command has `disable-model-invocation: true`. — [.claude/commands/code-simplify.md:1-6](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/code-simplify.md)
- **Claude plugin manifest** declares only `commands` and `skills`; no `hooks`, no MCP server. — [.claude-plugin/plugin.json](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude-plugin/plugin.json)
- **Session-start hook is not wired**: "Not wired by the plugin: hosts that already route skills from their descriptions (Claude Code, Codex CLI) would run a second router". — [hooks/session-start.sh:4-8](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/hooks/session-start.sh)

### Inferences
- Inference: on Claude Code the plugin adds skill descriptions to every session and nothing else automatic.

### Gaps
- None for this sub-question.

## 2. Write surface (what lands in a repository or machine)

### Takeaway
The plugin itself writes nothing outside the host's plugin cache. The skills, when followed, write planning files, commit per task, and two optional hooks need hand-edited `.claude/settings.json`. One of those hooks (`simplify-ignore`) rewrites source files on disk on every `Read`.

### Cited Findings
- **`/build` commits per task** ("Commit with a descriptive message"; in auto mode "make one commit per task"), and auto mode writes `tasks/plan.md` and commits it. — [.claude/commands/build.md:25,34-36](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/build.md)
- **`/build auto` requires `SPEC.md`** (or `SPEC-<change>.md`, `docs/SPEC.md`, `spec/`) and stops when none exists. — [build.md:32](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/build.md)
- **`simplify-ignore` hook**: `PreToolUse Read` "Backs up file, replaces blocks with `BLOCK_<hash>` placeholders in-place"; restores on `PostToolUse Edit|Write` and `Stop`; backups in `.claude/.simplify-ignore-cache/`. Setup is a manual `.claude/settings.json` edit. — [hooks/SIMPLIFY-IGNORE.md](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/hooks/SIMPLIFY-IGNORE.md)
- **Known limitation, self-reported**: after a crash, "files on disk may still have `BLOCK_<hash>` placeholders". — [SIMPLIFY-IGNORE.md, Crash recovery](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/hooks/SIMPLIFY-IGNORE.md)
- **`sdd-cache` hook** caches `WebFetch` results and revalidates with `If-None-Match`; also a manual settings edit. — [hooks/SDD-CACHE.md](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/hooks/SDD-CACHE.md)

### Inferences
- Inference: `simplify-ignore` would change what the Harness's mandatory session-start reads see (it intercepts every `Read`), and leaves modified files after a crash. It must stay off in this repository.

### Gaps
- Hook scripts were read only in part; none was run.

## 3. Hosts and context load

### Takeaway
All four Harness hosts are covered by native packaging. On Claude Code, 26 skill descriptions load into every session; measured at 10,763 characters, about 2.7k tokens (estimate at 4 characters per token). The full skill bodies total 364,301 bytes and load only on use.

### Cited Findings
- **Claude Code**: marketplace `addy-agent-skills`, plugin `agent-skills`. **Codex**: `.codex-plugin/plugin.json` (Codex CLI v0.122+). **OpenCode**: `.opencode/skills` plus a project `AGENTS.md`. **Antigravity**: `agy plugin install`; "legacy command TOMLs are reported as converted but their wrapper commands are not discoverable" in affected releases. — [README](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/README.md)
- **Description size**: `grep "^description:" skills/*/SKILL.md | wc -c` = 10,763; `wc -c skills/*/SKILL.md` = 364,301 (scratch clone, 2026-12-05). — [skills/](https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488/skills)
- **Command bodies**: 21,007 bytes across 10 `.claude/commands/*.md`, all `disable-model-invocation: true`. — [.claude/commands/](https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands)

### Inferences
- Inference: `disable-model-invocation` keeps command descriptions out of the model's list, so the per-session cost is the skill descriptions only.

### Gaps
- Token figure is a character-based estimate, not a tokenizer count.
