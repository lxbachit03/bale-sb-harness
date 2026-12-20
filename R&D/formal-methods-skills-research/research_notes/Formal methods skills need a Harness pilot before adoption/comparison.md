# Harness fit and independent source checks across the four technologies

Read 2026-12-13 in Asia/Bangkok. The local snapshot is `6e3e630f244c7f6b2a242e96b2a43703ee86a77a`. The linked trees identify exact upstream snapshots. This note supplements [Lean](lean.md), [TLA+](tlaplus.md), [Rocq](coq.md) and [Z3](z3.md).

## 1. Which local problems could justify a solver?

### Takeaway

The Harness has a structural checker and a separate process for observing agents. A formal model would test an interpretation of a rule between those two steps.

### Cited Findings

- On 2026-12-13, `git ls-files` at the [Harness root](../../../../README.md) returned 1,121 paths. Grouping by lowercase extension gave 814 Markdown, 73 JSONL, 48 Python, 48 YAML, 46 HTML, 25 TXT, 18 extensionless, 17 JSON, 14 shell, 10 log and 5 PowerShell files. The remaining files had extensions `.ds_store`, `.gitignore` and `.pdf`, one each.
- Counting basenames with `git ls-files` found 34 canonical [skills](../../../../.agents/skills/) and 34 [Claude mirrors](../../../../.claude/skills/). No tracked path ended in `.lean`, `.tla`, `.cfg`, `.v`, `.rocq` or `.smt2`. A scoped text search of the entry documents, `docs-harness` and skill descriptions found no dedicated formal prover skill.
- [Session retrieval](../../../../docs-harness/INDEX.md) precedes specialist work. [Authority](../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md) scopes permission to the task. [Unit-test authority](../../../../docs-harness/project-constraints/1115-unit-test-authority.md) distinguishes running existing tests from authoring them. [The checker](../../../../.agents/skills/harness-check/scripts/harness_check.py) states that it judges structure. [The improvement process](../../../../.agents/skills/improve-harness/SKILL.md) requires fresh behavioral evidence.
- The repository documents [Codex](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/docs/tools/codex/README.md), [Claude Code](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/docs/tools/claude/README.md), [OpenCode](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/docs/tools/opencode/README.md) and [Antigravity](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/docs/tools/antigravity/README.md). On this Windows host, `Get-Command` did not resolve `java`, `jq`, `z3`, `lean`, `lake`, `coqc` or `rocq`. The environment did not expose `TLA2TOOLS_JAR`. Isolated Python did not resolve `z3` via `importlib.util.find_spec`.

### Inferences

- Scope the first model to permission revocation. A separate replay could later reveal whether the agent follows the same rule.
- The two skill folders describe the same catalog. Keep pilots outside both folders. Any adoption would need matching content in each tree.

### Gaps

PATH discovery cannot rule out another shell, a private toolchain or an unconfigured JAR. No target toolchain, host workflow or external agent code was executed.

## 2. What did the upstream trees actually contain?

### Takeaway

