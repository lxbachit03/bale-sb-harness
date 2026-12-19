# Live A/B test of the usage mods: originals (nhatanhai-*) against the Harness builds

Date: 2026-12-11 (Asia/Bangkok). Claude Code 2.1.341, Windows 10. Single runs per case: hook
behaviour is deterministic and shown below; costs are single cold-cache samples, not a benchmark.

## Arms

- **N**: no mod.
- **A**: original `usage-mods` 0.1.0 by Nhat Anh AI (ZIP SHA-256 `0dfa39d4…4b427`, same files as
  `C:/Users/DEV/Downloads/usage-mods/usage-mods`), renamed only: plugin, command and state names
  carry the `nhatanhai-` prefix. Local marketplace `nhatanhai-usage-mods` at
  `C:/Users/DEV/.claude/local-marketplaces/nhatanhai-usage-mods/`. Its shipped tests pass
  (`claude plugin test`: read-router 1/1, subagent-router 2/2, effort-optimizer 2/2).
- **B**: Harness builds 0.2.0 from `lxbachit03/claude-mods` at `ebec383`.

Isolation: `claude -p --setting-sources local --plugin-dir <one mod>`, so the user-scope plugins
do not load (the init event lists only the mod under test). A fake MCP server
([tools/fakeconn.py](tools/fakeconn.py)) returns a 47,024-character report for `fetch_report`
and `read_artifact`. Fixture files are about 47–49k characters (~12k tokens) with one fact
(a "rollout code") in section 37. Effort tests ran in a real interactive TUI through a ConPTY
driver ([tools/drive.py](tools/drive.py), pywinpty + pyte); screen snapshots are in `evidence/pty/`.

## Read router

| Case | Arm | Tool result chars | Fact in answer | Cost USD |
| --- | --- | --- | --- | --- |
| R1 project file big.md (Haiku main) | N / A / B | 49,350 / **2,561 (notes)** / 49,350 | yes / yes / yes | 0.0049 / 0.0047 / 0.0057 |
| R2 file outside the project | N / A / B | 49,349 / **3,198 (notes)** / 49,349 | yes / yes / yes | 0.0049 / 0.0053 / 0.0057 |
| R3 MCP `fetch_report` | N / A / B | 47,024 / 603 (notes) / 730 (notes), then the model read the 49,348-char raw copy | yes / yes / yes | 0.0048 / 0.0039 / 0.0078 |
| R4 MCP `read_artifact` | N / A / B | 47,024 / **544 (notes)** / 47,024 (passed whole) | yes / yes / yes | 0.0048 / 0.0039 / 0.0056 |
| R5 two turns, Sonnet main: read big.md, then ask 3 details not asked before | N / A / B | turn 2: none / two ranged re-reads (823 + 822) / none | yes / yes / yes | 0.226 / **0.076** / 0.226 |
| R6 Harness `docs-harness/INDEX.md` (10,423 chars) | A / B | **4,463 (notes)** / 11,039 (file) | A: "the text I received is not the file itself", could not quote; B: quoted the lines | 0.0040 / 0.0028 |

Findings:

1. A replaces every Read over ~2,000 tokens with Haiku notes, project files included. On the
   Harness, it replaced `INDEX.md`, the file the mandatory session retrieval reads; the model
   could not quote it (R6). `AGENTS.md` and `CLAUDE.md` pass, `docs-harness/` does not.
2. A did save money where a big file is read once and only some details are needed later: R5
   cost 66% less, and the follow-up was still right because the model re-read ranges (ranged
   Reads pass whole). With a Haiku main model (R1–R4) there was no saving.
3. B passed project files, outside files (file notes are off by default) and `read_artifact`
   whole, and summarised `fetch_report`. In R3 the model then opened B's saved raw copy, so B
   cost more than N in that run: for a connector result the task needs whole, B adds a call.
4. Windows: A's log and ledger use `/bin/sh`. Read router wrote no log and no
   `savings.jsonl` line (only its raw-result files); subagent-router fell back to read and write
   ("shell append failed"). B writes its logs with `$.fs`.

## Sub-agent router (Sonnet main)

| Case | Arm | Sub-agent model | Answer right |
| --- | --- | --- | --- |
| S1 Agent call, no model set | N / A / B | sonnet / **haiku** / **haiku** | yes / yes / yes |
| S2 Agent call with `model: "sonnet"` | N / A / B | sonnet / **haiku (caller's choice overridden)** / sonnet (kept) | yes / yes / yes |

A's own log for S2: `spawn … model sonnet, parent claude-sonnet-5-5` then
`sonnet -> claude-haiku-5-5: fast (confidence 0.98)`. A's judge is Sonnet by default; B's is Haiku.
Costs (0.008–0.079) are too noisy across single cold runs to compare; the mods' own ledgers
estimate $0.019–0.048 saved per routed sub-agent.

## Effort optimizer (interactive TUI, Sonnet, session effort high)

A (original):

1. The typed prompt is dropped ("Prompt dropped by a hook") and a dialog asks "This looks like
   a Low effort task … Switch before Claude starts?" about 1 s later.
2. The prompt text stays in the input box. Pressing Enter re-sends it (dropped again) instead of
   answering; the dialog answers only after the box is cleared (run1 against run2 snapshots).
3. "Switch to Low" ran `/effort low`; Claude Code answered "Set effort level to low (saved as
   your default for new sessions)", then re-sent the prompt and answered "Paris".
4. On the first switch the mod stores `dirty` but no `baseline` (it had not seen a request
   yet); the debug log shows only `$.store.set … dirty`. A restarted session did not put
   the level back (run3). With user settings loaded, that save would replace the user's default
   effort (now `xhigh` in `~/.claude/settings.json`). Not run against real settings.
5. Its log goes through `/bin/sh`, which exits 1 here, so no log file was written.

B (Harness build): no dialog, nothing held. Haiku answered in ~0.95 s; the simple prompt ran at
low for that turn only (status line "effort low this turn (session high)"), the review prompt
kept high. The settings file did not change. B also ran live in the main development session
`cee8dc8f` from 2026-12-11 02:07 (+07): 2 lowered turns, 4 kept (`mod-logs/harness-effort-optimizer.log`).

## Not tested

- A and B loaded together (the current user-scope install loads both); their hooks would both
  act on the same events.
- Long real sessions with warm caches; repeated runs for cost variance.
- A's effort switch against the real user settings file.
