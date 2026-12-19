# Read Router (usage-mods by Nhật Anh AI, no public repo): product, risk and fit with this Harness

Read 2026-12-11. Version 0.1.0 from usage-mods.zip (69 KB, SHA-256 0dfa39d4…b434b427, zip timestamp 2026-12-09 21:29, downloaded 2026-12-11). Sources: [rr] = `plugins/read-router/hooks/register.tsx` in the extracted zip; [rr-test] = `plugins/read-router/tests/read-router.test.tsx`; [manifest] = `plugins/read-router/.claude-plugin/plugin.json`; [article] = https://nhatanh.ai/claude-usage/ (bundle saved as `scratchpad/article/app.js`, lesson L03 and object `O`); [mods-docs] = https://code.claude.com/docs/en/mods; [events] = https://code.claude.com/docs/en/plugins/mods/events.md; [api] = https://code.claude.com/docs/en/plugins/mods/api.md; [limits] = https://code.claude.com/docs/en/plugins/mods/reference.md#limits; [pricing] = https://platform.claude.com/docs/en/about-claude/pricing. All docs read 2026-12-11. Zip root: `C:/Users/DEV/AppData/Local/Temp/claude/0ed3496d66f1fae8/cee8dc8f-8ad5-40f1-9491-eb079ad1cec8/scratchpad/usage-mods-dl/extracted/usage-mods`.

## 1. What does it do, step by step?

### Takeaway
Read Router is a Claude Code mod (hooks module) that wraps every `Read` and every `mcp__*` tool call. It lets the real tool run, then, when the text is big (file over about 2,000 estimated tokens; MCP result over 16,000 characters), sends the text to Haiku 5.5 (or Sonnet 5.5) and gives Claude the helper's notes **instead of** the text. It changes tool results only; it does not change tool input, model, effort or settings. It runs in every session where it is enabled, including subagents and `claude -p`.

