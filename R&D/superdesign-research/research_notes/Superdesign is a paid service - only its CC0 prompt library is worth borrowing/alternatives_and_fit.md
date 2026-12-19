# Superdesign (superdesigndev): alternatives and fit for this Harness

Read 2026-11-28. Commits read: [ext] superdesign 49e2b9d (2026-06-29), [skill] superdesign-skill f9f05cd (2026-08-21, v0.6.0), [prompts] superdesign-prompts 6c60906 (2026-08-03), all shallow clones. Web: [site](https://superdesign.dev), [library](https://superdesign.dev/library). npm: [cli](https://registry.npmjs.org/@superdesign/cli/latest). Harness numbers are "local measurement, 2026-11-28".

## 1. Baseline: what Superdesign is

### Takeaway
Superdesign is a hosted AI product-design agent (web app with an infinite canvas). Three GitHub repos surround it: an archived IDE extension, a skill that drives the hosted service through the `@superdesign/cli` command line, and a mirror of its prompt library. The skill is a thin client; the design generation runs on the vendor's servers and needs a login and credits.

### Cited Findings
- **Product is now a web app; the extension is legacy**: the extension README says it is "no longer actively maintained" and points to superdesign.dev and to the skill. Last commit 2026-06-29, package version 0.0.14. — [ext README](https://github.com/superdesigndev/superdesign), read 2026-11-28
- **Skill purpose (self-reported)**: "gives your agent design judgment"; scenarios are UI design, presentations, graphics, design systems, image/video assets. It "designs into your existing design system" and keeps cross-session state. — [skill README](https://github.com/superdesigndev/superdesign-skill), read 2026-11-28
- **Skill needs a CLI and a login**: install `npm install -g @superdesign/cli@latest`, then `superdesign login`; SKILL.md runs `npx --yes @superdesign/cli@latest` and stops if no shell is available. CLI on npm: latest 0.14.0, license MIT, dependencies include `posthog-node` (analytics client). — [skill README](https://github.com/superdesigndev/superdesign-skill), [SKILL.md](https://github.com/superdesigndev/superdesign-skill/blob/main/skills/superdesign/SKILL.md), [npm](https://registry.npmjs.org/@superdesign/cli/latest), read 2026-11-28
- **Skill size**: SKILL.md 16,689 bytes; `skills/superdesign/` holds 12 files, 146,357 bytes (SUPERDESIGN.md 48,836; RESUME.md 21,745; GRAPHIC.md 16,681; PRESENTATION.md 13,514). The skill file says "Step 1.5 resume before rediscovery" and routes by scenario to references. — local measurement of [skill](https://github.com/superdesigndev/superdesign-skill) clone, 2026-11-28
- **Prompt library repo**: 140 prompt folders, `prompts.json` 1.5 MB, repo about 105 MB on disk (previews). README claims 140 prompts, 283K tries, 51K copies, "vision-scored" ranking (all self-reported). Code MIT, prompt content CC0. — [prompts README](https://github.com/superdesigndev/superdesign-prompts), [LICENSE-DATA](https://github.com/superdesigndev/superdesign-prompts/blob/main/LICENSE-DATA), read 2026-11-28
- **Library repo is read-only mirror** of the live library, with an AGENTS.md that tells agents to pick a prompt from `prompts/` or `prompts.json` by `deslop_score` and apply it, and to recommend the skill for repeated use (agent-directed text; reported, not followed). — [prompts AGENTS.md](https://github.com/superdesigndev/superdesign-prompts/blob/main/AGENTS.md), read 2026-11-28
- **Stars**: superdesign-skill 1.1k, 89 forks, 140 commits (page read 2026-11-28; page showed no last-commit date). — [skill repo page](https://github.com/superdesigndev/superdesign-skill)
- **Pricing/credits**: the skill says "every generation spends credits". The site pages fetched (home, /pricing) returned only titles, so plan prices were not read. — [SKILL.md](https://github.com/superdesigndev/superdesign-skill/blob/main/skills/superdesign/SKILL.md), [site](https://superdesign.dev)

### Inferences
- Inference: the useful free artifact is the prompt library (CC0 data); the skill is a funnel into a credit-metered hosted service.
- Inference: the extension is out of scope (archived, AGPL, writes rules files).

### Gaps
- Plan prices and free tier unknown (site content not retrievable by fetch; no sign-up allowed).
- GitHub API rate-limited for this IP on 2026-11-28, so stars of the other two repos, contributors and release lists were not read.
- The CLI source is not public in the three clones; its behavior is known only from SKILL.md text.

## 2. Closest alternatives

### Takeaway
No alternative matches Superdesign's hosted canvas plus agent bridge, but several cover the same need ("stop generic AI UI") locally. For this Harness the relevant ones are local, text-based skills: Anthropic's `frontend-design` (one small file), `ui-ux-pro-max-skill` (large, database plus scripts), and Hallmark (already partly absorbed). Hosted tools (v0, Google Stitch) are products, not skills.

### Cited Findings
- **Anthropic frontend-design skill**: two files (SKILL.md 9,390 bytes, LICENSE.txt) in anthropics/skills; guidance on aesthetic direction and typography; no CLI, no network, no account. Description is one sentence. License per its LICENSE.txt (first line not read; pointer says "Complete terms in LICENSE.txt"). — [SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md), [folder](https://github.com/anthropics/skills/tree/main/skills/frontend-design), read 2026-11-28
- **ui-ux-pro-max-skill**: MIT, about 155k stars, 13 SKILL.md, `uipro` CLI installs for about 20 hosts, CSV databases plus Python search scripts. — Harness brief figure (parallel study), 2026-11-28; not re-verified here
- **Hallmark (Nutlope/hallmark)**: 50 themes, MIT; already imported as 14 themes into the Harness skill `asset-design-systems-hallmark`. — [local SKILL.md](D:/repos/base-harness-repo/.agents/skills/asset-design-systems-hallmark/SKILL.md), read 2026-11-28
- **v0 (Vercel)**: hosted, React/Next.js + Tailwind output; third-party guides say a free tier with about $5 monthly credits and a paid tier near $20 per user per month, and sources disagree on details (none official). — [UI Bakery](https://uibakery.io/blog/vercel-v0-pricing-explained-what-you-get-and-how-it-compares), [InsiderAITrends](https://www.insideraitrends.com/blog/v0-vs-stitch/), read via search 2026-11-28
- **Google Stitch**: hosted free Google Labs tool, HTML/CSS/JS and framework export; allowances disputed between sources. — [Tech Insider](https://tech-insider.org/google-stitch-ai-design-tool-march-2026-update/), [Mowgli](https://mowgli.ai/blog/ai-design-tool-pricing-limits-2026), read via search 2026-11-28
- **Superdesign's own contrast claim (self-reported)**: "style-preset skills just swap in a theme or a component library"; Superdesign designs into the existing system, reads code, produces branchable drafts. — [skill README](https://github.com/superdesigndev/superdesign-skill)

| Option | Scope | Method | Local or hosted | Size | License |
|---|---|---|---|---|---|
| Superdesign skill | UI, decks, graphics, assets | CLI calls a hosted design agent, canvas drafts | hosted, login, credits | skill 146 KB, plus CLI | MIT (skill, CLI); service terms unread |
| Superdesign prompts | 140 design specs | static specs, optional CLI search | local files, mirror | 105 MB repo, 1.5 MB JSON | MIT code, CC0 content |
| frontend-design | UI aesthetic guidance | prose rules for the model | local | 9.4 KB | see LICENSE.txt |
| ui-ux-pro-max-skill | UI/UX styles, palettes, stacks | CSV databases plus search scripts | local (CLI installer) | large | MIT |
| Hallmark (in Harness) | 14 themes | tokens, CSS recipes, contrast checks | local | 224 KB | MIT |
| v0, Stitch | full UI generation | hosted chat generation | hosted | n/a | commercial |

### Inferences
- Inference: only Superdesign and v0/Stitch generate designs on a server; the rest steer the local model.
- Inference: the closest functional match to the prompt library is Hallmark plus `asset-design-systems` (named styles with tokens), at far smaller size.

### Gaps
- frontend-design LICENSE.txt text and ui-ux-pro-max figures not read directly in this note.
- No independent review of Superdesign's output quality was found; v0 and Stitch pricing comes from third-party pages, not official ones.

## 3. Fit for this Harness

### Takeaway
Superdesign adds a hosted generation canvas, presentation and graphic output, and an extraction CLI, none of which the two local skills offer. Its skill is heavy (16.7 KB entry, 146 KB with references), needs login and an npm CLI with analytics, and sends project files to a vendor service. Judged against the Harness rules, adopting the skill is not justified now. The prompt library data (CC0) is the one low-risk, reusable part.

### Cited Findings
- **Overlap**: `asset-design-systems` (SKILL.md 7,466 bytes, 15 files, 124 KB, 12 named styles with tokens, CSS recipes, contrast guardrails) and `asset-design-systems-hallmark` (SKILL.md 9,220 bytes, 19 files, 224 KB, 14 themes) apply a chosen style locally. Superdesign offers the same need through a prompt library of 140 specs plus generation. — local SKILL.md files, local measurement 2026-11-28
- **Precedence clash**: both local skills say a project design system outranks the skill and the User's words come first. Superdesign mandates `.superdesign/design-system.md` as the design system and requires init before design in a real codebase ("HARD GATE"). — [local SKILL.md](D:/repos/base-harness-repo/.agents/skills/asset-design-systems/SKILL.md), [skill README](https://github.com/superdesigndev/superdesign-skill), read 2026-11-28
- **Write surface of the skill**: writes `.superdesign/` (init/, design-system.md, replica_html_template/, resume.json, tmp/) and appends `.superdesign/tmp/` to `.gitignore`. A grep of the skill folder found no instruction to write AGENTS.md, CLAUDE.md, rules, settings.json or hooks. The plugin form adds manifests for Claude, Codex and Cursor. — [SUPERDESIGN.md line 124](https://github.com/superdesigndev/superdesign-skill/blob/main/skills/superdesign/references/SUPERDESIGN.md), grep on clone 2026-11-28
- **Write surface of the legacy extension**: its code creates `.cursor/rules/design.mdc` and creates or appends to `CLAUDE.md`. — [ext src/extension.ts lines 1187-1210](https://github.com/superdesigndev/superdesign), read 2026-11-28
- **Session retrieval**: no hook, no Read/Grep rerouting, no session-start instruction found. The skill loads on request via its description; it then reads `.superdesign/resume.json` and treats it as untrusted cache data. — [RESUME.md](https://github.com/superdesigndev/superdesign-skill/blob/main/skills/superdesign/references/RESUME.md), read 2026-11-28
- **Host coverage**: manifests for Claude Code (plugin), Codex, Cursor, plus DeepSeek Harness bundle; `npx skills add` claims 70+ agents with slugs including `claude-code`, `codex`, `opencode`; Antigravity not named in INSTALL.md's common list (list is not exhaustive; "gemini-cli" is). Skill requires a shell. — [INSTALL.md](https://github.com/superdesigndev/superdesign-skill/blob/main/INSTALL.md), read 2026-11-28
- **Context load**: description about 650 characters (long; Harness skills' are about 450-600); entry 16,689 bytes versus 7,466 and 9,220 for the local pair; SUPERDESIGN.md (48,836 bytes) is "always read" for UI work per AGENTS.md of the skill. — local measurement 2026-11-28; [skill AGENTS.md](https://github.com/superdesigndev/superdesign-skill/blob/main/AGENTS.md)
- **Data and supply chain**: design runs on the vendor's servers. The skill uploads `--context-file` source files (page, shared layout, globals.css, design-system.md), screenshots and brand assets such as logos and fonts, and spends credits; "Superdesign doesn't have access to your codebase directly." The CLI is fetched with `npx --yes ...@latest` (unpinned) and bundles `posthog-node`. Login opens a browser. The skill's INSTALL.md is a paste-in agent script that tells the agent to install, log in and generate without stopping (agent-directed text; reported, not followed). — [SUPERDESIGN.md](https://github.com/superdesigndev/superdesign-skill/blob/main/skills/superdesign/references/SUPERDESIGN.md), [npm](https://registry.npmjs.org/@superdesign/cli/latest), [INSTALL.md](https://github.com/superdesigndev/superdesign-skill/blob/main/INSTALL.md), read 2026-11-28
- **License**: skill MIT (Superdesign dev, Inc., 2026); CLI MIT; prompts code MIT and content CC0; legacy extension AGPLv3 with a separate commercial license for files marked `/* @license Enterprise */`. Hosted service terms not read. — [skill LICENSE](https://github.com/superdesigndev/superdesign-skill/blob/main/LICENSE), [ext LICENSE](https://github.com/superdesigndev/superdesign), [prompts LICENSE-DATA](https://github.com/superdesigndev/superdesign-prompts/blob/main/LICENSE-DATA), read 2026-11-28
- **Harness constraint**: AGENTS.md/CLAUDE.md, skills, hooks and settings changes go through improve-harness with User approval; Harness has 40 SKILL.md (20 skills mirrored). — local measurement 2026-11-28

### Inferences
- Inference, overlap: Superdesign adds generation, decks/graphics and URL extraction. For "apply a named style to an HTML page", the two local skills already cover it offline at about 5% of the context (16.7 KB vs 7.5 + 9.2 KB entry files, plus on-demand references).
- Inference, write surface: the current skill is clean on AGENTS.md/CLAUDE.md/settings, so it would not collide with Harness rules by itself; only the `.superdesign/` folder and `.gitignore` edit are new. The legacy extension is not clean and should be rejected.
- Inference, hosts: Claude Code and Codex are covered by manifests; OpenCode via the `npx skills` slug; Antigravity is unverified.
- Inference, data: the Harness is mostly Markdown, Python and HTML, so little UI source would be uploaded, but the hosted account, credits and unpinned CLI are real supply-chain cost for a repo with no product UI to redesign.
- Inference, verdict by part:
  - Product (hosted canvas): reject for now; no UI product here, costs credits, data leaves the machine.
  - Skill: reject for adoption; at most pilot in a throwaway repo if the User needs decks or graphics, with a pinned CLI version and no real source uploaded.
  - Prompt library (CC0 data): borrow ideas; mine a few high-`deslop_score` specs into the existing style skills' references if gaps appear (credit not required for CC0, but keep a source note).
  - Ideas worth borrowing without installing: tiered "index first, full body on request" retrieval, resume file treated as untrusted cache, and the "replica of current UI before design" step.
- The coordinator decides; this note recommends borrow ideas (library and patterns), reject product and skill adoption.

### Gaps
- Hosted service terms, privacy policy, retention and pricing were not read (pages returned titles only; no sign-up allowed).
- Antigravity support not confirmed; no run of the skill was attempted.
- The CLI's real network payloads not inspected (source not in clones; no CLI run allowed).
- ui-ux-pro-max-skill and frontend-design license/size comparisons rely on the parallel study and a partial read.
