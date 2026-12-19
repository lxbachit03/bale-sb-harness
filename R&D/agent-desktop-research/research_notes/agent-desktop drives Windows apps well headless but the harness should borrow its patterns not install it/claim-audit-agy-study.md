# agent-desktop (vercel-labs/agent-desktop): claim audit of the earlier agy study

Read 2026-12-06. Study audited: [R&D/agent-desktop-windows-research.md](../../../agent-desktop-windows-research.md) (written by agy, 2026-11-22, against v1.3.1). Each claim was checked against v1.3.1 (`b0b7277b`), v1.4.0 (`43d839c`) and, where it matters, HEAD (`0cb38a8`). Nothing was re-run.

Abbreviations for evidence links: **W131** = [windows.mdx v1.3.1](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/apps/docs/content/docs/platforms/windows.mdx), **W140** = [windows.mdx v1.4.0](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/platforms/windows.mdx), **J** = [json-output.mdx v1.3.1](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/apps/docs/content/docs/json-output.mdx), **SK** = [skills/agent-desktop/SKILL.md v1.3.1](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/skills/agent-desktop/SKILL.md).

## Sections 1, 2 and 3.3

### Takeaway

37 claims: **27 confirmed, 4 wrong, 2 changed since v1.3.1, 4 not verifiable.** The study is accurate on architecture and Windows requirements. Its errors are in the details of the headed-mode list and the error vocabulary, and two of its Windows statements were overtaken by v1.4.0 and HEAD.

### Cited Findings