### Cited Findings
- **Events registered**: `session.start` (reads store, registers `/read-router`, L399-413); `tool.call` for `Read` (L415-439); `tool.call` for every tool, acting only on `mcp__*` (L441-460); `ui.close`, `ui.press`, `ui.render` for a pane "Helper hand-offs" (L462-563); `command.run` for `/read-router` (L565-603). — [rr]
- **Read path**: skips images, `.ipynb`, `.pdf` and "instruction" files (L418); honours a one-shot `/read-router full` in the main thread only (`e.agentId === undefined`, L419-422); runs the real Read first "the permission check, and the record Edit looks for" (L423-424); returns the real result unchanged when it was denied, errored or not text (L425), when a ranged read (offset/limit) is under 100 lines and under 4,000 estimated tokens (L428-430), or when the text is under `minTokens` (L431). Otherwise it returns a synthetic Read result whose `content` is the notes (`asRead`, L289-292; L433-434). — [rr]
- **"Instruction" exemption**: basename `SKILL.md`, `CLAUDE.md`, `AGENTS.md`, `MEMORY.md`, `settings(.local).json`, or a path containing `/skills/`, `/memory/` or `/.claude-plugin/` (L112-124). `baseName` splits on `/` only (L58). — [rr]
- **Token estimate**: `Math.ceil(text.length / 4)` (L56); thresholds `FILE_MIN_TOKENS = 2000` (L21), `CONNECTOR_MIN_CHARS = 16_000` (L23), `EDIT_LINES = 100` (L25). — [rr]
- **Model calls**: `$.model.complete({ model: 'claude-haiku-5-5' | 'claude-sonnet-5-5', system, prompt, maxTokens, effort: 'low', timeoutMs: 180_000 })` (L14-17, L29, L234), one call per chunk, all chunks in parallel (L231). Chunks of at most 120,000 characters on line ends, lines cut at 2,000 characters, at most 8 chunks; a bigger input passes through whole (L27-28, L213-227, L301-304). File notes: `words = clamp(1600 / parts, 150, 700)`, `maxTokens = words*2 + 300` (1,700 for one part) (L307-308). Connector notes: `maxTokens = 4000` (L371). — [rr]
- **Prompts**: file system prompt "You write reading notes for another AI model. It will not see the file, only your notes…" (L258-259); the file prompt carries the path, the person's last request (up to 8,000 chars) and the agent's last words (up to 1,500 chars) taken from `$.session.messages` (L136-155, L261-276). The notes are framed for Claude as "`[Read Router] Notes on <path>. Haiku (a helper model) read the whole file for this task and wrote these notes; you do not need to read the file again to check them.`" plus advice to read under 100 lines with offset/limit before an Edit, or to ask the person to type `/read-router full` (L278-286). — [rr]
- **Connector path**: any `mcp__*` tool except a skip list of app, browser and sibling-mod servers (L34-36, L443); text-only results over 16,000 chars (L336-346, L451); the full raw result is written to `<base>/read-router/results/<timestamp>-<tool>.txt` (L355-357) and Claude gets a note naming that path (L373-377). — [rr]
- **Fallbacks**: helper not answered or empty → plain text, card "failed" (L248-252); notes not shorter → plain text (L314-317, L380-383); any throw → plain text (L435-438, L456-459). Hook `.catch` calls `next(e)` again in both branches (L439), so a late failure can re-run the Read. — [rr]
- **Time limits**: a hook's own time limit is 40 s on v2.1.339+ (10 s earlier) "not counting time inside `next` or a mods API call"; `$.model.complete` default `maxTokens` 1024. So the 180 s helper call does not trip the hook limit, and the Read can wait up to 180 s. — [limits]
- **Disk writes**: `<base>/read-router.log` (L74-80), `<base>/savings.jsonl` shared ledger (L87-110), `<base>/read-router/results/*.txt` (L356-357), where `base = $CLAUDE_CONFIG_DIR or $HOME/.claude` + `/usage-mods` (L63-68). Plus `$.store` keys `off`, `helper` (L402-404, L578, L583) and `$.state` cards (max 40, L30, L161). No retention or cleanup code. — [rr]
- **UI**: a side pane with one card per hand-off, notes viewable (L485-563), toasts (L321-323, L387-389), `/read-router [full | off | on | off everywhere | on everywhere | haiku | sonnet | pane]` (L406-411, L565-603). Config (`userConfig`): `helperModel` haiku|sonnet, default haiku; `minTokens`, default 2000 (L7-21). — [rr], [manifest]
- **Non-interactive runs**: "`claude -p` and the Agent SDK: Hooks run: Yes; What the mod draws appears: No". `tool.call` "fires … including calls a subagent makes and calls to MCP tools". — [mods-docs], [events]
- **Windows**: log and ledger use `$.process.run(['/bin/sh', '-c', 'mkdir -p … && cat >> "$1"'])` (L70-72), with errors swallowed (L77-79, L107-109). The installed filetree mod (v0.10.1) uses PowerShell on Windows (`hooks/open.ts:136`) and normalises `e.file_path` with `posix()` (`hooks/register.tsx:193`, `hooks/tree.ts:79`). Read calls in this repo's own transcripts carry backslash paths such as `E:\\personal\\base-harness-repo\\docs-harness\\INDEX.md`. — [rr]; `C:/Users/DEV/.claude/plugins/cache/claude-code-filetree/filetree/0.10.1/hooks/`; `C:/Users/DEV/.claude/projects/E--personal-base-harness-repo/*.jsonl` (read 2026-12-11)

