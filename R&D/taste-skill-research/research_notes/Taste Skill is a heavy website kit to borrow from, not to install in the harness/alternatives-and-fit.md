# Taste Skill (Leonxlnx/taste-skill): alternatives and fit for this Harness

Read 2026-12-06. Target at commit `952435f`. Harness baseline measured on 2026-12-06 at
`main` `27c092f` by a Code Mode search worker (session `e0e89bb7`, search 1) and by direct
reads of the named files. Alternatives read through the GitHub REST API on 2026-12-06.

## 1. Harness baseline

### Takeaway
This repository is an agent-guidance repository with no website or Node project. It has
828 tracked files, 664 of them Markdown, and 32 skills mirrored in `.agents/skills` and
`.claude/skills`. Three skills already own "design style for an HTML page, artifact or
UI". The User installed Taste Skill at user level once (recorded 2026-11-23); it is not
installed on 2026-12-06.

### Cited Findings
- **Tracked files** (`git ls-files`, 2026-12-06): 828; md 664, html 46, yaml 42, py 35,
  no extension 16, sh 10, json 9, ps1 3, pdf 1, gitignore 1, ds_store 1. — worker search 1
- **Skills**: 32 `SKILL.md` under `.agents/skills`, 32 under `.claude/skills`, identical
  (`diff -rq` empty). — worker search 1
- **No web project**: no tracked `package.json`, `.js`, `.ts`, `.css`, `.vue`, `.svelte`,
  lockfile or framework config; the 46 HTML files are static pages (36 design-board
  benchmarks, lesson and report pages). — worker search 1
- **Overlapping skills**: `asset-design-systems` (117 lines, twelve named styles),
  `asset-design-systems-hallmark` (121 lines, fourteen themes), `asset-design-systems-uiux-promax`
  (52 lines, 80 styles, fires only when the User names UI UX Pro Max). HTML is also
  produced by `lesson-path`, `prd-research`, `matt-improve-codebase-architecture` and
  `matt-prototype`. No constraint or `claude-instructions` file covers design. — worker search 1; [asset-design-systems SKILL.md](../../../../.agents/skills/asset-design-systems/SKILL.md)
- **Trigger wording**: `asset-design-systems` fires "for any design, HTML page, artifact or
  UI that names a style"; Taste Skill fires whenever the agent builds, designs, redesigns,
  restyles, polishes or reviews a landing page or company site. — [asset-design-systems SKILL.md line 3](../../../../.agents/skills/asset-design-systems/SKILL.md); [Taste SKILL.md](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md)
- **Rule conflict**: Taste Skill's "Never" list bans violet or lavender in the page's own
  design; the Hallmark theme `lumen` is a "violet-black night console". — [Taste SKILL.md section 6](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md); [asset-design-systems-hallmark SKILL.md line 24](../../../../.agents/skills/asset-design-systems-hallmark/SKILL.md)
- **Hooks in the Harness**: `.claude/settings.json` has one `PreToolUse` hook (the search
  gate) and no Stop hook. — worker search 1
- **Hosts**: Claude Code (`docs-harness/claude-instructions/README.md`) and Antigravity
  (`docs-harness/agy-instructions/README.md`) are routed by INDEX; Codex and OpenCode have
  tool guides and `utilizing-tools-*` skills only. — worker search 1
- **Prior installs and studies**: record #093 notes "user skill `taste-skill` new" in the
  2026-11-23 Desktop session; `docs/tools/claude/README.md` lines 432-434 list it at user
  level. On 2026-12-06 `~/.claude/skills/` holds no `taste-skill` folder. Record #109 built
  `asset-design-systems-uiux-promax` after an R&D verdict of Borrow on UI UX Pro Max. — [1123-claude-catalog-refresh.md lines 52-54](../../../../harness-improvements/1123-claude-catalog-refresh.md), [docs/tools/claude/README.md](../../../../docs/tools/claude/README.md), [1128-asset-design-systems-uiux-promax.md line 31](../../../../harness-improvements/1128-asset-design-systems-uiux-promax.md); local listing

### Inferences
- Inference: installed in this repository, Taste Skill would compete with the three style
  skills on every "build an HTML page" request and impose rules (no violet, one section
  per screen, real photographs) that do not suit lesson pages, reports or design boards.

