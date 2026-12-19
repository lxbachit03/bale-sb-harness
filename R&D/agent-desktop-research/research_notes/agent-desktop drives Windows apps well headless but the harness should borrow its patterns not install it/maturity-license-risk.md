# agent-desktop (vercel-labs/agent-desktop): maturity, license and risk

Read 2026-12-06. Version read: `v1.4.0` (`43d839c`), HEAD `0cb38a8`. Sources: GitHub REST API (unauthenticated, no 403 hit), npm registry and download API, the cloned repo. Contributor e-mails were not copied; handles only.

## Age, activity and maintainers

### Takeaway

The project is ten months old, very popular, and releases fast. One maintainer wrote most of the code.

### Cited Findings

- **Repo**: created 2026-02-19, 28,279 stars, 2,116 forks, 60 watchers, Apache-2.0, not archived (2026-12-06). — [GitHub API](https://api.github.com/repos/vercel-labs/agent-desktop)
- **History**: first commit `a346f242` on 2026-02-19; 420 commits and 54 tags at HEAD; v1.0.0 on 2026-10-27. — [commits](https://github.com/vercel-labs/agent-desktop/commits/main)
- **Releases**: 52 GitHub releases; recent cadence v1.0.2 (10-30), v1.1.0 (11-03), v1.2.0 (11-05), v1.3.0 (11-12), v1.3.1 (11-13), v1.4.0 (12-01). — [releases](https://github.com/vercel-labs/agent-desktop/releases)
- **npm**: package created 2026-02-23, 51 versions, maintainers `vercel-release-bot` and `lahfir`; 62,077 downloads in the week 2026-11-29..12-05 and 226,872 in the last month. — [npm registry](https://registry.npmjs.org/agent-desktop); [npm downloads API](https://api.npmjs.org/downloads/point/last-week/agent-desktop)
- **Contributors**: lahfir 308 commits, github-actions[bot] 43, detail-app[bot] 26, ctate 22, dependabot 14, Railly 3, others 1 each. — [contributors API](https://api.github.com/repos/vercel-labs/agent-desktop/contributors)
- **Issues and PRs**: 161 issues (27 open), 620 PRs; 112 issues match "windows". — [issues](https://github.com/vercel-labs/agent-desktop/issues)

### Inferences

- Bus factor is about one: lahfir wrote about 73% of commits (308 of 420).
- Six releases in five weeks means the behavior the Harness relies on can change within a month (see the headed-table changes in the architecture note).

### Gaps

- Stars and downloads say nothing about Windows success rates; no independent benchmark of Windows reliability was found.

## Tests and Windows CI

### Takeaway

Windows is a tested platform, on x64 and ARM64 runners, and the workflows are hardened.

### Cited Findings

- **CI**: `ci.yml` has a `test-windows` job on `windows-latest` and `windows-11-arm`; release builds run on both; a separate `windows-capability-probe.yml` probes Windows capabilities. — [.github/workflows](https://github.com/vercel-labs/agent-desktop/tree/v1.4.0/.github/workflows)
- **Supply-chain workflow**: actions pinned by SHA, release metadata consistency check, npm package and publish policy check, Cargo dependency policy, secret and privacy scan, and a `zizmor` workflow audit. — [supply-chain.yml](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/.github/workflows/supply-chain.yml)
- **Windows probes**: `probes/windows/` holds PowerShell probes and captures from a Windows devbox, for example a latency baseline of `snapshot --app notepad.exe -i` at a 155.4 ms median (min of seven runs) [self-reported]. — [cost-baseline-devbox.json](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/probes/windows/24-fixture-e2e/captures/cost-baseline-devbox.json)
- **Docs caveat**: the Windows docs page says its behavior "was not run for these docs". — [windows.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/platforms/windows.mdx)

### Gaps

- CI test content for Windows UI (real apps vs mocks) was not read in detail.

## Open Windows issues that bear on this Harness

### Cited Findings

- **#691** (open, 2026-11-15): Smart App Control blocks the unsigned v1.3.1 exe; the Node launcher shows `spawn UNKNOWN`. — [issue #691](https://github.com/vercel-labs/agent-desktop/issues/691)
- **#562** (closed 2026-12-03): EnumWindows fails inside the Codex sandbox (Medium integrity, Session 1) but works in PowerShell. Diagnostics landed in PR #786 after v1.4.0. — [issue #562](https://github.com/vercel-labs/agent-desktop/issues/562)
- **Typing**: [#459](https://github.com/vercel-labs/agent-desktop/issues/459) (closed; headless type refused SetValue-only Notepad edits); PR [#348](https://github.com/vercel-labs/agent-desktop/pull/348) added `type --interval-ms`; [#362](https://github.com/vercel-labs/agent-desktop/issues/362) and [#640](https://github.com/vercel-labs/agent-desktop/issues/640) fixed paced-burst reporting; [#804](https://github.com/vercel-labs/agent-desktop/pull/804) headless type into native edits (unreleased). The jev-desktop skill notes that per-character key presses can drop characters. — [jev-desktop SKILL.md](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/skills/jev-desktop/SKILL.md)
- **Other**: [#542](https://github.com/vercel-labs/agent-desktop/issues/542) missing VCRUNTIME (closed; static CRT in PR [#782](https://github.com/vercel-labs/agent-desktop/pull/782)); [#567](https://github.com/vercel-labs/agent-desktop/issues/567) AutoSetFocus activated background windows (closed); [#555](https://github.com/vercel-labs/agent-desktop/issues/555) UWP apps have no single `--app` identity (closed); [#817](https://github.com/vercel-labs/agent-desktop/issues/817) UWP launch takes the foreground (open); [#395](https://github.com/vercel-labs/agent-desktop/issues/395), [#400](https://github.com/vercel-labs/agent-desktop/issues/400) background Chromium typing (open).
- **Open PRs relevant here**: [#587](https://github.com/vercel-labs/agent-desktop/pull/587) read-only MCP server mode; [#746](https://github.com/vercel-labs/agent-desktop/pull/746) MCP compact mode + per-call headed opt-in; [#741](https://github.com/vercel-labs/agent-desktop/pull/741) incremental snapshot `--since`.

### Inferences

- #587 and #746 would remove the main risk of a global MCP entry (all-or-nothing `--headed`) and cut per-call tokens. Until they ship, the CLI is the safer way to run it.

## License, advisories, signing, telemetry

### Takeaway

Apache-2.0, no public advisories, Sigstore provenance on release assets, but no Authenticode signature. The binary itself makes no network calls; the network paths are the postinstall fallback and the optional jev-desktop skill.

### Cited Findings

- **License**: Apache-2.0 on GitHub and npm. — [LICENSE](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/LICENSE); [npm registry](https://registry.npmjs.org/agent-desktop)
- **Advisories**: 0 published security advisories (2026-12-06). — [security advisories](https://github.com/vercel-labs/agent-desktop/security/advisories)
- **Provenance**: `release.yml` uses `actions/attest-build-provenance`; release assets include CLI and FFI tarballs per target plus `checksums.txt`; npm shows attestations. The postinstall fallback message suggests `gh attestation verify`. — [release.yml](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/.github/workflows/release.yml); [postinstall.js](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/npm/scripts/postinstall.js)
- **No code signing**: "The binary is unsigned." — [windows.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/platforms/windows.mdx)
- **No HTTP client in the binary**: `Cargo.lock` has none of reqwest, ureq, hyper, curl, sentry or opentelemetry. "Telemetry" in the Rust code means local status records. — [Cargo.lock](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/Cargo.lock)
- **jev-desktop sends UI data off the machine**: the optional skill uses the TypeSafe Jev API (`api.typesafe.ai`, `TYPESAFE_API_KEY`). Each turn posts element roles, names, values up to 60 chars, states and the window title. — [jev-desktop SKILL.md](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/skills/jev-desktop/SKILL.md)

### Inferences

- The unsigned exe is a practical risk on clean Windows 11 machines (Smart App Control) more than a security finding; provenance lets a careful user verify the build.
- jev-desktop must stay off: window values can include private text.

### Gaps

- Release assets were not downloaded, so no checksum or attestation was verified here.