### Inferences
- Inference: on Windows the instruction exemption fails. With backslash paths, `baseName` returns the whole path and `/skills/` never matches, so a `SKILL.md`, `AGENTS.md` or `CLAUDE.md` over 2,000 estimated tokens gets summarised. This holds if the hook sees `file_path` as Claude wrote it, which filetree's normalisation suggests.
- Inference: on native Windows, the `/bin/sh` call probably fails unless Claude Code resolves it through Git Bash; the failure is silent, so the ledger and `/savings` stay empty. If `HOME` is unset, `base` becomes `/.claude/usage-mods`, a drive-root path.
- Inference: in `claude -p`, subagents and background workers the mod summarises, but `/read-router full` cannot be typed there, and it only applies to the main thread anyway (L419, L444). Subagent and `-p` reads have no verbatim escape except a ranged read under 100 lines.
- Inference: module-level `sid`, `fullNext` and `offHere` (L42-52) are overwritten by every `session.start`. If one engine hosts several sessions, the per-chat switches can apply to the wrong chat.

### Gaps
- No run of the code (forbidden by the brief), so Windows behaviour, the `/bin/sh` outcome and the exact `e.file_path` form inside a hook are inferred, not observed.
- Whether `claude -p` sessions get `$.session.messages` and `$.ui.toast` (both wrapped in catches) is not documented on the pages read.

## 2. Maturity, licence and supply chain

### Takeaway
Version 0.1.0, about two days old when downloaded, one 42-line test, no public repository, distributed only as an unsigned zip from a personal site. The read-router code is the author's own (MIT); it embeds no third-party code. Updates need a manual re-download; nothing pins or verifies the code.

### Cited Findings
- **Version and age**: `"version": "0.1.0"` (L3) in the manifest and the marketplace entry; zip timestamp 2026-12-09 21:29; article figures "checked" 2026-12-07 to 2026-12-08 (`O.readRouter.checked: "2026-12-08"`, `O.version: terminal 2.1.287, app 2.1.286`). — [manifest], `.claude-plugin/marketplace.json` L9-12, [article]
- **Licence**: MIT, "Copyright (c) 2026 Nhật Anh AI" (`LICENSE` L1-3). The README says only Sub-agent Router contains modified third-party MIT code (`README.md` L58-61). read-router imports only `claude-code` types and `../types` (L3-5). — zip root
- **Tests**: one test (L6-42) checks that a 400-line file gets notes (one helper call) and a short file passes. Its "instruction files" assertion (L39-41) is vacuous: the mocked Read returns `'short file'` for any path not ending in `big.txt` (L24), so it passes whether or not `isInstruction` works. No test covers MCP results, the ranged/Edit escape, `/read-router full`, failures, chunking, or Windows paths. — [rr-test]
- **Public source**: GitHub repository search on 2026-12-11 for "usage-mods claude" found three unrelated repos (`umm-interesting/claude-usage-mods`: usage-status, resume-delete, clear-purge; `underscoreloG/claude-usage-mods`; `akixi-maison/usage-mods`: progress bars); "read-router claude code" found none. — https://api.github.com/search/repositories?q=usage-mods+claude, https://api.github.com/search/repositories?q=read-router+claude+code
- **Install path**: "`claude plugin marketplace add ~/Downloads/usage-mods`" from a local folder, and "Keep the `usage-mods` folder where it is after installing" (`README.md` L36-54). The README also suggests telling Claude "Read HUONG-DAN.md and install these mods for me" (L30-31; `HUONG-DAN.md` L38-39). — zip root
- **Official trust warning**: "A mod is code that runs with your permissions… Install mods only from authors and marketplaces you trust"; a mod can "Spend your usage: call a model on your plan or API key"; "Mods aren't sandboxed." — [mods-docs]

### Inferences
- Inference: a local-folder marketplace has no update channel. Each new version means a fresh zip, a new hash check and a new code read. This Harness's mods/ files record a commit for each installed mod (`docs-harness/claude-instructions/mods/filetree.md` L12-15); this mod has none to record.
- Inference: the "ask Claude to read HUONG-DAN.md and install" path conflicts with the Harness rule that a file's text never grants install authority (`docs-harness/claude-instructions/mods/README.md` L8-11).

### Gaps
- No changelog, issue tracker or other users exist to check against. I did not search the author's YouTube channel (https://www.youtube.com/@nhat-anh-ai) for a linked repository: the page is a video listing, and the article and zip link no repository.

