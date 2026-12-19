# 100x Engineer Skill (DeadInternetStudios/100x-engineer-skill): alternatives and fit

Read 2026-12-10. Target at commit `be9ab2f`; Harness at commit `d4e297b` on `main`. Harness figures come from commands run in `D:\repos\base-harness-repo` on 2026-12-10 (listed below). Short links: [SKILL], [SECURITY], [apps], [prove-it], [superpowers API], [cursor/plugins API].

[SKILL]: https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/skills/100x/SKILL.md
[SECURITY]: https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/SECURITY.md
[apps]: https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/skills/100x/references/apps.md
[prove-it]: https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/standalone/prove-it/SKILL.md
[superpowers API]: https://api.github.com/repos/obra/superpowers
[cursor/plugins API]: https://api.github.com/repos/cursor/plugins

## 1. Harness baseline (measured)

### Takeaway
The Harness is a guidance repository, mostly Markdown, with 33 skills mirrored for two skill folders and a mandatory session-start read set of about 47 KB. It already owns proof, evidence labelling, second-model review and authority rules that overlap with 100x.

### Cited Findings
- **Tracked files**: 891; by extension 723 `.md`, 46 `.html`, 42 `.yaml`, 39 `.py`, 10 `.sh`, 9 `.json`, 3 `.ps1`. — `git ls-files`, 2026-12-10
- **Skills**: 66 `SKILL.md` files, 33 in `.agents/skills/` and 33 copies in `.claude/skills/`. — `git ls-files | grep SKILL.md$`, 2026-12-10
- **Hosts**: `utilizing-tools-claude`, `-codex`, `-opencode`, `-agy` (Antigravity) and `-orca-ade` skills exist. — `.agents/skills/` listing, 2026-12-10
- **Session-start reads (Claude)**: 46,969 bytes over the files `harness_check.py --session` lists plus `AGENTS.md` and `INDEX.md`. — `wc -c`, 2026-12-10
- **Search gate**: `.claude/settings.json` has a `PreToolUse` hook (`search_worker_gate.py`) that denies main-session repository searches while the Code Mode worker switch is on; `install_search_worker_gate.py --check` reports `STATUS: current`. — 2026-12-10
- **Overlapping Harness rules and skills**:
  - `#075` Work shape, proof and completion: "Claim the outcome only with executable or observable evidence … never imply missing proof passed." — `docs-harness/harness-constraints/1120-work-shape-proof-completion.md`
  - `#074` keeps "observed facts, accepted policy, inference and unknowns apart". — `docs-harness/harness-constraints/1120-session-role-and-judgment.md`
  - `blast-radius`: "prove the one fact its safety rests on by running the real code". — `.agents/skills/blast-radius/SKILL.md`
  - `cross-review`: a reviewer from another AI provider reviews the change alongside Claude. — `.agents/skills/cross-review/SKILL.md`
  - `coding-sub-session.md`: code in a Sonnet 5.5 session with an optional Opus 5.5 advisor. — `docs-harness/claude-instructions/coding-sub-session.md`
  - `matt-prototype`: a throwaway prototype to answer a design question. — `.agents/skills/matt-prototype/SKILL.md`
  - `#009`: commits, staging and pushes need explicit authority; `#058`: unit tests need User authority.

### Inferences
- Inference: the Harness has no web app of its own; 100x's pipeline (dev server, screenshots, preview deploy) has nothing to run on in this repository.

### Gaps
- The token cost of a Harness session was estimated from bytes (about 4 bytes per token), not measured.

## 2. Closest alternatives

### Takeaway
The closest alternatives are pstack (the upstream it reworks), obra/superpowers (a broader method suite with a verification-before-completion skill), and the Harness's own rules and skills. Earlier Harness studies chose Borrow for superpowers for the same reasons that apply here.

