# Superdesign (superdesigndev): prompt library and superdesign-prompts repo

Read 2026-11-28. Repo clone `superdesign-prompts` at commit 6c60906 (2026-08-03), `superdesign-skill` at f9f05cd (2026-08-21). Sources: [Library page](https://superdesign.dev/library) (client-rendered shell; only title and meta description readable), [Prompts repo](https://github.com/superdesigndev/superdesign-prompts) (README, AGENTS.md, LICENSE, LICENSE-DATA, prompts.json, DROPPED.md), [Skill repo](https://github.com/superdesigndev/superdesign-skill) (README, INSTALL.md), [Harness skill](D:/repos/base-harness-repo/.agents/skills/asset-design-systems/SKILL.md) (local).

## 1. What the library contains, ranking, consumption

### Takeaway
The library is a collection of design prompts. Each is a full design spec (JSON with colors, fonts, spacing, motion, per-section prompts) with a rendered preview and usage counts. The live site claims "hundreds" of prompts; the repo mirror holds 140. A user copies the prompt, runs it live on the Superdesign canvas, or lets the Superdesign skill search and pull it through the `superdesign` CLI.

### Cited Findings
- **Item type**: "design prompts — each a full design spec with a live preview and real usage data" (self-reported). Most are full specs; "a handful are drop-in interactions and effects". — [Prompts repo README](https://github.com/superdesigndev/superdesign-prompts)
- **Site size (self-reported)**: meta description says "hundreds of UI and design prompts: dashboards, landing pages, components, animations and visual styles", "free, open". Exact live count not readable (page is an SPA; fetch returned only the title). — [Library page](https://superdesign.dev/library)
- **Mirror size**: 140 prompts in `prompts.json` (local count, 2026-11-28); README badge and stats say 140 prompts, 283K tries, 51K copies, "1.7M+ real runs" (self-reported, synced 2026-08-03). AGENTS.md says 150 and DROPPED.md says 120 cutoff, 844 of 964 dropped: the repo text is internally inconsistent. — [README](https://github.com/superdesigndev/superdesign-prompts), [DROPPED.md](https://github.com/superdesigndev/superdesign-prompts/blob/main/DROPPED.md)
- **Categories (18, counts from prompts.json, 2026-11-28)**: Design Systems & Styles 14, Animations & Backgrounds 12, Components 12, Pricing Pages 12, Forms & Contact 12, Auth & Login 11, Waitlist & Coming Soon 10, Mobile Apps 10, Landing Pages 9, Onboarding 8, Email & Newsletter 7, Dashboards 6, E-commerce 5, Portfolios 5, Blog & Editorial 3, Other 2, AI Chat 1, Calendar 1. Also `page-types/` (15 folders) and `systems/` (140 folders). — [prompts.json](https://github.com/superdesigndev/superdesign-prompts/blob/main/prompts.json)
- **Ranking, two layers**: (a) the mirror is a usage cut: `score = copyCount*2 + tryCount`, top-N kept. (b) Each item has `deslop_score` and `visual_score` (0-10), "vision-scored for design quality on the rendered preview". The README leaderboard is "ranked by design quality". Score spread in the mirror: deslop 8 = 48 items, 9 = 27, 7 = 19, 2 = 15, rest lower. 12 of 140 items show zero copies and tries. The scoring model and rubric are not published. — [README](https://github.com/superdesigndev/superdesign-prompts), [DROPPED.md](https://github.com/superdesigndev/superdesign-prompts/blob/main/DROPPED.md)
- **Consumption, three ways (self-reported)**: copy-paste into any agent; `npx skills add superdesigndev/superdesign-skill`, then the agent runs `superdesign search-prompts --tags|--query` and `superdesign get-prompts --slugs <slug> [--full]`; "Try live" on the Superdesign canvas. — [README](https://github.com/superdesigndev/superdesign-prompts), [Skill README](https://github.com/superdesigndev/superdesign-skill)
- **Machine access**: `prompts.json` and `prompts.csv` (fields: rank, slug, title, category, industry, tags, copyCount, tryCount, try_url, author, prompt). AGENTS.md tells agents to sort by `deslop_score` and follow the spec's tokens exactly. This is an agent-directed instruction in a target file: reported as a finding, not followed. — [AGENTS.md](https://github.com/superdesigndev/superdesign-prompts/blob/main/AGENTS.md)
- **Login**: the skill's INSTALL.md runs `superdesign login` (browser) as a mandatory step and says generation is paid; skill AGENTS.md calls `search-prompts` and `get-prompts` "read-only commands". Whether those two work logged-out is not stated. — [INSTALL.md](https://github.com/superdesigndev/superdesign-skill/blob/main/INSTALL.md)

### Inferences
- Inference: the "usage-ranked, vision-curated" label is accurate for the mirror but the quality score comes from an unpublished model judging screenshots, so it measures looks, not token correctness or accessibility.
- Inference: the repo can be consumed with no CLI, account or network after clone; only `try_url` links need the site.

### Gaps
- Live item count, live category list and per-item page fields could not be read: the site is a client-rendered SPA and the fetch tool saw only the title. A browser pass would settle it.
- No independent review of the library quality was sought in this note.

## 2. Web library versus superdesign-prompts repo

### Takeaway
The repo is a read-only, auto-synced subset of the web library (source of truth: the site). It holds the top items only. One item is a folder with a Markdown file (front matter plus a JSON spec in a fenced block) and a PNG preview. Sync runs weekly by CI.

### Cited Findings
- **Relation**: "read-only, auto-synced mirror"; source of truth is the live library; prompts are created in the app, not by PR. — [AGENTS.md](https://github.com/superdesigndev/superdesign-prompts/blob/main/AGENTS.md), [CONTRIBUTING.md](https://github.com/superdesigndev/superdesign-prompts/blob/main/CONTRIBUTING.md)
- **Subset**: 140 of 964 prompts at the last cut, per DROPPED.md (844 dropped; full data in `data/all-prompts.json`, which is not in the shallow clone). Ratio is 14.5% (inference from the two figures). — [DROPPED.md](https://github.com/superdesigndev/superdesign-prompts/blob/main/DROPPED.md)
- **Cadence**: workflow `sync.yml` has cron `0 6 * * 1` (Mondays 06:00 UTC). The clone shows one commit, `6c60906` 2026-08-03 "auto-sync README". GitHub API history was not reachable (rate limit, then 403), so the commit count and later syncs after 2026-08-03 are unverified. — [sync.yml](https://github.com/superdesigndev/superdesign-prompts/blob/main/.github/workflows/sync.yml)
- **Item structure** (`prompts/<slug>/`): `README.md` + `preview.png` (about 6 KB text, 68 KB image for the sample). README = YAML front matter (title, slug, category, industry, tags, copyCount, tryCount, author, try_url), a one-paragraph description, the preview image, then a `## Prompt` block containing JSON: `summary`, `style` (description + prompt with palette hex, fonts and weights, tracking, motion easing), `layout_and_structure.prompts[]` (per section: nav, hero, grid, cards, footer with px, hex, timings), `special_ui_components[]`. Sample: [high-contrast-landing-page](https://github.com/superdesigndev/superdesign-prompts/tree/main/prompts/high-contrast-landing-page). Not every item is JSON: item 1 (Tubes Interactive Background) is a code-reference prompt with an embedded README and a CodePen source.
- **Other layers**: `systems/<slug>/DESIGN.md` + `manifest.json` (8 sections) is "auto-scaffolded"; the sample read has `REVIEW` placeholders (typography, spacing, layout, components empty). `page-types/` groups by structure. — [systems sample](https://github.com/superdesigndev/superdesign-prompts/tree/main/systems/acid-yellow-neo-brutalist-mega-footer)

### Inferences
- Inference: same content, lagging subset. Items new on the site after a sync, and the lower 85%, are absent from the repo.
- Inference: the `systems/` DESIGN.md files are weak (auto-extracted, unreviewed); the `prompts/` specs carry the real content.

### Gaps
- Repo commit history and last-sync date after 2026-08-03 not verified (API blocked). Site-side update cadence not documented.
- Whether the site shows items beyond the 964 count was not checked.

## 3. Terms: license, account, attribution

### Takeaway
The prompt content in the repo is CC0 (public domain, commercial use, no attribution). Code and structure are MIT. The repo README says the prompts are free. The website terms of use could not be read, so web-only terms are open.

### Cited Findings
- **Prompt content**: CC0 1.0 via `LICENSE-DATA`, covering `prompts/**/README.md`, the title/description/prompt fields in JSON/CSV/PROMPTS.md, and `systems/**/DESIGN.md`. "No attribution." The authors' claim "authored by the Superdesign team" sits beside per-item `author` fields (e.g. Jason Zhou, Shirley Lou) and a CodePen source note on item 1, so some prompts may derive from third parties (inference). — [LICENSE-DATA](https://github.com/superdesigndev/superdesign-prompts/blob/main/LICENSE-DATA)
- **Code**: MIT, "Copyright (c) 2026 Superdesign". Preview images are "provided for reference" with no explicit grant; third-party fonts, images, libraries inside a prompt keep their own licenses. — [LICENSE](https://github.com/superdesigndev/superdesign-prompts/blob/main/LICENSE), [LICENSE-DATA](https://github.com/superdesigndev/superdesign-prompts/blob/main/LICENSE-DATA)
- **README badge** says only "code: MIT"; the README prose and FAQ state the CC0 dual license. — [README](https://github.com/superdesigndev/superdesign-prompts)
- **Site**: library page says "free, open collection" (self-reported). `/terms` fetch returned only the SPA shell; no site terms, account rule or paywall for browsing/copying was readable. Skill install flow requires `superdesign login` and has paid generation. — [Library page](https://superdesign.dev/library), [INSTALL.md](https://github.com/superdesigndev/superdesign-skill/blob/main/INSTALL.md)
- **Tracking**: links carry `utm_source=github` parameters; harmless but noisy in copied data.

### Inferences
- Inference: taking prompts from the repo clone carries the lowest legal risk (CC0). Scraping the website would fall under the unread site terms.
- Inference: copying the previews (PNG) is the grey area; keep them out of Harness data.

### Gaps
- Website terms of use, any rate limit, and any login wall on the web library: not read. Needs a browser pass on https://superdesign.dev/terms (no sign-in done here).
- Per-item third-party provenance not audited.

## 4. Quality and fit versus Harness design-style skills

### Takeaway
Library items are page-level, token-rich prompts (named fonts, hex, px, easing, section recipes), more concrete than a style summary but narrower: each is one look for one page type. The Harness `asset-design-systems` skill is style-level with CSS tokens, contrast ratios, fallbacks and a verification step; the library has none of that. Overlap is the style names (brutalist, glassmorphism, claymorphism, Swiss); the library adds page-type coverage the Harness lacks.

### Cited Findings
- **Library specificity**: sample spec gives palette hex (#f2f2f2, #111111, grays), fonts (Clash Display 700, Satoshi 500), tracking -0.05em, leading 0.9, 700ms cubic-bezier, nav 80px, 12-col grid, 64px icon boxes, hover transforms. Reusable per item as a prompt; includes named non-system fonts (the README warns to install or substitute). — [sample item](https://github.com/superdesigndev/superdesign-prompts/tree/main/prompts/high-contrast-landing-page)
- **What is absent in the sample**: no contrast ratios, no focus or reduced-motion or forced-colors rules, no verification step, no source citations. (Local read of one item and the README; not checked for all 140.)
- **Harness baseline**: `asset-design-systems` = 12 styles, 15 files, 124 KB; each reference has Identity, Tokens (`:root` block), Recipe CSS, Guardrails with computed contrast, Choose/avoid, Preview, dated evidence tags ([NNG], [MDN], [REF], [DERIVED]); it also has `contrast.py`, `preview.py`, and an explicit verify step. `asset-design-systems-hallmark` has 14 themes (19 files, 224 KB). — local measurement, 2026-11-28; [glassmorphism.md](D:/repos/base-harness-repo/.agents/skills/asset-design-systems/references/glassmorphism.md)
- **Overlap**: the 14 "Design Systems & Styles" items plus names such as Brutalist, Glassmorphism, Claymorphism, High Contrast (Swiss-style) hit styles 1, 3, 4, 5. Category-level items (Pricing, Auth, Onboarding, Email, Mobile Apps, Components, Animations) have no Harness counterpart.
- **Borrowable**: (a) the page-type taxonomy (15 categories) as a lookup for "which section recipe fits this brief"; (b) per-section prompt structure (nav, hero, grid, footer) as a recipe pattern; (c) the `deslop_score` idea (a rubric for "not generic"); (d) CC0 text as seed data for page-type recipes, after re-checking contrast with `contrast.py`; (e) the anti-"AI slop" framing (default shadcn, Inter, indigo-500) as a guardrail bullet.
- **Not worth borrowing**: the auto-scaffolded `systems/` DESIGN.md (placeholders); previews (license unclear); the CLI path (needs the external `superdesign` CLI, login for paid features, and an agent-directed workflow that conflicts with the Harness improve-harness gate for new skills).

### Inferences
- Inference: fit is partial and as data, not as a skill. A cheap path is to read a handful of CC0 items per page type and distill section recipes into one reference file, tagged with their source slug and checked with the Harness contrast script.
- Inference: adding the library as a live dependency adds a network call and an external CLI at runtime and gains little over the Harness's offline, verified style files; the two stack, since style files fix tokens and library items fix page structure.

### Gaps
- Only one item and its README structure were read, plus one Harness style file; spread of quality across 140 items not sampled. Scores of 8-9 for most items (75 of 140 at 8 or 9) suggest limited discrimination.
- No contrast check or render of any library item was run.