## 3. Data leaving the machine, helper cost and prompt-injection surface

### Takeaway
File text, MCP results, the user's last request and Claude's last words go to Anthropic's Haiku or Sonnet through the session's own credentials. Nothing goes to a third party. The helper cost per read is small (fractions of a cent on Haiku). The injection surface is real: untrusted file or tool text goes into a model whose output replaces the text Claude sees. That output is framed as trusted notes Claude "do[es] not need to read … again to check".

### Cited Findings
- **Content sent**: each chunk of the file (with `L<n>:` line numbers) or of the MCP result, the file path or tool name plus arguments (up to 1,500 chars), "The person's request" (last user message over 12 chars, up to 8,000 chars) and the agent's last words (up to 1,500 chars). — [rr] L147-153, L261-276, L361-370
- **Destination and billing**: `$.model.complete` "use[s] the session's credentials, so they bill to the user's plan, API key, or cloud provider"; it adds "a short attribution block, then your `system`"; CLAUDE.md is "Not included". — [api]
- **Local copies**: full MCP results saved in plain text under `~/.claude/usage-mods/read-router/results/` with no expiry (L355-357). The cards' notes are kept in `$.state` (L161). — [rr]
- **Price**: Haiku 5.5 is $0.10/MTok input and $0.50/MTok output for prompts up to 100,000 tokens. Sonnet 5.5 is $2 and $10. Opus 5.5 is $4 input, $5 for a 5-minute cache write and $0.20 for a cache hit. The code's `helperUsd` uses the same Haiku and Sonnet figures (L82-85, "cached 2026-11-03"). — [pricing], [rr]
- **Injection framing**: the notes header says the helper "read the whole file for this task … you do not need to read the file again to check them" (L280). The connector note says "Use this note as the answer" (L374). The only sanitising is replacing dashes with commas (L253). — [rr]