| # | § | Claim (short) | Verdict | Evidence |
| :-- | :-- | :-- | :-- | :-- |
| 1 | 1 | Companion of agent-browser; docs live under agent-browser.dev/desktop | Confirmed | [docs site](https://agent-browser.dev/desktop); [README](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/README.md) |
| 2 | 1 | Reads the OS accessibility tree (UIA, AX, AT-SPI), not screenshots and pixels | Confirmed | [README](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/README.md); W131 |
| 3 | 1 | Targets Win32, UWP/WinUI, WPF, Electron and shell surfaces | Confirmed (the menu detector excludes WinUI 3/MSIX menus) | W131 |
| 4 | 1 | Ref `@<snapshot_id>:eN`; bare `@eN` refused | Confirmed | J (error example) |
| 5 | 1 | `STALE_REF` or `AMBIGUOUS_TARGET` means take a new snapshot | **Wrong** for `AMBIGUOUS_TARGET`: re-snapshotting identical twins gives the same refusal; act on a distinct control instead. Right for `STALE_REF` | SK lines on `AMBIGUOUS_TARGET` |
| 6 | 1 | Actions click, set-value, type, select, toggle, expand, scroll; verify with snapshot, get or wait | Confirmed | W131 (ref-action row); [src/cli/mod.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/src/cli/mod.rs) |
| 7 | 1 | Envelope fields `version`, `ok`, `command`, `data`/`error` | Confirmed | J |
| 8 | 1 | `disposition.delivery` has three values | **Wrong** (incomplete): three on success; errors carry `delivery_uncertain` (v1.3.1); the v1.4.0 skill adds `unknown` | J; [SKILL.md v1.4.0](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/skills/agent-desktop/SKILL.md) |
| 9 | 1 | `disposition.retry` is `safe` or `unsafe` | Confirmed | J |
| 10 | 1 | Prebuilt Rust binary with version-matched skills (`skills get desktop`, `skills get platform`) | Confirmed | [skills.rs v1.3.1](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/crates/core/src/commands/skills.rs) |
| 11 | 1 | MCP exposes 75 commands as tools over stdio | Confirmed (75 leaf tools from 61 top-level commands; same at v1.3.1, v1.4.0, HEAD) | [src/cli/mod.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/src/cli/mod.rs); [catalog.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/src/mcp/catalog.rs) |
| 12 | 1 | A C FFI library exists | Confirmed | [README](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/README.md); [releases](https://github.com/vercel-labs/agent-desktop/releases) |
| 13 | 2 | Windows 10 1809+ / Server 2019+, x64/ARM64 | Confirmed | W131 |
| 14 | 2 | Must run in the interactive `WinSta0\Default`; Session 0, Server Core, secure desktop, isolated desktop unsupported | Confirmed (docs list Session 0, Server Core, secure desktop, locked desktop, another user's session) | W131 |
| 15 | 2 | `permissions` returns `accessibility: granted`, `automation: not_required` | Confirmed | W131 line 19 |
| 16 | 2 | UIPI: Medium reads an admin app, input blocked with `PERM_DENIED` / `E_ACCESSDENIED` | Confirmed | W131 |
| 17 | 2 | Elevated runs need their own `AGENT_DESKTOP_HOME` | Confirmed | W131 |
| 18 | 2 | Headless steals no focus; covered windows work; a minimized one needs `restore` first | **Changed since v1.3.1**: in v1.4.0 headless `restore` of a minimized window returns `POLICY_DENIED`; it needs `restore --headed` | W131 line 51 vs W140 line 51 |
| 19 | 2 | `type` needs `--headed` | **Changed since v1.3.1** (at HEAD, unreleased): PR #804 lets headless `type` write into native edits and empty fields. Still true in v1.4.0 | W140; [PR #804](https://github.com/vercel-labs/agent-desktop/pull/804) |
| 20 | 2 | right-click, double-click, triple-click, focus, hover, drag, open-system-surface, list-notifications with the Action Center closed need `--headed` | Confirmed | W131 table |
| 21 | 2 | `mouse-*` need `--headed` | **Wrong**: `mouse-down` and `mouse-up` (and `key-down`, `key-up`) fail closed in every mode; only `mouse-click`, `mouse-move`, `mouse-wheel` need headed | W131 "Held input" row |
| 22 | 2 | The list in #19–21 is the full set of headed routes | **Wrong** (incomplete at v1.3.1): omits a scoped `press --app` to a non-frontmost app and every notification dismiss or action. v1.4.0 adds unscoped `press`, `focus-window`, `clipboard-set`, `clipboard-clear`, combo/menu `expand` | W131 rows 35, 40; W140 rows 25, 35, 37, 38 |
| 23 | 2 | 9 surfaces, no `menubar` | Confirmed | W131 |
| 24 | 2 | `quick-settings` returns `INVALID_ARGS` naming `action-center` | Confirmed | W131 line 41 |
| 25 | 2 | PowerShell: single-quote refs (`@` splatting) | Confirmed | W131 "Use PowerShell" |
| 26 | 2 | `launch` takes an absolute path or a System32 exe name, not a display name | Confirmed | W131 |
| 27 | 2 | Blocked hotkeys without `--force`; `cmd`/`meta` = Windows key | Confirmed | W131 |
| 28 | 2 | Chromium/Electron: thin first tree, raise `--timeout-ms` to 30000 | Confirmed | W131 |
| 29 | 2 | Unsigned binary; antivirus or Smart App Control may block it | Confirmed; issue #691 shows it happening | W131; [#691](https://github.com/vercel-labs/agent-desktop/issues/691) |
| 30 | 2 | Because npm bundles the binary, no Mark-of-the-Web / SmartScreen prompt | **Not verifiable** from target sources: the bundle is confirmed ([unpkg](https://unpkg.com/agent-desktop@1.4.0/?meta)), the docs only say SmartScreen warns "on a browser download"; and postinstall can fall back to a curl download | W140; [postinstall.js](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/npm/scripts/postinstall.js) |
| 31 | 2 | `sandbox` is not supported on Windows | Confirmed | [agent-desktop-windows SKILL.md](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/skills/agent-desktop-windows/SKILL.md) |
| 32 | 2 | Platform skill name `skills get agent-desktop-windows` | Confirmed (alias of `windows`) | [skills.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/crates/core/src/commands/skills.rs) line 85 |
| 33 | 3.3 | Global MCP config at `C:\Users\<USER>\.gemini\config\mcp_config.json` | **Not verifiable** from target sources (an Antigravity path). Observed present on this machine, 2026-12-06 | local read of the file |
| 34 | 3.3 | The npm package holds `bin\agent-desktop-win32-x64.exe` | Confirmed | [unpkg](https://unpkg.com/agent-desktop@1.4.0/?meta) |
| 35 | 3.3 | Tools use `additionalProperties: false`; no per-call headed flag; `--headed` is process level | Confirmed (open PR #746 would add a per-call opt-in) | [catalog.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/src/mcp/catalog.rs); [mod.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/src/mcp/mod.rs); [mcp.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/guides/mcp.mdx) |
| 36 | 3.3 | Antigravity shows "75 tools enabled", has no Reload; changing args needs a restart | **Not verifiable** (host UI). The count 75 matches source | — |
| 37 | 3.3 | The MCP process runs on `WinSta0\Default` and so bypasses the `exebox-*` desktop | **Not verifiable** here (local host behavior); consistent with #562 and PR #786 | [#562](https://github.com/vercel-labs/agent-desktop/issues/562) |

Wrong claims: #5 (`AMBIGUOUS_TARGET` advice), #8 (delivery has more than three values), #21 (`mouse-*` all need headed), #22 (headed list incomplete). Changed since v1.3.1: #18 (minimized `restore` now needs headed), #19 (headless `type` at HEAD).

### Inferences

- None of the wrong claims would cause damage on its own; #21 would only produce a fail-closed refusal. The changes in #18 and #22 mean an agent following the agy study on v1.4.0 will meet `POLICY_DENIED` it did not expect, and may be tempted to rerun headed. The vendor's skill forbids that ("Never retry a refusal headed").

### Gaps

- #33, #36, #37 depend on Antigravity, which this study did not run.

## Sections 3.2 and 4 (local experiments, not re-run)

### Takeaway

Not re-run. Source and issues explain four of the five observations.

### Cited Findings

- **§3.2 `EnumWindows` fails in Antigravity's `exebox-*` desktop (LastError 203)**: not re-run. Explained by the interactive-desktop requirement (W131) and the same failure under the Codex sandbox, [#562](https://github.com/vercel-labs/agent-desktop/issues/562). PR [#786](https://github.com/vercel-labs/agent-desktop/pull/786) (HEAD) now retries after attaching to `Default` and reports the window station and desktop; the live docs troubleshooting row names "a sandbox, a service or an ssh login".
- **§4.1 Calculator 7+5=12 with headless clicks**: not re-run. Consistent with headless `click` through InvokePattern (W131 ref-action row).
- **§4.1 `close-app CalculatorApp.exe` → `APP_NOT_FOUND`**: not re-run. Explained by [#555](https://github.com/vercel-labs/agent-desktop/issues/555) (UWP apps have no single `--app` identity; the frame host is `ApplicationFrameHost`).
- **§4.2 ref counts (start menu 114, taskbar 19/20, Notepad context menu 44)**: not re-run; no source can check them. Used only as inputs for token inferences.
- **§4.2 `snapshot --surface menu` → `WINDOW_NOT_FOUND` on WinUI 3**: not re-run. Explained by the docs: the menu detector does not cover WinUI 3/MSIX (W131).
- **§4.2 default `type` repeated characters; `interval_ms: 20` fixed it; `set-value` best**: not re-run. Consistent with PR [#348](https://github.com/vercel-labs/agent-desktop/pull/348) (`--interval-ms`), the paced-burst fixes [#362](https://github.com/vercel-labs/agent-desktop/issues/362) and [#640](https://github.com/vercel-labs/agent-desktop/issues/640), and the jev-desktop skill's note that per-character key presses drop characters.

### Gaps

- §3.1 (install log, `status` output) was outside the audit scope; its description of postinstall (bin link + skill prompt) matches [postinstall.js](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/npm/scripts/postinstall.js).