The [Agent Skills specification](https://agentskills.io/specification) requires a skill file with metadata and instructions. Count a skill only after locating the file. Distinguish its text from the checker, runtime, plugin and optional tools.

### Cited Findings

On 2026-12-13, repository creation dates and star counts came from GitHub's public repository API, linked on each date. Each project link pins its tree. Each skill link identifies the measured Git blob. The byte pair measures trimmed YAML content between delimiters, then the full UTF-8 file. We used `git show HEAD:<path>` on the pinned checkouts. These are source sizes, independent of a host's tokenizer. The sample covers the selected entries, not every skill in each repository.

| Repository | Created (UTC) | Stars | Revision | Selected skill (metadata / total bytes) |
| --- | --- | ---: | --- | --- |
| [Z3Prover/z3](https://github.com/Z3Prover/z3/tree/6d6553bbb1b2e9d8f289afe25fb79739b87cf62f) | [2015-03-26](https://api.github.com/repos/Z3Prover/z3) | 13,109 | `6d6553bbb1` | [encode](https://github.com/Z3Prover/z3/blob/6d6553bbb1b2e9d8f289afe25fb79739b87cf62f/.github/skills/encode/SKILL.md) (210 / 2812), [prove](https://github.com/Z3Prover/z3/blob/6d6553bbb1b2e9d8f289afe25fb79739b87cf62f/.github/skills/prove/SKILL.md) (209 / 2832), [solve](https://github.com/Z3Prover/z3/blob/6d6553bbb1b2e9d8f289afe25fb79739b87cf62f/.github/skills/solve/SKILL.md) (176 / 2380) |
| [tlaplus/AgentSkills](https://github.com/tlaplus/AgentSkills/tree/f2adb5e4e2c6250661d1aff8bcc0b9f92d5442ec) | [2026-01-29](https://api.github.com/repos/tlaplus/AgentSkills) | 51 | `f2adb5e4e2` | [tlaplus-from-source](https://github.com/tlaplus/AgentSkills/blob/f2adb5e4e2c6250661d1aff8bcc0b9f92d5442ec/skills/tlaplus-from-source/SKILL.md) (390 / 13881) |
| [younes-io/agent-skills](https://github.com/younes-io/agent-skills/tree/928ac54d1dc16b3f55965fae640905f7f06a93a8) | [2026-02-08](https://api.github.com/repos/younes-io/agent-skills) | 23 | `928ac54d1d` | [tla-check](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/skills/tla-check/SKILL.md) (388 / 5607) |
| [leanprover/skills](https://github.com/leanprover/skills/tree/7d3da0282e7b724b07620e45cf212f2e05e19334) | [2026-02-20](https://api.github.com/repos/leanprover/skills) | 96 | `7d3da0282e` | [lean-proof](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/skills/lean-proof/SKILL.md) (219 / 3053) |
| [cameronfreer/lean4-skills](https://github.com/cameronfreer/lean4-skills/tree/3f913c66251b8712bb58e6ce83a453fa96e3f94f) | [2025-10-17](https://api.github.com/repos/cameronfreer/lean4-skills) | 520 | `3f913c6625` | [lean4](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/skills/lean4/SKILL.md) (533 / 32353) |
| [LLM4Rocq/rocq-skills](https://github.com/LLM4Rocq/rocq-skills/tree/11cbe8807e6e572530bd56905e65b6861ec47dd3) | [2026-04-01](https://api.github.com/repos/LLM4Rocq/rocq-skills) | 14 | `11cbe8807e` | [rocq](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/skills/rocq/SKILL.md) (447 / 16574) |
| [michael-denyer/agent-formal-verify](https://github.com/michael-denyer/agent-formal-verify/tree/11db7a0cd40d0f4897f1e3829b1aeffafd5a4b0e) | [2026-10-01](https://api.github.com/repos/michael-denyer/agent-formal-verify) | 71 | `11db7a0cd4` | [formal-verify](https://github.com/michael-denyer/agent-formal-verify/blob/11db7a0cd40d0f4897f1e3829b1aeffafd5a4b0e/skills/formal-verify/SKILL.md) (559 / 24559) |
| [martinatgit/dev-skills](https://github.com/martinatgit/dev-skills/tree/d960cc56068a1da0eb8c7b031ff5d1f650e5efd5) | [2026-04-26](https://api.github.com/repos/martinatgit/dev-skills) | 0 | `d960cc5606` | [formal-methods](https://github.com/martinatgit/dev-skills/blob/d960cc56068a1da0eb8c7b031ff5d1f650e5efd5/skills/formal-methods/SKILL.md) (932 / 11234) |
| [postfix/z3-verifier-skill](https://github.com/postfix/z3-verifier-skill/tree/fde45d846ca50c9195d4ee1dce5466525a4f25d3) | [2026-08-03](https://api.github.com/repos/postfix/z3-verifier-skill) | 1 | `fde45d846c` | No SKILL.md in tree |
| [OutlineDriven/odin-claude-plugin](https://github.com/OutlineDriven/odin-claude-plugin/tree/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea) | [2025-11-17](https://api.github.com/repos/OutlineDriven/odin-claude-plugin) | 40 | `8ce0e87a3e` | [smt-solving-with-z3-cvc5](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/smt-solving-with-z3-cvc5/SKILL.md) (253 / 7458), [writing-lean-proofs](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/writing-lean-proofs/SKILL.md) (237 / 6638), [writing-rocq-proofs](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/writing-rocq-proofs/SKILL.md) (244 / 4956), [writing-tla-plus-specs](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/writing-tla-plus-specs/SKILL.md) (241 / 8307) |
| [park-sunho/Coqtail-mcp](https://github.com/park-sunho/Coqtail-mcp/tree/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb) | [2026-04-24](https://api.github.com/repos/park-sunho/Coqtail-mcp) | 10 | `47fb5f9bc3` | [coqtail-mcp](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/plugins/coqtail-mcp/skills/coqtail-mcp/SKILL.md) (557 / 19258) |

### Inferences

- Repository stars describe the whole project. In particular, the figure for Z3 says little about adoption of its skill scripts.
- Loading only one entry on demand would avoid exposing unrelated commands. Actual context costs depend on the host and how much reference text it reads.

### Gaps

The public API changes over time. No host tokenizer was available for reproducible per-session token measurements. No controlled speed or reliability comparison was run.

## 3. Should a cross-tool package replace the specialized candidates?

### Takeaway

Borrow two practices. Keep the tool-selection decision explicit and check that the model detects a deliberately removed guard. There is no case for adding a full plugin at startup.

### Cited Findings

- [formal-methods](https://github.com/martinatgit/dev-skills/blob/d960cc56068a1da0eb8c7b031ff5d1f650e5efd5/skills/formal-methods/SKILL.md) routes all four subjects to text references. Its broad trigger and first-action intake compete with local routing if used unmodified. The skill directory is text-only. The wider [distribution](https://github.com/martinatgit/dev-skills/blob/d960cc56068a1da0eb8c7b031ff5d1f650e5efd5/README.md) includes agents. It has an [MIT license](https://github.com/martinatgit/dev-skills/blob/d960cc56068a1da0eb8c7b031ff5d1f650e5efd5/LICENSE) and [evaluation prompts](https://github.com/martinatgit/dev-skills/blob/d960cc56068a1da0eb8c7b031ff5d1f650e5efd5/evals/fixtures/formal-methods/prompts.json).
- [agent-formal-verify 0.4.31](https://github.com/michael-denyer/agent-formal-verify/blob/11db7a0cd40d0f4897f1e3829b1aeffafd5a4b0e/package.json) names Michael Denyer and declares GPL-3.0-only. Its [installation guide](https://github.com/michael-denyer/agent-formal-verify/blob/11db7a0cd40d0f4897f1e3829b1aeffafd5a4b0e/README.md) describes all four Harness hosts. Its [workflow](https://github.com/michael-denyer/agent-formal-verify/blob/11db7a0cd40d0f4897f1e3829b1aeffafd5a4b0e/skills/formal-verify/SKILL.md) coordinates model creation, deliberate mutations and agent delegation. The [setup guide](https://github.com/michael-denyer/agent-formal-verify/blob/11db7a0cd40d0f4897f1e3829b1aeffafd5a4b0e/skills/formal-verify/references/setup.md) describes Bash, Java TLC and a local JAR, an alternative engine and possible Lean toolchain downloads. [Trace checking](https://github.com/michael-denyer/agent-formal-verify/blob/11db7a0cd40d0f4897f1e3829b1aeffafd5a4b0e/skills/formal-verify/references/trace-conformance.md) separates live observations from model results. The [CI jobs](https://github.com/michael-denyer/agent-formal-verify/blob/11db7a0cd40d0f4897f1e3829b1aeffafd5a4b0e/.github/workflows/ci.yml) target Ubuntu.
- [postfix/z3-verifier-skill](https://github.com/postfix/z3-verifier-skill/tree/fde45d846ca50c9195d4ee1dce5466525a4f25d3) contains only `README.md`, `SPEC.md` and `LICENSE`. The [specification](https://github.com/postfix/z3-verifier-skill/blob/fde45d846ca50c9195d4ee1dce5466525a4f25d3/SPEC.md) targets MIT, while the [repository license](https://github.com/postfix/z3-verifier-skill/blob/fde45d846ca50c9195d4ee1dce5466525a4f25d3/LICENSE) contains Apache-2.0. Exclude it from the installable shortlist.
- On 2026-12-13 these public repository advisory APIs each returned an empty list. [Z3Prover](https://api.github.com/repos/Z3Prover/z3/security-advisories), [tlaplus](https://api.github.com/repos/tlaplus/AgentSkills/security-advisories), [younes-io](https://api.github.com/repos/younes-io/agent-skills/security-advisories), [leanprover](https://api.github.com/repos/leanprover/skills/security-advisories), [cameronfreer](https://api.github.com/repos/cameronfreer/lean4-skills/security-advisories), [LLM4Rocq](https://api.github.com/repos/LLM4Rocq/rocq-skills/security-advisories), [michael-denyer](https://api.github.com/repos/michael-denyer/agent-formal-verify/security-advisories), [martinatgit](https://api.github.com/repos/martinatgit/dev-skills/security-advisories), [postfix](https://api.github.com/repos/postfix/z3-verifier-skill/security-advisories), [OutlineDriven](https://api.github.com/repos/OutlineDriven/odin-claude-plugin/security-advisories), [park-sunho](https://api.github.com/repos/park-sunho/Coqtail-mcp/security-advisories).
- [ODIN Formal](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/README.md) lists nine skills. Its [Codex manifest](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/.codex-plugin/plugin.json) identifies version 2.1.5. The plugin lists an [Apache-2.0 license](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/LICENSE) and [third-party notices](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/NOTICE). Each of the four selected folders contains a skill and an agent metadata file. The SMT instructions call for named assertions, query budgets and a second solver for important queries. The TLA+ instructions describe a direct Java call. The Lean and Rocq entries include axiom checks. See the four pinned files in the table.
- [Coqtail-mcp](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/README.md) pairs an interactive server with a skill. Its [license file](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/LICENSE) distinguishes the MIT project from adapted skill content. A server adds setup and another process to a basic proof task.
- The [Z3 proof helper](https://github.com/Z3Prover/z3/blob/6d6553bbb1b2e9d8f289afe25fb79739b87cf62f/.github/skills/prove/scripts/prove.py#L55-L78) exits successfully for both valid and invalid results. The [encoding validator](https://github.com/Z3Prover/z3/blob/6d6553bbb1b2e9d8f289afe25fb79739b87cf62f/.github/skills/encode/scripts/encode.py#L37-L59) treats a timeout as syntax success. The [database code](https://github.com/Z3Prover/z3/blob/6d6553bbb1b2e9d8f289afe25fb79739b87cf62f/.github/skills/shared/z3db.py#L30-L99) stores formulas and models. A pilot must evaluate the verdict, separate syntax from proof and keep synthetic data in a disposable directory.

### Inferences

- Use the first package as a reference for selecting a method. Borrow the second package's failure-first check and trace discipline. Leave installers, model writes, toolchain downloads and automatic delegation outside a read-only review.
- A fair comparison uses the same scope and assumptions before and after adding a skill. Run an approved synthetic example twice, once with plain tool documentation and once with the selected workflow. Prefer the simpler route if outcomes and effort match.

### Gaps

The advisory lists cover public repository advisories only. No full dependency audit, proof of absence of network access, licensing clearance or Windows execution test was performed.
