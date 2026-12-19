# Lean 4 proof guidance fits projects with an existing Lean workload

Read on 2026-12-13. The primary checkout is `leanprover/skills` at commit `7d3da0282e7b724b07620e45cf212f2e05e19334`. The alternative checkout is `cameronfreer/lean4-skills` at commit `3f913c66251b8712bb58e6ce83a453fa96e3f94f`. Sources are the [official Lean skills repository](https://github.com/leanprover/skills), its [pinned proof skill](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/skills/lean-proof/SKILL.md), the [Lean 4 workflow pack](https://github.com/cameronfreer/lean4-skills), and its [pinned core skill](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/skills/lean4/SKILL.md).

## 1. The official Lean skill is a small, host-portable proof method

### Takeaway

`leanprover/skills` is a collection from the Lean project organization. The most useful entry for this Harness is `lean-proof`, a 93-line instruction-only skill. It teaches one tactic at a time, error-priority ordering, hardest-case-first work, cleanup, and a final no-`sorry` check. It has no hook, helper runtime, MCP server, or automatic write path in the checked-out skill.

### Cited Findings

- **Scope** — The repository lists nine skills for proofs, setup, bisection, MWE creation, Lean/Mathlib PRs, builds, reviews, and nightly testing. — [official README](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/README.md)
- **Proof behavior** — `lean-proof` requires diagnostics after each tactic, prioritizes syntax and type errors, and says not to report completion with `sorry` or diagnostics. — [pinned `lean-proof/SKILL.md`](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/skills/lean-proof/SKILL.md)
- **Distribution** — The README documents Claude Code, Gemini CLI, Codex CLI, and a generic clone-and-point path. — [official installation section](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/README.md#installation)
- **License and public maturity** — GitHub showed Apache-2.0, 96 stars, 5 forks, and 13 commits on 2026-12-13. — [repository page](https://github.com/leanprover/skills)

### Inferences

- `lean-proof` has a small text footprint, measured in [the comparison](comparison.md). It should remain dormant unless a Lean task appears.
- `lean-setup`, `lean-bisect`, and `lean-mwe` are useful later, but their shell workflows can clone repositories, create files, install toolchains, or edit test fixtures. They need explicit task scope in this Harness.

### Gaps

- The only [test fixture](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/skills/lean-proof/tests/example.yaml) in these skills asks for the time of day. It gives no evidence of proof quality. No test suite was run.
- OpenCode and Antigravity are not named in the official README. Their compatibility through generic Agent Skills is therefore not established by this source.

## 2. `cameronfreer/lean4-skills` offers more workflow coverage at a larger integration cost

### Takeaway

The alternative is a broad workflow pack with 12 commands, references, wrappers, subagents, and a native Codex plugin. It covers drafting, formalization, proof repair, disproof, review, refactoring, golfing, diagnosis, and checkpoints. It is stronger for an actual Lean project, but its hooks and runtime are a poor default for the current Harness until separately isolated.

### Cited Findings

- **Capabilities** — The README lists draft, formalize, autoformalize, prove, autoprove, disprove, checkpoint, review, refactor, golf, learn, and diagnose workflows. — [workflow table](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/README.md#workflows)
- **Host adapters** — The pinned plugin includes a Codex manifest with SessionStart, UserPromptSubmit, and Bash PreToolUse hooks. — [Codex plugin manifest](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/.codex-plugin/plugin.json) and [hook configuration](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/hooks/codex-hooks.json)
- **Write and permission surface** — The installation guide says the native plugin injects absolute helper paths and registers advisory hooks. It also says the Bash hook is not a security boundary, and the `checkpoint` workflow can commit. — [Codex installation guide](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/INSTALLATION.md#openai-codex-cli) and [plugin README](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/README.md)
- **Windows** — The full helper runtime requires a POSIX-compatible shell. The guide recommends WSL or Git Bash on Windows, while its Tier-1 skill-only copy can avoid scripts. — [portability notes](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/INSTALLATION.md#portability-notes)
- **License and public maturity** — GitHub showed MIT, 520 stars, 52 forks, 590 commits, 18 issues, and 7 pull requests on 2026-12-13. — [repository page](https://github.com/cameronfreer/lean4-skills)

### Inferences

- The alternative can supply design ideas for proof-cycle checkpoints, read-only review, and scoped guardrails. Installing its hooks into this Harness would overlap with existing session retrieval and permission owners.
- Its documented Claude, Codex, Gemini/Antigravity, OpenCode, and other host paths are broader than the official pack, but the README marks non-native host setup as documented rather than CI-tested.

### Gaps

- I did not run its hooks, wrappers, Lean, or MCP server. Runtime behavior on this Windows checkout is therefore unverified.
- The pack’s empirical improvement numbers and workflow claims are self-reported in `TESTING.md`. No independent comparison was established here.

## 3. The current Harness has no Lean project and has a strict mirrored-skill route

### Takeaway

The baseline supplied for this study is 1,121 tracked files, 814 Markdown files, 48 Python files, 34 canonical skills plus 34 mirrored skills, and no tracked `.lean`, `.tla`, `.v`, or `.smt2` files. The current Harness therefore has no immediate Lean proof workload. A copied skill would add dormant context and a maintenance obligation without proving value.

### Cited Findings

- **Harness baseline** — The coordinator measured 1,121 tracked files, 814 Markdown files, 48 Python files, 34 `.agents/skills` `SKILL.md` files, 34 mirrored `.claude/skills` files, and no tracked formal-method source files on 2026-12-13. This is a local measurement. — [Harness repository](../../../../README.md)
- **Skill mirror rule** — This repository’s `harness-check` requires `.agents/skills` and `.claude/skills` to be byte-identical. — [local `harness-check/SKILL.md`](../../../../.agents/skills/harness-check/SKILL.md)
- **Session policy** — Harness session retrieval is routed through `docs-harness/INDEX.md`. Ordinary read-only research does not authorize installation, hooks, or external configuration changes. — [local task-authority constraint](../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md)

### Inferences

- A bounded pilot should read the official `lean-proof/SKILL.md` from an isolated directory. It should not add plugin manifests, hooks, helper scripts, MCP configuration, or `lean-setup`.
- The pilot should use a disposable Lean project outside the Harness, then measure activation, proof completion, no-`sorry` reporting, link checks, and `harness-check` mirror parity.

### Gaps

- No product requirement currently states that Harness must formalize its own constraints in Lean. This study does not infer that requirement.
- Host behavior for the current Codex desktop surface, OpenCode, and Antigravity was not exercised.

## 4. A lightweight official pilot is preferable to installing the full workflow pack

### Takeaway

**Pilot** only the official `lean-proof` skill once a Lean task exists. Use the full community workflow as a source of review ideas. For the current checkout, defer installation.

### Cited Findings

- **Low-risk candidate** — The official `lean-proof` artifact is a single short Markdown file with Apache-2.0 licensing and no hooks. — [pinned skill](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/skills/lean-proof/SKILL.md) and [license](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/LICENSE)
- **Higher-risk alternative** — The full alternative adds a 439-line core skill, many references and scripts, provider hooks, helper runtime assumptions, and an optional MCP dependency. — [pinned core skill](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/skills/lean4/SKILL.md) and [installation tiers](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/INSTALLATION.md#installation-tiers)

### Inferences

- The pilot should activate only for a Lean task. Compile a small theorem without `sorry`, audit its axioms and diagnose a deliberately incomplete proof. Keep both skill trees unchanged during the pilot. Check the mirror and session-start checks after the run.
- If the pilot has no Lean task, the correct result is “no evidence,” not adoption. If it passes, consider a separate Harness change with the pinned source and mirror checks.

### Gaps

- The pilot was not run because this task is research-only and the Harness has no Lean project. Installation, host execution, and behavioral improvement remain unattempted.
- No security advisory scan or independent supply-chain review was performed beyond reading the public repository, license, and checked-in files. The proposal remains unaccepted until the User chooses a pilot.