### Cited Findings
- **pstack** in `cursor/plugins`: the upstream 100x credits (MIT, Lauren Tan); the `cursor/plugins` repository has 22,719 stars. — [cursor/plugins API], 2026-12-10; Harness note `R&D/pstack-cursor-plugin.md` (2026-11-22)
- **obra/superpowers**: 335,381 stars, MIT, created 2025-10-09, pushed 2026-12-08. — [superpowers API], 2026-12-10. The Harness study "Superpowers curbs over-engineering methodically but is too heavy for the harness - borrow ideas only" found that `verification-before-completion` overlaps `#075` Completion, and that it defaults to commits, worktrees and tests against `#009`, `#058`. — `R&D/superpowers-research/reports/`
- **100x `prove-it`** alone: 4,839 bytes, no CLI, no install. — [prove-it]
- **Independent peer verdict**: another harness project rated 100x "ADAPT CONCEPT". — [pi-herdr#178](https://github.com/darkrei08/pi-herdr-orchestration/issues/178)

### Inferences
- Inference: what 100x adds beyond the Harness and superpowers is (a) "show the check can fail first" as a mandatory gate, (b) exhaustive / bounded / sampled scope labels, (c) a code-hash ledger that marks proof stale, and (d) the prototype pipeline itself.

### Gaps
- pstack's current text was not re-read for this study.

## 3. Fit checks

### Takeaway
Installing 100x adds 13 global skills, a Node 22 CLI, Playwright, a watchdog and per-stage commits and tags, for a pipeline that has no target in this repository. Its two most useful rules can be borrowed in a few sentences.

### Cited Findings
- **Overlap**: proof and completion (`#075`), fact/inference separation (`#074`), second-model review (`cross-review`, `coding-sub-session` advisor), proof by running real code (`blast-radius`), prototypes (`matt-prototype`). See section 1.
- **Write surface**: `~/.agents/skills` links (read by Codex and OpenCode), `~/.100x/`, `~/.local/bin`, global `review.command`; in the project `.100x/`, `verify/ledger.tsv`, `.git/info/exclude`, commits and tags after every stage, branch `100x/<slug>` for big changes, `git tag -f`. It writes no `AGENTS.md`, `CLAUDE.md`, hook or MCP config. — [SECURITY], [SKILL]
- **Session retrieval**: 100x does not hook Read or Grep. It reads the owner's `CLAUDE.md`/`AGENTS.md` at its Stage 0 and asks when a rule conflicts. — [rules.md](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/skills/100x/references/rules.md)
- **Judge under the Harness gate**: the Claude judge template is `claude -p` with `--allowedTools "Read,Glob,Grep,…"`. — [apps]
- **Host coverage**: author-run on Cursor and Claude Code only; Codex and OpenCode load from `~/.agents/skills`; Antigravity folder "not stated by a source", `agy` judge "not a sandbox", no full review run. Windows install "not measured". — [harnesses](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/docs/harnesses.md), [apps], [install](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/docs/install.md)
- **Context load**: 4,451 characters of descriptions at rest (about 1.1k tokens, about 9% of the 46,969-byte session read); 21 KB main skill plus up to 192 KB references per run.
- **Data and supply chain**: no analytics; pinned downloads; GitHub release only (not on npm); eight releases in 13 days; prior Snyk Critical findings; judge and ledger commands run as the owner.
- **License and governance**: MIT; one maintainer writes about 93%; beta.

### Inferences
- Inference: a `claude -p` judge started in this repository would load the project `.claude/settings.json`, so the search gate would deny its Grep and Glob calls on repository paths. Not tested.
- Inference: per-stage commits and tags conflict with `#009` (commits need explicit authority) unless the User grants it for the run; the `100x/<slug>` branch conflicts with the User's commit-on-main preference (draft `#143`).
- Inference: the verdict that follows is Borrow: the Harness gains two short rules, and avoids the install, the global links and the git behaviour.

### Gaps
- Whether `--project` installs would keep the 13 skills out of the global folder for a pilot was not checked against the code.
