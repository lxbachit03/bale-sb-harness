# ODIN offers a focused Rocq skill for a future proof project

Read on 2026-12-13. The primary candidate is `OutlineDriven/odin-claude-plugin`, pinned at `8ce0e87a3e88043cdeb4be21eec5565bbdc638ea`. The direct skill is [`writing-rocq-proofs/SKILL.md`](https://raw.githubusercontent.com/OutlineDriven/odin-claude-plugin/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/writing-rocq-proofs/SKILL.md). Other primary sources are the [ODIN Formal README](https://raw.githubusercontent.com/OutlineDriven/odin-claude-plugin/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/README.md), the [pinned Codex manifest](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/.codex-plugin/plugin.json), and [Rocq's Windows installation guide](https://rocq-prover.org/install).

## 1. A real, focused Rocq skill exists

### Takeaway

`writing-rocq-proofs` is a dedicated skill for Rocq and legacy Coq. It requests explicit invocation and defines a completion check for the assumptions of each theorem. Actual activation depends on the host.

### Cited Findings

- **Skill identity and trigger** — The pinned file names `writing-rocq-proofs`, targets Rocq and legacy Coq, and excludes Lean 4. — [pinned SKILL.md](https://raw.githubusercontent.com/OutlineDriven/odin-claude-plugin/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/writing-rocq-proofs/SKILL.md)
- **Explicit loading** — `disable-model-invocation: true` is set in the frontmatter. — [pinned SKILL.md](https://raw.githubusercontent.com/OutlineDriven/odin-claude-plugin/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/writing-rocq-proofs/SKILL.md)
- **Proof contract** — The skill requires a pinned Rocq environment, closed proofs with `Qed`, and an axiom audit with `Print Assumptions`. — [pinned SKILL.md](https://raw.githubusercontent.com/OutlineDriven/odin-claude-plugin/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/writing-rocq-proofs/SKILL.md)
- **Formal-methods bundle** — ODIN Formal contains nine skills, including Lean, TLA+, Z3/CVC5, and Rocq, and documents `$<name>` invocation in Codex. — [ODIN Formal README](https://raw.githubusercontent.com/OutlineDriven/odin-claude-plugin/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/README.md)

### Inferences

- This is a good domain-skill shape for the Harness. Its short metadata could limit context cost if the host loads the skill on demand.
- The proof and axiom gates complement the Harness requirement to report executable evidence, but they do not replace Harness routing or authority rules.

### Gaps

- No independent Codex run was performed. The skill repository documents the Codex surface, but that is self-reported compatibility evidence.
- No proof was run. The current Harness has no tracked `.v`, `_CoqProject`, or Rocq project to exercise.

## 2. The skill has a small write surface, but the toolchain is external

### Takeaway

The skill itself contains a `SKILL.md`, `agents/openai.yaml` and no project hook, shell script, MCP configuration, or settings edit. Its procedure can write `.v`, `_CoqProject`, opam files, and generated build output inside a target Rocq project. Rocq installation is a separate dependency boundary.

### Cited Findings

- **Declared writes** — The contract limits writes to Rocq sources and project build files and says there is no remote mutation. — [pinned SKILL.md](https://raw.githubusercontent.com/OutlineDriven/odin-claude-plugin/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/writing-rocq-proofs/SKILL.md)
- **Toolchain requirements** — The skill names Rocq 9.2.0, `opam`, `rocq repl`, `rocq compile`, and an editor or Proof General. — [pinned SKILL.md](https://raw.githubusercontent.com/OutlineDriven/odin-claude-plugin/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/writing-rocq-proofs/SKILL.md)
- **Windows support** — The official Rocq site recommends the Rocq Platform binary installer for Windows and also documents WSL or a virtual machine. — [Rocq installation guide](https://rocq-prover.org/install)
- **Current upstream release** — Rocq 9.3.0 was released on 2026-09-19. — [Rocq 9.3.0 changelog](https://rocq-prover.org/changelog/2026-09-19-rocq-9.3.0)

### Inferences

- Native Windows use is plausible through the official Platform installer, but the version referenced in the skill differs from the 9.3.0 release. A pilot must pin the actual prover version and record any update to the skill's version guidance.
- `opam` package installation and a Rocq switch can alter local toolchain state. They need a dedicated disposable switch and explicit authority under the Harness task-authority rule.
- The skill can be mirrored into the Harness without adding a hook. The two skill mirrors must remain byte-identical if adopted.

### Gaps

- The candidate does not document OpenCode or Antigravity. Its bundle explicitly names Claude Code, Codex, Cursor, Grok, and Kimi, while this Harness also supports OpenCode and Antigravity.
- No native Windows run, opam installation, or version-compatibility check was attempted. The research rule forbids installing or running the target.

## 3. ODIN is cleaner than the broader Rocq workflow alternatives

### Takeaway

The pinned ODIN repository has stronger visible maintenance evidence than the focused alternatives and carries a consistent Apache-2.0 license. `LLM4Rocq/rocq-skills` offers more automation and an MCP-first workflow, but it has a license-text conflict, a Claude-only hook layer, and commands that stage or commit by default. `Coqtail-mcp` is a useful MCP alternative, but it is a server plus an adapted skill.

### Cited Findings

- **ODIN maturity and license** — GitHub shows 40 stars, 1,079 commits, and Apache-2.0 for `OutlineDriven/odin-claude-plugin` on 2026-12-13. The reviewed pinned commit is dated 2026-09-26. — [ODIN repository](https://github.com/OutlineDriven/odin-claude-plugin), [pinned commit](https://github.com/OutlineDriven/odin-claude-plugin/commit/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea)
- **LLM4Rocq scope** — `LLM4Rocq/rocq-skills` has a generic Rocq `SKILL.md`, scripts, Claude hooks, and optional `rocq-mcp`. Its pinned commit is `11cbe8807e6e572530bd56905e65b6861ec47dd3`. — [pinned LLM4Rocq skill](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/skills/rocq/SKILL.md), [pinned plugin README](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/README.md)
- **LLM4Rocq license conflict** — Its README says MIT, while the repository `LICENSE` is Apache-2.0 and GitHub labels the repository Apache-2.0. — [LLM4Rocq README](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/README.md), [LLM4Rocq LICENSE](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/LICENSE), [LLM4Rocq repository metadata](https://github.com/LLM4Rocq/rocq-skills)
- **LLM4Rocq mutation surface** — Its `autoprove` workflow defaults to checkpoint commits, and its Claude plugin installs SessionStart and Bash PreToolUse hooks. — [LLM4Rocq plugin README](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/README.md), [LLM4Rocq hooks](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/hooks/hooks.json)

### Inferences

- ODIN is the safer first candidate for this Harness because its reviewed unit is concise, explicitly invoked, and free of installation hooks or auto-commit commands.
- LLM4Rocq may be useful later for an actual Rocq proof project, but its hook and commit behavior must be adapted to Harness authority before reuse.
- The LLM4Rocq README/license conflict creates legal ambiguity. Avoid vendoring it until the maintainer clarifies the governing license, or use the consistent Apache-2.0 ODIN skill for the pilot.

### Gaps

- Star and commit counts are repository-level indicators, not evidence that the Rocq skill itself is correct or maintained.
- No independent security audit or benchmark was found for any candidate.

## 4. Harness fit is promising, but adoption needs a bounded pilot

### Takeaway

The local Harness baseline measured on 2026-12-13 is 1,121 tracked files, 34 canonical skills with 34 mirrored copies, and no tracked `.v`, `.lean`, `.tla`, or `.smt2` files. Existing Harness skills cover routing, checks, and research, but no formal proof assistant. This makes `writing-rocq-proofs` a useful future domain skill, while immediate adoption would add infrastructure without a current Rocq project.

### Cited Findings

- **Harness routing and baseline** — `harness-check` owns skill-mirror validation. The repository scan on 2026-12-13 found 1,121 tracked files, 34 canonical skills, 34 mirrored skills, and no tracked formal-method source files. — [harness-check skill](../../../../.agents/skills/harness-check/SKILL.md), [Harness README](../../../../README.md)
- The skill carries `disable-model-invocation: true`. Host enforcement remains unverified. See its [frontmatter](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/writing-rocq-proofs/SKILL.md) and [agent metadata](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/writing-rocq-proofs/agents/openai.yaml).

### Inferences

- The appropriate verdict is **Pilot**, with the candidate retained outside the Harness until the toolchain and host boundaries are proven.
- **Proposed pilot** — In a disposable directory outside the Harness, pin the reviewed ODIN commit and one Rocq version. Use a tiny theorem with one helper lemma, compile it, close every proof with `Qed`, and run `Print Assumptions`. Record `git diff` and verify that only scratch `.v` and project files changed.
- **Pilot pass criteria** — The skill can be explicitly invoked in Codex and Claude, produces a compiling proof with no unexpected axiom, performs no remote operation, and leaves `AGENTS.md`, `docs-harness/`, `.claude/settings.json`, and unrelated files untouched. A separate manual invocation check may be attempted in OpenCode or Antigravity, but the result must be reported as unverified if the host has no documented skill surface.
- A global opam switch or unpinned Rocq package can change shared state. Use a disposable version-pinned switch, record the exact `rocq --version`, and request authority before any installation or project-file write.
- The skill names Rocq 9.2.0 while upstream is 9.3.0. Keep the skill unchanged during the pilot, pin 9.2.0 if available, and open a separate improvement only if the pilot proves that 9.3.0 needs guidance changes.
- OpenCode and Antigravity coverage is undocumented. Keep the skill explicit and host-scoped until a fresh run proves the mirrored skill works on those hosts.

### Gaps

- The pilot was not run. R&D rules forbid installing Rocq, opam packages, MCP servers, or candidate code.
- No adoption patch, skill mirror, INDEX entry, or improvement record was created. Those changes require a later User-authorized `improve-harness` task.
- The local baseline figures are measurements from this checkout, not product requirements.

## Verdict

**Pilot `OutlineDriven/odin-claude-plugin`'s `writing-rocq-proofs` skill at `8ce0e87a3e88043cdeb4be21eec5565bbdc638ea`.** It is the best fit found for a future Coq/Rocq capability because it is a small, explicit, Apache-2.0 skill with Codex and Claude installation surfaces and no embedded hooks. Keep `LLM4Rocq/rocq-skills` as a later alternative only after its MIT/Apache license conflict and auto-commit behavior are resolved.