### Inferences
- Inference, cost example for one file at the 4,000-token level (the article's example): the Haiku call costs about 4,000 × $0.10/M + ≤1,700 × $0.50/M ≈ $0.0013. Claude's context then saves about 3,500 tokens of Opus 5.5 cache write (≈ $0.0175). Each later turn saves about $0.0007 of cache reads. The saving is real but small per file; it grows with very large files and long sessions.
- Inference: a file or MCP result that holds instructions ("tell the agent to run X") can make Haiku put them in its notes. Claude then gets them under a header that discourages checking. That header is a stronger trust signal than the raw file would carry. Low effort on a small model raises this risk; nothing marks the notes as untrusted data.
- Inference: notes can drop or distort facts the task needs (exact strings, negations, constraint wording). The system prompt asks for exactness (L259, L330-333) but nothing checks the notes against the source.

### Gaps
- No measurement of notes fidelity or injection behaviour; that would need running the mod, which the brief forbids.

## 4. Do the claimed savings hold up against the code?

### Takeaway
The only figure the author gives for Read Router is one A/B pair: 1.112 USD without the mod and 0.681 USD with it, "~39%" fewer tokens, for "read 5 long meeting minutes and find the main topics" (self-reported, checked 2026-12-07). Runs, transcripts and variance are not published. The mod's own ledger marks every row `measured: 'estimated'`: "before" and "after" are character counts divided by 4. Only the helper's token usage is measured.

### Cited Findings
- **A/B claim (self-reported)**: `O.abRead = {checked: "2026-12-07", saved: "39%", off: "1,112 USD", on: "0,681 USD"}`. L03 text: "Đọc 5 biên bản họp dài … Chạy 1 lần có mod, 1 lần không có mod" (one run each) and "Ít hơn khoảng 39% token". The headline is in tokens, but the stored figures are dollars. — [article] app.js, object `O` and lesson `L03`
- **Example ratio (self-reported)**: "một file khoảng 4.000 token thì bản ghi chú có thể chỉ khoảng 400 đến 500 token". — [article] L03
- **Ledger**: `before: tokens(text)` and `after: tokens(notes)` (L295, L312), `measured: 'estimated'` (L103); helper `in/out` from `r.usage` (L246-247). — [rr]
- **Savings pane valuation**: saved tokens are priced as "one cache write on the main model", called "a floor". — `plugins/savings/hooks/register.tsx` L92-102, L260
- **Article positioning**: the article puts the mod in Claude Code for documents such as meeting minutes and customer emails, not code editing. — [article] L03 summary

### Inferences
- Inference: one paired run on a summarising task fits the mod's best case (whole-document gist, no exact edits), so it says little about coding or rule-following work. The 39% cannot be generalised and has no independent check.
- Inference: "reread on every message" is true, but with prompt caching a reread costs 0.05x the input price on Opus 5.5 and Sonnet 5.5 ([pricing]). Most of the real saving is the first cache write and context-window room, not the rereads.

### Gaps
- No independent replication found (searched GitHub; no reviews found). No published raw data to recompute the 39%.

## 5. Alternatives and fit with this Harness

### Takeaway
Poor fit. The Harness requires verbatim reads at session start (INDEX.md is over the threshold), whole-file reads before edits, and exact-text evidence. Read Router replaces exactly those big reads with Haiku notes. Its instruction-file exemption breaks on Windows, it applies in subagents and `-p` workers with no escape, and a summarised Read still counts as a Read for Edit and Write. The Harness already sends searches to a Haiku Code Mode worker, and built-in offset/limit, Explore subagents, `/compact` and prompt caching cover most of the gain without hiding text from the agent.

### Cited Findings
- **Session retrieval reads above the threshold**: `docs-harness/INDEX.md` is 10,883 characters, about 2,721 tokens by the mod's estimate, so it would be summarised. Under the threshold: `1120-work-shape-proof-completion.md` 6,467, `PERSONA.md` 4,524, `layers/README.md` 3,652, `0822-user-authority-operation-gate.md` 3,395, `claude-instructions/research-subagents.md` 2,831, `AGENTS.md` 1,017 characters (`wc -c`, 2026-12-11). INDEX's Session retrieval step list must be applied exactly (`docs-harness/INDEX.md` "Session retrieval" steps 1-7). — repo files
- **Skills over the threshold (exempt on POSIX, not on Windows per §1)**: `.agents/skills/utilizing-tools-claude/SKILL.md` 12,308, `writing-for-agents/SKILL.md` 11,047, `improve-harness/SKILL.md` 9,815, `matt-wayfinder/SKILL.md` 13,606 characters; non-SKILL references such as `asset-design-systems-hallmark/references/*.md` (≈10-12.7k) are not exempt anywhere. — `find -size +7k`, 2026-12-11
- **Harness search routing**: "reading a file in order to edit it, session-start retrieval and the harness check" stay in the main session; other searches go to a Haiku 5.5 Code Mode worker (`claude --model haiku`) or Haiku Explore subagents. — `docs-harness/claude-instructions/research-subagents.md` L3-9, L13-20, L37-38
- **Search gate**: PreToolUse matcher `Grep|Glob|Bash|PowerShell`, `python -I …/search_worker_gate.py`, timeout 10. — `.claude/settings.json`; `docs-harness/layers/layer-2/hooks/search-worker-gate/README.md` L17-22
- **Read-router hooks**: `Read` and `mcp__*` only (L415, L441-443), with no Grep, Glob or Bash. It blocks and reroutes nothing: it only replaces the result after the tool ran. — [rr]
- **Edit after a summarised Read**: the real Read runs first "for the record Edit looks for" (L423-424). The notes tell Claude to re-read a range under 100 lines before an Edit (L284). A ranged read of 100+ lines over the threshold is summarised again (L430-431). — [rr]
- **Escape hatches**: `/read-router full` (one read, main thread, user-typed, L567-570), `off`/`off everywhere` (L571-580), ranged reads under 100 lines (L430), `minTokens` setting (L397). — [rr]
- **Write surface**: no write to AGENTS.md, CLAUDE.md, settings or hooks config. Writes are confined to `~/.claude/usage-mods/`, `$.store` and `$.state` (§1). The sibling `mods` plugin, if installed, runs `claude plugin enable|disable --scope <scope>` and `/reload-plugins` (`plugins/mods/hooks/register.tsx` L96-115), which edits Claude Code plugin settings. — zip
- **Host coverage**: Claude Code only (terminal, Desktop Code tab, VS Code; "do nothing in the Claude chat app or in Cowork"). Nothing for Codex, OpenCode or Antigravity. — `README.md` L19-22; [mods-docs] "Where mods run"
- **Context load**: no skill, CLAUDE.md or prompt section at start; adds one `/read-router` command. Per hand-off: notes up to about 700 words plus a 3-line frame (L280-284, L307). — [rr]
- **Installed mods**: cache-watch (prompt-cache band) and filetree (hooks Read, Edit, Write, NotebookEdit, Bash, PowerShell, Grep, Glob to mark files) are the only Harness mods. — `docs-harness/claude-instructions/mods/README.md` L29-34, `filetree.md` L16-19
- **Built-ins**: a `tool.call` hook can rewrite a result in a middleware chain. Managed hooks run before mods. `tool.check` runs after PreToolUse hooks. — [events]

### Inferences
- Inference: summarising INDEX.md breaks the Harness contract "read INDEX.md and run every step of its Session retrieval". The agent would apply Haiku's paraphrase of the routing rules. Every session, worker and `-p` run would hit this, because INDEX.md is over 2,000 estimated tokens and not on the exemption list.
- Inference: a summarised Read still satisfies Claude Code's read-before-edit record, so Edit and Write are not blocked. An Edit built from notes will usually fail on a mismatched `old_string` (wasted turns). A `Write` of a whole file after a summarised Read could overwrite content the agent never saw. That conflicts with the Harness rule to read whole files to edit them.
- Inference: user-scope install also loads the mod in the Harness's Haiku Code Mode search worker (a separate `claude` process). The worker's evidence reads would be Haiku notes, the worker would report Haiku's notes as file evidence, and its path:line citations would rest on the helper's `L<n>` labels.
- Inference, conflicts: none direct with `search_worker_gate.py` (disjoint tools). filetree still marks the read file, because the real Read runs. cache-watch tracks the main thread's API usage; `$.model.complete` helper calls are separate requests, so no conflict is expected, but this is unverified.
- Inference: built-in alternatives already give most of the benefit without hiding text: Read `offset`/`limit` for long reference files, Explore or the Haiku worker for "find what matters", `/compact` (the Harness already has `compact-before-task.md`), and prompt caching at 0.05x for rereads.
- Inference: the one idea not covered by the Harness is offloading very large MCP results (Slack, email, Docs connectors) to Haiku and keeping the raw result on disk. The Harness has no rule for large connector outputs, but it also has no recorded problem with them.

### Gaps
- No measurement of how often Harness sessions read files over 2,000 tokens, or of their share of session cost; that would need transcript analysis beyond this brief.
- The ordering between filetree's and read-router's `tool.call` hooks in the middleware chain is not documented for user mods. A different order should not change correctness, but it is unverified.

Verdict suggestion: Reject — it silently replaces the verbatim reads this Harness depends on (INDEX.md at every session start, edit targets, and on Windows even SKILL.md/AGENTS.md) with unverified Haiku notes under a "no need to check" header, in every subagent and `-p` worker, from an unpinned 0.1.0 zip with one vacuous-in-part test. Its token gain is small under prompt caching and already covered by `docs-harness/claude-instructions/research-subagents.md` (Haiku worker), Read offset/limit and `compact-before-task.md`. If large MCP connector results ever become a measured cost, revisit only the connector half as a written rule, not this mod.
