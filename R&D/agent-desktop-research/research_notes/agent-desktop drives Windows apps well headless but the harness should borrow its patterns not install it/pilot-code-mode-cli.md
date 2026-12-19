# agent-desktop (vercel-labs/agent-desktop): bounded pilot from terminal Claude Code, Code Mode off and on

Run on 2026-12-06 (about 23:40–23:55 local), authorized by the User ("Run the pilot"). Tools: `agent-desktop` 1.3.1 already installed globally on this machine (the study read 1.4.0; nothing was installed or upgraded), Claude Code 2.1.337 as `claude -p`, model `claude-haiku-5-5`. Scripts and logs stayed in the session scratchpad (`ad-pilot/run-pilot.ps1`, `run-mcp-load.ps1`, `*.jsonl`). Every figure below is **[measured]** from the `usage` fields of the stream-json logs, one run per configuration.

## 1. Does the CLI reach the desktop from terminal Claude Code?

### Takeaway
Yes. A `claude -p` started from the Terminal panel ran `agent-desktop` through its Bash tool in the interactive desktop. Headless only, it listed windows, snapshotted Calculator, computed 7 + 5 = 12 by ref clicks, closed Calculator and confirmed it was gone. No command was refused, and no `--headed` or `--force` was used.

### Cited Findings
- **All 9 commands returned `ok: true`** in both runs: `list-windows`, `snapshot --window-id <id> -i --compact`, four `click`, a second snapshot, `click` on Close Calculator, `list-windows`. Each click reported `delivered_unverified`; the second snapshot ("Display is 12") was the verification.
- **Output sizes per command** (characters of the JSON envelope): `list-windows` 2,054–2,057 (1,785 after close); interactive compact snapshot of Calculator 10,327–10,918; `click` 384.
- **Session start inside the Harness repo** (first baseline, cwd = repo): the agent ran the Harness session retrieval before the task: 26 tool calls, 15 model calls, 696k cache-read tokens, $0.0197. The measured runs below used an empty working folder instead.
- **No side effects found**: after the runs no `CalculatorApp.exe` was running, `git status` showed only the two new study folders, and `~/.claude/settings.json` was unchanged (last modified 2026-12-03).

### Inferences
- Inference: the `exebox` failure that the earlier agy study saw belongs to the Antigravity shell sandbox, not to agent-desktop. Claude Code's own shell does not have it on this machine.

### Gaps
- One app (Calculator), one run per mode. Notepad was not used, because Windows 11 Notepad restores earlier tabs and could have exposed the User's text.

## 2. Code Mode off vs on: the same task

### Takeaway
Code Mode kept the agent-desktop JSON out of the model's context. Context grew by 5.5k tokens over the task instead of 15.6k, and cache reads halved. The dollar cost was the same, because the task was short and cache writes dominate on Haiku.

### Cited Findings

| Measure | Code Mode off | Code Mode on |
| :--- | ---: | ---: |
| Model calls | 8 | 15 |
| Context at first call (tokens) | 24,423 | 22,435 |
| Context at last call (tokens) | 40,035 | 27,909 |
| Growth over the task | +15,612 | +5,474 (−65%) |
| Cache-read tokens, whole run | 241,422 | 124,881 (−48%) |
| Cache-write tokens | 26,827 | 27,171 |
| Output tokens | 63 | 30 |
| Cost (USD) | 0.00869 | 0.00883 |
| Duration | 22.4 s | 26.5 s |

- In Code Mode all 9 agent-desktop calls carried `toolu_cc_` ids, which means they ran inside the code tool, so their results stayed in the REPL rather than in the transcript.

### Inferences
- Inference: the saving scales with task length. Each later model call rereads a context about 12k tokens smaller, so a longer desktop task gains more than this short one did.

### Gaps
- Single runs; model call count doubled in Code Mode, which may vary run to run.

## 3. Fixed load of the 75 MCP tools, Code Mode off vs on

### Takeaway
Loaded through a temporary `--mcp-config` (headless `mcp`, no `--headed`, `--strict-mcp-config`), the 75 agent-desktop tools cost about 1.9k tokens at session start with Code Mode off and about 0.5k with it on. Neither mode paid the ~10.6k tokens of the full definitions that the token note estimated, because Claude Code defers MCP tool definitions.

### Cited Findings

| Probe ("Reply OK", no tool call) | Tools listed | First-call context (tokens) | Added by 75 tools |
| :--- | ---: | ---: | ---: |
| Code Mode off, no MCP | 27 | 29,351 | — |
| Code Mode off, agent-desktop MCP | 102 | 31,291 | +1,940 |
| Code Mode on, no MCP | 27 | 24,904 | — |
| Code Mode on, agent-desktop MCP | 102 | 25,392 | +488 |

- Both MCP runs reported the server as `connected`. The temporary MCP processes exited with their runs.
- Three other `agent-desktop mcp --headed` processes were running during the pilot, started 2026-12-05 11:17 and 2026-12-06 13:56 / 15:37 by other parent processes. They match the global Antigravity entry in `mcp_config.json`, were not started by the pilot, and were left alone.

### Inferences
- Inference: the ~10.6k-token full load applies to hosts that load all MCP definitions up front (the Antigravity entry), not to Claude Code. For Claude Code, Code Mode cuts the deferred listing from ~1.9k to ~0.5k tokens, and the CLI route has no fixed load at all.
- Inference: the larger win from Code Mode is per action (section 2), not the fixed load.

### Gaps
- Not measured: an MCP task run (tool calls through MCP) in either mode, the Claude desktop app (Code Mode does not run there), and other hosts.
