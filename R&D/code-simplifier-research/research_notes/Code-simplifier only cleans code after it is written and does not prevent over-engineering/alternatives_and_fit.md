# code-simplifier (anthropics/claude-plugins-official): alternatives and fit

Read 2026-12-05. Target commit `0222014e`. Harness baseline measured on `main` at
`0a80bbb` on 2026-12-05 with `git ls-files`. Sources: [agent] as in
product_and_architecture.md; [#075] = `docs-harness/harness-constraints/1120-work-shape-proof-completion.md`;
[#058] = `docs-harness/project-constraints/1115-unit-test-authority.md`;
[#009] = `docs-harness/harness-constraints/0822-user-authority-operation-gate.md`.

## 1. What are the closest alternatives?

### Takeaway
Three alternatives already sit next to this plugin. Claude Code's bundled `/simplify`
skill does the same job without hard-coded TS rules and is already available in this
session. The `pr-review-toolkit` plugin ships the identical prompt. The other studies of
this batch (for example andrej-karpathy-skills, superpowers) target behavior before
code is written, which this plugin does not.

### Cited Findings
- **Bundled `/simplify`**: listed in this session's skills as "Review the changed code for
  reuse, simplification, efficiency, and altitude cleanups, then apply the fixes. Quality
  only — it does not hunt for bugs". It is part of Claude Code, so no install is needed. — session skill list, 2026-12-05
- **pr-review-toolkit twin**: same body, longer description with three `<example>` blocks
  that tell the main agent to trigger it "automatically after completing a coding task". — `diff` on the clone; [twin file](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/plugins/pr-review-toolkit/agents/code-simplifier.md)
- **Batch siblings**: sessions `rnd-superpowers` and `rnd-karpathy-skills` run in parallel on
  2026-12-05; their results were not read for this note. — linked-sessions note

### Inferences
- Inference: for a Claude Code user, installing this plugin adds a second simplifier with
  worse defaults (TS rules, Opus cost) beside `/simplify`.

### Gaps
- The body of the bundled `/simplify` skill is inside Claude Code and was not read; the
  comparison uses its published description only.

## 2. Harness baseline and fit checks

### Takeaway
The Harness is a Markdown-heavy rules repository with no source code to simplify. The
plugin's main risk, rewriting Markdown it treats as code, hits this repository's main
file type. The Harness already owns the relevant rules: smallest coherent change (#075)
and no unit tests without User authority (#058).

### Cited Findings
- **Tracked files (2026-12-05)**: 650; by extension `md` 528, `html` 46, `py` 25, `yaml` 22,
  `json` 9, `ps1` 3. — `git ls-files` at `0a80bbb`
- **Skills**: 46 `SKILL.md` files = 23 skills mirrored in `.agents/skills/` and
  `.claude/skills/`. None is a code simplifier. — `git ls-files`
- **Overlap rule #075 L35-L36**: "Make the smallest coherent change; do not choose an
  undocumented default that expands product policy." — [#075](../../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md)
- **Overlap rule #075 L62**: "Claim the outcome only with executable or observable
  evidence" — the plugin's L48 claim fails this. — [#075](../../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md)
- **Overlap rule #058**: unit tests need User authority. — [#058](../../../../docs-harness/project-constraints/1115-unit-test-authority.md)
- **Hosts**: the Harness supports Claude Code, Codex, OpenCode and Antigravity
  (`utilizing-tools-claude|codex|opencode|agy` skills). The plugin covers Claude Code only.
- **Write surface**: no `AGENTS.md`, `CLAUDE.md`, hook or settings writes. Installing it
  changes the User's Claude Code plugin settings, which needs the User's yes (#009).
- **Session retrieval**: no hook; no effect on the search-worker gate or session-start reads.
- **Context load**: about 40 tokens per session (description); about 800 tokens per run.
- **License and governance**: Apache-2.0; Anthropic controls it; fixes depend on Anthropic.

### Inferences
- Inference: adopting the plugin would add no rule the Harness lacks, and its "standards
  from CLAUDE.md" line ignores `AGENTS.md`, where this Harness keeps its entry rules.

### Gaps
- The Harness was not searched for every phrase on over-engineering: the search-worker
  gate allows only named files, so this note relies on the constraint files loaded at
  session start.