### Gaps
- Why the User's user-level install was removed after 2026-11-23 is not recorded.

## 2. Closest alternatives

### Takeaway
Three public skills cover nearby ground. Anthropic's `frontend-design` is a short
principles skill (71 lines). UI UX Pro Max is a style catalogue the Harness already
borrowed. Impeccable is a third popular design skill not studied here. None of them ships
a browser checker with a blocking Stop hook; that is Taste Skill's distinctive part.

### Cited Findings
- **anthropics/skills `frontend-design`**: `SKILL.md` 71 lines, 1,505 words, 9,390 bytes;
  repository 204,995 stars, created 2025-09-22. It was loaded as a plugin in the
  2026-11-15 Desktop session and absent on 2026-11-23. — [SKILL.md](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md), [API](https://api.github.com/repos/anthropics/skills) (2026-12-06); [docs/tools/claude/README.md lines 454-456](../../../../docs/tools/claude/README.md)
- **nextlevelbuilder/ui-ux-pro-max-skill**: 159,727 stars, MIT, created 2025-11-30. The
  Harness turned its 80 styles into `asset-design-systems-uiux-promax` (record #109). — [API](https://api.github.com/repos/nextlevelbuilder/ui-ux-pro-max-skill) (2026-12-06)
- **pbakaus/impeccable**: 122,825 stars, Apache-2.0, created 2025-11-16. — [API](https://api.github.com/repos/pbakaus/impeccable) (2026-12-06)
- **Taste Skill**: 126,261 stars, MIT, 381-line `SKILL.md` plus 36.7 MB of kit. — [maturity note](maturity-license-and-risk.md), [product note](product-and-architecture.md)

### Inferences
- Inference: for this Harness the useful comparison is not "which website kit" but "which
  ideas the existing style skills lack": a rendered-page check before hand-over, a ban
  list of generic-AI tells, and random dealing to avoid sameness.

### Gaps
- `frontend-design` and Impeccable contents were not studied beyond size and metadata.

## 3. Fit checks

### Takeaway
Taste Skill fails the fit checks for installation in this repository: no website to build,
a trigger that overlaps three skills, a hook that bypasses `improve-harness`, unreleased
security fixes and a heavy kit. Three of its patterns fit the existing style skills.

### Cited Findings
- **Overlap**: see section 1; the target adds a build kit and a checker, which the Harness
  lacks, for a task this repository does not have. — worker search 1
- **Write surface**: frontmatter Stop hook on invocation; `.taste-skill/` and kit copies in
  the project; manual hook files for Codex and Antigravity. No `AGENTS.md` or `CLAUDE.md`
  writes. — [product note section 2](product-and-architecture.md)
- **Session retrieval**: no PreToolUse hook; nothing blocks Read, Grep or the session-start
  reads. The Stop hook can block the end of a turn only while a `.taste-skill` build exists
  or once for an unarmed tasteskill page. — [gate.md](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/references/gate.md)
- **Host coverage**: automatic hook only in Claude Code; Codex and Antigravity by hand;
  OpenCode named on the site only. — [product note section 3](product-and-architecture.md)
- **Context load**: about 240 tokens a session for the description; about 7.7k tokens body
  and about 30k more for must-read references per build (estimates). — [product note section 3](product-and-architecture.md)
- **Data and supply chain**: unpinned main; #202 fix unreleased; network calls to Google
  Fonts, jsDelivr, Wikimedia, picsum; Node 22 and Chrome required. — [maturity note section 3](maturity-license-and-risk.md)
- **License and governance**: MIT; one maintainer; paid sponsor slots. — [maturity note section 2](maturity-license-and-risk.md)

### Inferences
- Inference: verdict Borrow. Candidate patterns: (1) a bounded "finish gate" that renders
  the built page and lists named FAILs before hand-over, with a round cap and a block
  ledger so it cannot trap the agent; (2) a ban list of generic-AI tells for copy and
  layout, kept as guardrails in the style skills' references; (3) dealing from a list with
  a history file, for the menu when the User gives no style.
- Inference: a User who builds a company website in another repository can install the
  skill there at user or project level; that is outside this Harness.

### Gaps
- Whether the Harness style skills already check rendered output in a browser was not
  measured; their `preview.py` and `contrast.py` scripts suggest a partial check.
