# Desktop and browser control

Read this file when a task drives a web page or a Windows app through its UI. It
says which tool each host uses.

## Which tool

| Host | Web page | Windows app |
| :--- | :--- | :--- |
| Codex on Windows | [Codex browser selection](#codex-on-windows) per step | [Agent Desktop CLI](#direct-agent-desktop-cli) by default |
| Claude, terminal `claude` with Code Mode on | Built-in browser; Claude in Chrome when the User asks (`utilizing-tools-claude`) | `agent-desktop` CLI through Bash, headless ([Claude route](#claude-route-agent-desktop-cli-in-code-mode)) |
| Claude, any other session (desktop app, IDE, Code Mode off) | Same as above | Stop and tell the User that Windows-app control runs only in terminal `claude` with Code Mode; go on only as the User answers |
| Antigravity (`agy`) | `playwright-cli` through `run_command`: the browser note in `utilizing-tools-agy` owns the steps | The global `agent-desktop` MCP entry ([agy route](#agy-route-global-agent-desktop-mcp-entry)) |

**Code Mode check.** Run `printenv CLAUDE_CODE_EXPERIMENTAL_CODE_MODE CLAUDE_CODE_ENTRYPOINT`.
Code Mode is on when the first is `1` and the second is `cli` (interactive
terminal) or `sdk-cli` (`claude -p`). The Claude desktop app reports
`claude-desktop` and never runs Code Mode, even with the flag set. Any other
value: ask the User.

## Targeted reads with agent-desktop

1. Scope each read to the requested window ID. For a known control use
   `agent-desktop find --window-id <id> --role button --name '<label>' --exact`
   with its actual role. Require one complete, unambiguous match. Check the
   returned name, role, state and current ref. On success, use that ref
   directly. Skip the snapshot when the match supplies all required evidence.
2. For discovery, missing or multiple matches, or truncated results, use
   `agent-desktop snapshot --window-id <id> -i --compact`. Omit `-i` when
   static labels matter. If identity remains uncertain, stop and ask.
   A refusal ends the task immediately, including during discovery.
3. After acting, read the same window again. For a changing value, use
   `find` with a stable label or prefix and check the full observed value.
   For example, use `find --window-id <id> --role statictext --name 'Display is'`
   on English Calculator. If the task requires a before/after comparison,
   read the value this way before selecting the control too.
   Use a fresh snapshot when the result needs context. A click response
   alone cannot verify the outcome. Check focus only when relevant by reading
   `is_focused` on the matching `list-windows` entry. Never move focus to test it.
4. Parse CLI JSON locally. Return only the window ID, relevant matches and
   refs, completeness, delivery and retry status, and observed result.
   Preserve the failed command and error on failure. Copy the reported
   disposition without inferring it from the error code. Use screenshots only
   for visual checks.

## Codex on Windows

For explicit Agent Desktop requests use the direct agent-desktop CLI, including for Brave. Do not substitute Computer Use. If unavailable, report the blocker.

Honor the User's explicit tool, browser and session first. For each remaining
step use the first matching row. A named browser alone selects the browser,
not a different tool for its native controls.

| Target or requirement | Default tool |
| --- | --- |
| Windows app, browser address bar, browser menu or native file dialog | [Agent Desktop CLI](#direct-agent-desktop-cli) |
| Page in an existing tab or signed-in session | Codex browser tools in the matching connected Chrome or Edge session. Keep a specified tab in its original browser. Ask which session if ambiguous. |
| Repeatable web tests or scripted browser automation in isolation | Installed `playwright-cli` in a dedicated session. Verify the executable and version first. |
| Other page content, including forms and menus inside the page | Codex built-in browser (in-app browser by default) |

Use the host's browser instructions. Read scoped text or locate a known element
first. Use a snapshot for discovery or ambiguity and screenshots for visual
checks. Verify the updated page after acting. For a handoff, confirm the actual
artifact or destination (for example, the completed download and its path),
then identify the receiving window or tab afresh. Never reuse refs across tools.
An embedded tab may lack a separately addressable Windows window.

If the required tool, session or handoff is unavailable, report the missing
capability and ask before substituting a different tool or profile. Never bypass
a refusal. Do not install tools or enable browser access without authorization.

### Direct Agent Desktop CLI

For the Windows default or an explicit agent-desktop request (including
“agent desktop” for a web page), call
`agent-desktop` directly in PowerShell. Never substitute Computer Use, an
embedded browser or MCP. For an explicit comparison, follow the Base Harness
`benchmarks/agent-desktop-vs-codex-computer-use/README.md` guide.
Run each named tool independently. Never credit one tool for another's work.

1. Check `Get-Command agent-desktop` and `agent-desktop --version`. Read
   `agent-desktop skills get desktop` and `agent-desktop skills get platform`
   once per session. Stop on missing tooling or policy denial. Report the
   error without installing, elevating or retrying with force.
2. Identify the requested window with `agent-desktop list-windows --app brave.exe`
   (adapt to the target). Follow [targeted reads](#targeted-reads-with-agent-desktop).
   If private snapshot storage fails a DACL check, use a fresh state root
   for this process only, preserving the same path across related commands:
   `$env:AGENT_DESKTOP_HOME = Join-Path $env:TEMP ([guid]::NewGuid().ToString())`.
   Stop if that fails. Never weaken existing permissions.
3. Use a current ref with `agent-desktop click '@<snapshot_id>:eN'` and
   refresh after actions. For a new tab, record tab count and existing matches
   first. Use the named browser's New tab control and address bar. For a
   public HTTPS URL when the requested browser is the verified default,
   Windows can also dispatch the URL directly:
   `agent-desktop launch "$env:WINDIR\System32\rundll32.exe" --arg 'url.dll,FileProtocolHandler' --arg 'https://vi.wikipedia.org/'`.
4. For browsers, verify title and address in a fresh read. For a new tab verify the
   additional tab and preservation of prior matches. Check before retrying.
   A focus failure alone never warrants opening another tab.
   Keep the requested result visible and report any unverified step.

## Claude route: agent-desktop CLI in Code Mode

The CLI keeps each snapshot's JSON (about 10k characters) in the code tool, so a
command costs about 0.6k tokens of context instead of 1.7k (pilot, 2026-12-06).

1. `agent-desktop --version` (1.3.1 is installed globally). When it is missing,
   report it; installing, an MCP entry or `npx skills add` needs the User's
   authority. Steps: [setup](../.agents/skills/desktop-control/setup/README.md).
2. Read `agent-desktop skills get desktop` once per session: the binary's own
   guide to the snapshot and ref loop, matched to its version.
3. Run each command from the code tool. Identify the requested window with
   `list-windows`, then follow [targeted reads](#targeted-reads-with-agent-desktop)
   for selection, ref actions and verification.
4. Close only temporary windows opened for this task.

Headless only. A refusal (`POLICY_DENIED`) is a stop: report the command and the
refusal to the User. A headless refusal is never retried with `--headed` or
`--force`.

## agy route: global agent-desktop MCP entry

The User keeps the Antigravity global `mcp_config.json` entry
`agent-desktop` with `args: ["mcp", "--headed"]` (2026-12-07). That file is
outside the repository and belongs to the User. Headed means every tool call
has the real mouse and keyboard of the User's desktop and can take the
foreground.

- Before the first action, tell the User which window you will drive.
- Act only on the windows and actions the task names.
- Use the MCP equivalents of [targeted reads](#targeted-reads-with-agent-desktop).
  If the server lacks targeted search, use scoped snapshot text.
- A refusal is a stop to report, as in the Claude route.

[Harness Index](INDEX.md)
