# Desktop and browser control

Read this file when a task drives a web page or a Windows app through its UI. It
says which tool each host uses. User choice, 2026-12-07
([Base #130](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1207-desktop-control-routing.md)); evidence in the
[agent-desktop study](../R&D/agent-desktop-research/reports/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it.md)
and the [Playwright CLI study](../R&D/playwright-cli-research/reports/Playwright%20CLI%20is%20cheap%20per%20command%20but%20not%20per%20task%20-%20keep%20it%20for%20agy%20only.md).

## Which tool

| Host | Web page | Windows app |
| :--- | :--- | :--- |
| Codex on Windows when agent-desktop is requested or selected | [Direct CLI](#codex-on-windows) in the desktop browser | [Direct CLI](#codex-on-windows) |
| Claude, terminal `claude` with Code Mode on | Built-in browser; Claude in Chrome when the User asks (`utilizing-tools-claude`) | `agent-desktop` CLI through Bash, headless ([Claude route](#claude-route-agent-desktop-cli-in-code-mode)) |
| Claude, any other session (desktop app, IDE, Code Mode off) | Same as above | Stop and tell the User that Windows-app control runs only in terminal `claude` with Code Mode; go on only as the User answers |
| Antigravity (`agy`) | `playwright-cli` through `run_command`: the browser note in `utilizing-tools-agy` owns the steps | The global `agent-desktop` MCP entry ([agy route](#agy-route-global-agent-desktop-mcp-entry)) |

**Code Mode check.** Run `printenv CLAUDE_CODE_EXPERIMENTAL_CODE_MODE CLAUDE_CODE_ENTRYPOINT`.
Code Mode is on when the first is `1` and the second is `cli` (interactive
terminal) or `sdk-cli` (`claude -p`). The Claude desktop app reports
`claude-desktop` and never runs Code Mode, even with the flag set. Any other
value: ask the User.

## Codex on Windows

For agent-desktop tasks, including “agent desktop” and routed skills, invoke
`agent-desktop` directly in PowerShell. Never use `computer-use`, an embedded
browser or MCP as a substitute. Other browser tasks keep their usual routing.

1. Check `Get-Command agent-desktop` and `agent-desktop --version`. Read
   `agent-desktop skills get desktop` and `agent-desktop skills get platform`
   once per session. If unavailable or blocked, stop and report the blocker.
   Do not install tools, retry a refusal with elevated input or switch tools.
2. For a public URL in the default Windows browser, pass the validated HTTPS
   URL as one argument. Example for a requested Wikipedia page:
   `agent-desktop launch "$env:WINDIR\System32\rundll32.exe" --arg 'url.dll,FileProtocolHandler' --arg 'https://vi.wikipedia.org/'`.
   Honor a named browser. Check for an existing result before retrying.
3. Use `agent-desktop list-windows` to identify the requested window. For UI
   actions, run `agent-desktop snapshot --window-id <id> -i --compact`, act by
   current ref and refresh. Inspect only the target. Verify the visible title
   and, when needed, page or address from fresh CLI output. Launch success
   alone proves nothing about the page. Keep a requested visible result open.

## Claude route: agent-desktop CLI in Code Mode

The CLI keeps each snapshot's JSON (about 10k characters) in the code tool, so a
command costs about 0.6k tokens of context instead of 1.7k (pilot, 2026-12-06).

1. `agent-desktop --version` (1.3.1 is installed globally). When it is missing,
   report it; installing, an MCP entry or `npx skills add` needs the User's
   authority.
2. Read `agent-desktop skills get desktop` once per session: the binary's own
   guide to the snapshot and ref loop, matched to its version.
3. Run each command from the code tool, parse its JSON there, and print only what
   the next step needs: window id, refs, the text you verify, `ok`.
4. Loop: `list-windows`; `snapshot --window-id <id> -i --compact`; act by ref
   (`click '@<snapshot_id>:eN'`); snapshot again to verify, because a click
   reports `delivered_unverified`.
5. Snapshot only the windows the task names; other windows can hold the User's
   private text. Close any app the task opened.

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
- Observe by snapshot text first; a screenshot only for a visual check.
- A refusal is a stop to report, as in the Claude route.

[Harness index](INDEX.md)
