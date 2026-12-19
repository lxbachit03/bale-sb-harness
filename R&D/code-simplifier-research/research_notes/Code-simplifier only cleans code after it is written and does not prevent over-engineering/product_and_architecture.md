# code-simplifier (anthropics/claude-plugins-official): product and architecture

Read 2026-12-05. Marketplace commit `0222014ee4c005916dd3662a736fa3d0409b89ab` (2026-12-04).
Sources: [agent] = `plugins/code-simplifier/agents/code-simplifier.md` at that commit
(<https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/plugins/code-simplifier/agents/code-simplifier.md>);
[manifest] = `plugins/code-simplifier/.claude-plugin/plugin.json` at that commit;
[marketplace] = `.claude-plugin/marketplace.json` at that commit, lines 1061-1070.

## 1. What does the plugin ship?

### Takeaway
The plugin is one Claude Code subagent definition and nothing else. It has no skill,
command, hook, MCP server, script or README. The whole product is a 52-line prompt of
3,181 bytes that tells a subagent to refine recently modified code without changing
behavior.

### Cited Findings
- **Three files**: `.claude-plugin/plugin.json`, `agents/code-simplifier.md`, `LICENSE`
  (Apache-2.0). No README at the pinned commit; a README PR (#7126) is closed. — clone listing; [#7126](https://github.com/anthropics/claude-plugins-official/issues/7126)
- **Manifest**: name `code-simplifier`, version `1.0.0`, author Anthropic. — [manifest](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/plugins/code-simplifier/.claude-plugin/plugin.json)
- **Marketplace entry**: category `productivity`, source `./plugins/code-simplifier`. — [marketplace](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/.claude-plugin/marketplace.json#L1061-L1070)
- **Agent frontmatter**: `model: opus`; no `tools` key, so the subagent inherits the
  session's tools, including Edit and Write. — [agent L1-L5](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/plugins/code-simplifier/agents/code-simplifier.md#L1-L5)
- **Five rules** (agent L11-L41): Preserve Functionality; Apply Project Standards "from
  CLAUDE.md"; Enhance Clarity; Maintain Balance; Focus Scope on code "recently modified
  or touched in the current session". — [agent L11-L41](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/plugins/code-simplifier/agents/code-simplifier.md#L11-L41)
- **Hard-coded JS/TS standards** (agent L15-L20): ES modules with import sorting, `function`
  keyword over arrow functions, explicit return types, React Props types, avoid try/catch. — [agent L13-L20](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/plugins/code-simplifier/agents/code-simplifier.md#L13-L20)
- **Self-check without a check** (agent L43-L50): step 4 "Ensure all functionality remains
  unchanged" names no test, build or type check. — [agent L43-L50](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/plugins/code-simplifier/agents/code-simplifier.md#L43-L50)
- **Proactive wording** (agent L52): "You operate autonomously and proactively, refining
  code immediately after it's written or modified without requiring explicit requests." — [agent L52](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/plugins/code-simplifier/agents/code-simplifier.md#L52)

### Inferences
- Inference: L52 sits in the subagent's own prompt, which the main agent does not read
  when it decides to delegate. The short description (172 characters) does not say
  "use proactively", so automatic delegation depends on the main model's judgment.
- Inference: the agent edits files directly. It is a post-write rewrite step, not a gate
  that runs before code is written.

### Gaps
- Claude Code's exact delegation rule for plugin agents without "proactively" in the
  description was not tested (static study, no install).

## 2. What does it write, what does it load, which hosts?

### Takeaway
Installed, it adds one subagent entry to Claude Code. It writes no settings, rule file,
hook or `CLAUDE.md`. When invoked it edits source files in place. It runs only on Claude
Code; other hosts would need the prompt copied by hand.

### Cited Findings
- **Write surface**: none at install beyond Claude Code's own plugin registry; at run time
  it edits the files it simplifies (it inherits Edit/Write, agent L1-L5). — [agent](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/plugins/code-simplifier/agents/code-simplifier.md#L1-L5)
- **Context load**: the description is 172 characters (about 40 tokens) in every session's
  agent list; the 3,181-byte body (about 800 tokens) loads only in the subagent. — measured on the clone, 2026-12-05
- **Session retrieval**: the plugin adds no hook, so it cannot block Read, Grep or the
  session-start reads. — clone listing
- **Data**: no network call, no MCP. Model `opus` means each run costs an Opus subagent. — [agent L4](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/plugins/code-simplifier/agents/code-simplifier.md#L4)
- **Hosts**: the plugin format is Claude Code's. No Codex, OpenCode or Antigravity build
  is shipped. — [marketplace README](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/README.md)
- **Not installed here**: `claude plugin list` on 2026-12-05 shows `cache-watch`, `postman`
  (disabled), `warp` (disabled) and synced plugins, not `code-simplifier`. — local command

### Inferences
- Inference: the content scope is "recently modified code", but "code" is not defined.
  Users report it rewrites Markdown prompts (see the maturity note, #297). In this
  Harness, 528 of 650 tracked files are Markdown, so that gap matters.

### Gaps
- The token figure is a 4-characters-per-token estimate, not a tokenizer count.
