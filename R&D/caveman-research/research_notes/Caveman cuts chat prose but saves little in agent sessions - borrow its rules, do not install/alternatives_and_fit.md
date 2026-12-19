# Caveman (JuliusBrussee/caveman): alternatives and fit for this Harness

Read 2026-12-06. Harness baseline measured with commands at commit `27c092f`
(2026-12-06) of this repository. Target files at Caveman commit `c1b12c1`. Alternative
figures from the GitHub API on 2026-12-06: [rtk](https://api.github.com/repos/rtk-ai/rtk),
[LLMLingua](https://api.github.com/repos/microsoft/LLMLingua),
[caveman-compression](https://api.github.com/repos/wilpel/caveman-compression).
Other notes in this folder: `product_and_architecture.md`, `maturity_and_license.md`,
`claims_vs_evidence.md`.

## 1. Harness baseline (dated facts)

### Takeaway
The Harness is a Markdown rule set loaded at session start, with 32 skills mirrored for two
host folders and a persona already based on ASD-STE100. Its per-session cost is dominated by
reading rules, not by the agent's prose.

### Cited Findings
- **Tracked files**: 828; by type `.md` 664, `.html` 46, `.yaml` 42, `.py` 35. — `git ls-files`, 2026-12-06
- **Skills**: 64 `SKILL.md` files, 32 under `.agents/skills/` and 32 under `.claude/skills/`. — `git ls-files`, 2026-12-06
- **Hosts**: `utilizing-tools-claude`, `-codex`, `-opencode`, `-agy` (plus `-orca-ade`) skills exist. — `git ls-files .agents/skills`, 2026-12-06
- **Persona**: `docs-harness/PERSONA.md` selects "Plain / Controlled (STE-lite)": "About 80% of the way to ASD-STE100", sentences up to 20/25 words, active voice, one term per meaning; never applied to files. — `docs-harness/PERSONA.md`, read 2026-12-06
- **Session-start reads on a Claude session**: about 50,496 bytes across AGENTS.md, INDEX, two harness constraints, PERSONA, layers, hooks, claude-instructions and project constraints (about 12.6k tokens at 4 bytes per token, an estimate). — `wc -c`, 2026-12-06
- **Project Claude settings**: `.claude/settings.json` holds one `PreToolUse` hook (`search_worker_gate.py`) and no `statusLine`. — file read 2026-12-06
- **Related Harness parts**: the Code Mode search worker (`docs-harness/claude-instructions/research-subagents.md`), the `cache-watch` mod (prompt-cache band, `docs-harness/claude-instructions/mods/cache-watch.md`), `compact-before-task.md`, and the `writing-for-agents` and `improve-harness` skills that own rule-file edits.

### Inferences
- Inference: the Harness already pays for a style rule every session; a second style rule would add cost and could conflict.

### Gaps
- Real per-session billed tokens of this Harness were not measured; the 12.6k figure is a byte estimate.

## 2. Closest alternatives

### Takeaway
For short prose, the Harness persona or a one-line "Answer concisely." already captures most
of the benefit. For input-side savings, rtk is the closest single-purpose tool; prompt
compressors such as LLMLingua compress the input side, which the Adobe paper found harmful
for user prompts.

### Cited Findings
- **"Answer concisely." line**: vendor run shows it alone cuts output from 6,983 to 4,334 tokens; `/caveman` adds 3% more (self-reported, n=10). — [README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md) "Say less"
- **rtk-ai/rtk**: "CLI proxy that reduces LLM token consumption by 60-90% on common dev commands. Single Rust binary"; 88,940 stars, Apache-2.0, pushed 2026-12-05 (claim self-reported). — [rtk API](https://api.github.com/repos/rtk-ai/rtk)
- **JetBrains also tested rtk**: a follow-up post "Does 'rtk' skill really cut agent tokens by 60–90%? We tested it" is linked from the Caveman post. — [JetBrains](https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/) (browser read)
- **microsoft/LLMLingua**: prompt and KV compression research code, 6,967 stars, MIT. — [LLMLingua API](https://api.github.com/repos/microsoft/LLMLingua)
- **wilpel/caveman-compression**: semantic compression of contexts, 1,134 stars, no license in the API, last push 2025-12-03. — [caveman-compression API](https://api.github.com/repos/wilpel/caveman-compression)
- **Headroom**: Caveman docs compare against it ("15 of 18 right"); the repository could not be resolved through the API. — [docs](https://docs.caveman.so/caveman)

### Inferences
- Inference: none of the alternatives is needed now; the Harness's main cost lever is its own session-start read volume.

### Gaps
- The JetBrains rtk post and Headroom were not read; rtk's fit is out of scope for this study.

## 3. Fit checks

### Takeaway
The skill overlaps the persona and adds three useful rules. The plugin adds hooks and
always-loaded context outside Harness control. The CLI proxy writes global settings, trims the
mandatory rule reads, disables Remote Control and sends telemetry by default.

### Cited Findings
- **Overlap**: Caveman rule 5 ("ASD-STE100 is the floor: 20 words max, active voice ... one term per thing") restates PERSONA STE-lite; rule "Anything persisted outside chat" matches PERSONA's safety boundary. New beyond the persona: the pre-send check, the bounded tool-run status rule, the explicit break-the-rules list, "never delete existing comments". — [SKILL](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/skills/caveman/SKILL.md), `docs-harness/PERSONA.md`
- **Conflict**: Caveman allows fragments and dropped articles; STE-lite says "Keep every fact and caveat by splitting it into more sentences" and is chosen for a reader "reading in a second language". — same two files
- **Write surface**: plugin writes `~/.claude/.caveman-*` state and nudges a `statusLine` setup; CLI writes `ANTHROPIC_BASE_URL` to `~/.claude/settings.json`; `--with-init` and `caveman-blocks init` write `AGENTS.md`; `/caveman-compress` rewrites `CLAUDE.md`. — `product_and_architecture.md` section 3
- **Session retrieval**: skill and plugin do not block Read or Grep; the proxy rewrites `tool_result` blocks including Read output. — `product_and_architecture.md` section 4
- **Host coverage**: Claude Code, Codex, OpenCode (global `AGENTS.md` block), Antigravity (CLI plugin; IDE skills only). — `product_and_architecture.md` section 5
- **Context load**: skill body about 1,160 tokens (self-reported) or +1,532 initial cached tokens per run (LemonCrow, #727: 879,808 to 1,339,463 over 300 runs; the per-run figure is quoted in HONEST-NUMBERS); per-turn reminder; up to 22 more skill descriptions (4,004 characters). — `claims_vs_evidence.md`, `product_and_architecture.md`
- **Data and supply chain**: CLI telemetry on by default with IP; Auto sends asks plus attached `CLAUDE.md` to Caveman Cloud; four major versions in eleven weeks; unpinned `@latest`, `curl | bash` install lines. — `maturity_and_license.md`
- **License and governance**: Apache-2.0 since 3.0.0; one maintainer with 73% of commits; trademarked name. — `maturity_and_license.md`

### Inferences
- Inference: verdict Borrow. Take the three new rules as text into the existing persona owner through `improve-harness`; install nothing.
- Inference: guard patterns worth recording: never compress the User's prompt or raw requirements (Adobe input-channel result); a proxy that trims tool results must not sit under mandatory rule reads.

### Gaps
- No live A/B of the borrowed rules in this Harness; a later replay could measure them.
