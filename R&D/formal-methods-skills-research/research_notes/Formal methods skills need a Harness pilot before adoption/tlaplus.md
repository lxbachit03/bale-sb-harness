# TLA+ skills need a Harness pilot before adoption

Read on 2026-12-13. Primary targets are `tlaplus/AgentSkills` at commit [`f2adb5e4e2c6250661d1aff8bcc0b9f92d5442ec`](https://github.com/tlaplus/AgentSkills/tree/f2adb5e4e2c6250661d1aff8bcc0b9f92d5442ec) and `younes-io/agent-skills` at commit [`928ac54d1dc16b3f55965fae640905f7f06a93a8`](https://github.com/younes-io/agent-skills/tree/928ac54d1dc16b3f55965fae640905f7f06a93a8). Official TLA+ tool behavior comes from the [TLA+ README](https://github.com/tlaplus/tlaplus/blob/master/README.md) and [TLC guide](https://docs.tlapl.us/using:tlc:start).

## 1. The TLA+ organization supplies portable guidance for building models

### Takeaway

`tlaplus/AgentSkills` is an official-organization repository for general agent skills. At the pinned commit it contains three `SKILL.md` files for adding a variable, splitting an action, and deriving a model from source. Its README says the skills are not tied to one agent infrastructure, and does not establish cross-host behavior. It contains no runner, hook, settings file, or host-specific manifest.

### Cited Findings

- **Scope** — The pinned README lists `tlaplus-add-variable`, `tlaplus-split-action`, and `tlaplus-from-source`, plus a requirement to review edits and run TLC after modifications. — [pinned AgentSkills README](https://github.com/tlaplus/AgentSkills/blob/f2adb5e4e2c6250661d1aff8bcc0b9f92d5442ec/README.md)
- **Workflow content** — `tlaplus-from-source` asks an agent to analyze state and concurrency, write `Init`, `Next`, `TypeOk`, and proposed safety and liveness properties. It recommends TLC through an MCP tool when available. — [pinned `tlaplus-from-source/SKILL.md`](https://github.com/tlaplus/AgentSkills/blob/f2adb5e4e2c6250661d1aff8bcc0b9f92d5442ec/skills/tlaplus-from-source/SKILL.md)
- **Governance and maturity** — The GitHub page reports MIT licensing, 51 stars, 2 forks, 6 commits, and no releases on 2026-12-13. The repository was created on 2026-01-29, and the shallow checkout's latest commit is dated 2026-02-04 UTC. — [AgentSkills repository](https://github.com/tlaplus/AgentSkills)

### Inferences

- The official-org source is a good content reference, but it cannot by itself provide executable evidence that a Harness model passes TLC.
- Its narrow transformations are safer first pilot targets than automatic generation from arbitrary source code. The latter still needs human review and explicit bounds.

### Gaps

- The repository does not publish a release or host-specific compatibility matrix. It does not document behavior on Codex, OpenCode, or Antigravity beyond the general wording.
- No independent benchmark or regression run was performed. Per the RnD rules, target code was not executed.

## 2. `younes-io/agent-skills` is the strongest operational candidate, with a Unix toolchain boundary

### Takeaway

`younes-io/agent-skills` packages `tla-check` and `tla-proof`, generated Claude wrappers, and a Codex-native plugin manifest. The pinned version is `v0.1.8` at the stated SHA, with MIT license, 9 GitHub releases, 23 stars, one open issue, and one listed contributor on 2026-12-13. `tla-check` creates a `.tla` specification and `.cfg`, runs TLC, records machine-readable summaries and counterexample traces, and requires Java, `jq`, Bash, and a user-supplied `tla2tools.jar`. `tla-proof` adds TLAPS and the same Bash-oriented runner pattern.

### Cited Findings

- **Codex integration** — The plugin manifest names `tla-workbenches`, registers `./skills/`, declares `Read` and `Write` capabilities, and exposes `$tla-check` and `$tla-proof` prompts. — [pinned Codex plugin manifest](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/plugins/tla-workbenches/.codex-plugin/plugin.json)
- **Verification honesty** — `tla-check` requires explicit state variables, actions, properties, fairness assumptions, finite bounds, and a requirement ledger. It forbids claiming “proved correct” from a bounded TLC run and requires vacuity checks. — [pinned `tla-check/SKILL.md`](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/skills/tla-check/SKILL.md)
- **Write and process surface** — The runner creates `.tla-check/runs/<run-id>`, writes logs and JSON summaries, starts Java, and can kill a timed-out process tree. The proof runner creates `.tla-proof/runs/<run-id>` and invokes `tlapm`. — [pinned TLC runner](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/skills/tla-check/scripts/tlc_check.sh), [pinned TLAPS runner](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/skills/tla-proof/scripts/tlaps_check.sh)
- **Toolchain boundary** — Official TLA+ tools require Java 11 or newer, and TLC checks a finite subset of TLA+. — [TLA+ README](https://github.com/tlaplus/tlaplus/blob/master/README.md), [TLC guide](https://docs.tlapl.us/using:tlc:start)
- **Testing platform** — The candidate's GitHub Actions workflows run on `ubuntu-latest` and test Bash scripts with Java 17 and `jq`. No Windows job is present in the pinned repository. — [pinned CI workflow](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/.github/workflows/skill-ci.yml)
- **Data statement** — The repository's privacy note says the local plugin does not collect, store, or transmit data by itself. Its scripts can still read local specs and invoke local tools under the Codex runtime's permissions. — [pinned privacy note](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/PRIVACY.md)

### Inferences

- This is more useful for a real pilot than `tlaplus/AgentSkills` because it produces reproducible TLC evidence and has Codex metadata. It still needs a Windows adapter or WSL policy for this Harness host.
- `tla-proof` should remain out of the first pilot. TLAPS adds a second toolchain and a larger trust boundary before the basic model-checking path is proven.
- Installing a marketplace entry or copying the plugin would change Codex configuration. That is an adoption action, not research, and was not performed.

### Gaps

- GitHub CI does not establish Windows, OpenCode, or Antigravity compatibility. The Bash scripts use Unix utilities such as `ps`, `kill`, `stat`, `mktemp`, and `find`.
- The privacy note is a project statement. No network or telemetry audit of Java, `npx`, or a future MCP server was performed.
- The candidate does not prove that a generated TLA+ model correctly represents the source requirements. That remains a modeling judgment.

## 3. Fit with the Harness is promising, but the write and session boundaries need an explicit adapter

### Takeaway

The 2026-12-13 Harness baseline is revision `6e3e630`, with 1,121 tracked files, 34 canonical skills plus 34 mirrors, 814 Markdown files, 48 Python files, and no tracked `.tla`, `.cfg`, `.lean`, `.v`, `.rocq`, or `.smt2` files. The current skills include research, routing, and verification workflows but no formal-methods skill. A TLA+ skill would be additive and on-demand. The main integration risks are generated files, Unix-only scripts on Windows, and accidental claims that bounded model checking proves the live Harness behavior.

### Cited Findings

- **Overlap** — A repository scan found no existing TLA+, TLC, TLAPS, or TLA+ model artifacts in the canonical skills or Harness documentation. — [Harness skill directory](../../../../.agents/skills/)
- **Write surface** — The official-org skills describe edits to a user `.tla` file. The Codex plugin declares write capability, and its runners create run artifacts under the specification directory. This conflicts with a read-only status task unless the pilot uses a disposable fixture.
- **Session retrieval** — Neither candidate instructs the agent to replace `AGENTS.md`, `docs-harness/INDEX.md`, or the mandatory session retrieval. The skill can therefore remain task-local, provided it is loaded on demand and mirrored through the Harness's existing skill process.
- **Host coverage** — The official-org text is host-neutral but has no host tests. The operational candidate has Codex and Claude wrappers, with no demonstrated OpenCode, Antigravity, or Windows path.
- **Context load** — The official-org pack adds three small descriptions when loaded. The operational candidate adds two skill descriptions, scripts, and references behind on-demand skill loading. An exact token cost was not measured.
- **Supply chain** — `tla-check` expects an explicit local `tla2tools.jar` or environment variable. The README also shows an `npx` installation path, which would fetch packages if used. No dependency installation was run.

### Inferences

- The Harness should not copy either repository directly into both skill mirrors before a fixture proves path, tool, and artifact behavior.
- A safe adapter can keep all generated artifacts in a task-owned temporary folder, require explicit user bounds, and report “no counterexample found under these bounds.”
- The official-org skills are best borrowed as modeling guidance. The operational `tla-check` runner is the better pilot subject because it creates machine-readable evidence.

### Gaps

- No fresh Harness-specific model has been written or checked. No claim is made about the actual Herdr, worker, or approval state machine.
- The baseline scan did not inspect every external host's skill loader implementation. Host behavior remains not determined.
- Existing project policy does not yet state which TLA+ files are durable artifacts and which are disposable proof outputs.

## 4. Pilot `tla-check` in a disposable Harness workflow

### Takeaway

The verdict is **Pilot**, with `younes-io/agent-skills` `tla-check` as the operational candidate and `tlaplus/AgentSkills` as the content reference. The candidate is promising because it has explicit bounded-model honesty rules, machine-readable TLC output, a Codex wrapper, and MIT licensing. Adoption is premature because the only CI proof is Ubuntu, the scripts are Unix-centric, and no Harness workflow has shown that the modeled requirements are complete.

### Cited Findings

- **Candidate comparison** — `tlaplus/AgentSkills` is closer to the official TLA+ project and has 51 stars, but it has no release, runner, or tests. `younes-io/agent-skills` has fewer stars but 9 releases, Codex metadata, and regression tests for TLC and TLAPS runners. — [AgentSkills](https://github.com/tlaplus/AgentSkills), [younes-io/agent-skills](https://github.com/younes-io/agent-skills)
- **Pilot safety** — The operational skill's own instructions require explicit bounds, assumptions, fairness, coverage, and counterexample reporting. — [pinned `tla-check/SKILL.md`](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/skills/tla-check/SKILL.md)

### Inferences

- A bounded, read-only research fixture can test the workflow without changing `AGENTS.md`, skill mirrors, hooks, Codex settings, or user-owned requirements.
- A later adoption record should preserve the candidate SHA and verify generated artifacts stay outside the repository unless explicitly requested.

### Gaps

- The pilot does not establish unbounded correctness, source-to-model equivalence, liveness under real scheduling, or behavior on every supported host.

### Proposed bounded pilot

1. Copy only the pinned `tla-check` skill into a disposable directory. Do not install a marketplace entry, download a JAR automatically, or modify the Harness.
2. Model one small Harness workflow with two workers, one coordinator, a read-only status request, and an approval-gated external action. Use two workers and a finite action bound.
3. Check `TypeOK`, approval at execution and an unchanged workspace during read-only work. If modeling delegation, use ordinary workers and exclude the explicit host research exceptions in [#074](../../../../docs-harness/harness-constraints/1120-session-role-and-judgment.md). Keep fairness explicit or state that the run is safety-only.
4. Remove one guard deliberately. The run must produce a nonzero result and a trace that names the violated invariant. Restore the guard and require a deterministic “no counterexample found under these bounds” summary.
5. On Windows, run only when Java, Bash, `jq`, and a pinned local `tla2tools.jar` are available through an approved path. Otherwise record the Windows adapter as an open gap.

Pass means the fixture leaves the worktree unchanged, records bounds and assumptions, finds the deliberate counterexample, and passes the restored model. Failure means any unapproved write, hidden network fetch, missing trace, or unsupported host path.
