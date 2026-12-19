# Taste Skill (Leonxlnx/taste-skill): product and architecture

Read 2026-12-06 at commit `952435f` (main, 2026-11-26, skill version 2.5.1). Sources:
[repo](https://github.com/Leonxlnx/taste-skill/tree/952435f63acece7d2fcb4b4d3c1786c1c43603e0),
[SKILL.md](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md),
[README](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/README.md),
[gate.md](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/references/gate.md),
[site](https://www.tasteskill.dev/) (fetched 2026-12-06). Local figures come from a
`git clone --depth 1` in the session scratch folder; no script of the target was run.

## 1. What it does

### Takeaway
Taste Skill is one Agent Skill, install name `design-taste-frontend`, that builds or
redesigns company websites. It is a full build kit: a 381-line `SKILL.md`, 22 reference
files, 12 Node scripts and about 1,600 asset files. It classifies the business, "deals"
palette, fonts and hero layout from libraries, builds from a starter page, and checks the
result in headless Chrome before hand-over. It is not a style catalogue or a set of
design principles.

### Cited Findings
- **Scope**: "makes coding agents build professional company websites at the
  `figma.com` and `x.ai` level" (self-reported). — [README](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/README.md)
- **Trigger**: the description asks to load it whenever the agent builds, designs,
  redesigns, restyles, polishes or reviews a landing page, company, product, shop, cafe,
  hotel, studio, SaaS, AI, developer-tool or game site. — [SKILL.md lines 3-13](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md)
- **Business kinds**: six kinds (`software`, `gaming`, `tech`, `product`, `service`,
  `place`) decide the page plan; shader effects and scroll scenes only for tech kinds. — [SKILL.md section 1](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md)
- **"Deal, never choose by taste"**: `start.mjs`, `deal.mjs` and `moments.mjs` pick
  palette, font pairing, hero layout and moments at random from libraries, and keep a
  history in `.taste-skill/*.json` so pages differ. — [SKILL.md step 4](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md)
- **Nine house rules** win over everything: no caption under images, every visual
  renders at 1440/1024/768/390, one section per screen, equal edges, hover
  micro-animations, real photographs, real icons, effects only for tech, no house numbers
  or real-format phones. A "Never" list bans violet or lavender, fade-in on scroll,
  invented reviews and drawn logo look-alikes. — [SKILL.md](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md)
- **Checks**: `consistency.mjs`, `check.mjs`, `perf.mjs`, `shoot.mjs` and `copy-lint.mjs`
  give PASS/WARN/FAIL per named rule; `gate.mjs` holds the finish until no fixable FAIL
  is left, three rounds at most. — [README "How 2.5 works"](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/README.md)
- **Clone size (2026-12-06, local count)**: 1,665 tracked files; `skills/taste-skill/`
  holds 1,631 of them and 36,729,159 bytes, of which `assets/photos` is 12,115,936 bytes.
  File types: 965 svg, 133 json, 133 js, 127 html, 84 css, 73 webp, 51 png, 39 jpg, 31 md,
  23 mjs. — local `git ls-files` and `du -sb` on the clone at `952435f`.
- **Inputs and outputs**: input is a brief; output is `index.html` (or pages in an
  existing React, Vue, Svelte, Astro or Next.js static export) with the kit copied into
  `assets/` or `public/assets`. — [SKILL.md step 0](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md)

### Inferences
- Inference: the skill solves "build a whole marketing website", not "pick a look for an
  HTML page". Its value depends on having a website project to build.
- Inference: random dealing plus a history file is a deliberate guard against every page
  looking the same; this idea is separable from the kit.

### Gaps
- Visual quality of the output was not checked: running the kit is out of scope for `rnd`.

## 2. What it installs or writes

### Takeaway
Installing copies (or links) the 36.7 MB skill folder. In Claude Code the `SKILL.md`
frontmatter also adds a **Stop hook** that runs `node gate.mjs --hook claude` each time
the agent tries to finish, once the skill is invoked. During a build it writes a
`.taste-skill/` folder, a copy of the kit, screenshots and Chrome profiles in the project.

### Cited Findings
- **Install paths**: `npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"`;
  Claude Code plugin (`/plugin marketplace add Leonxlnx/taste-skill`); Codex plugin;
  `install.sh` that symlinks into `~/.claude/skills` and/or `~/.codex/skills` (a junction on
  Windows). — [README Install](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/README.md), [install.sh](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/install.sh)
- **Stop hook in frontmatter**: `hooks: Stop:` with a POSIX `sh` one-liner that looks for
  `gate.mjs` under `$CLAUDE_SKILL_DIR`, `$CLAUDE_PLUGIN_ROOT`, `$CLAUDE_PROJECT_DIR/.claude/skills/`,
  `$CLAUDE_PROJECT_DIR/.agents/skills/`, `~/.claude/skills/` and `~/.agents/skills/`, then
  `exec node "$f" --hook claude`; timeout 600 s. — [SKILL.md lines 14-19](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md)
- **Hook scope per the target**: "In Claude Code the skill's own frontmatter adds the gate
  as a Stop hook once the skill is invoked." Hosts without skill hooks must add it by hand
  to `.claude/settings.json`, `.codex/hooks.json` or `.agents/hooks.json`; then "Each runs in
  every session of the project". — [gate.md "As a hook"](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/references/gate.md)
- **Hook behaviour**: with no `.taste-skill/build.json` it exits at once, except once for a
  page with a `page-type` meta changed in the last day; it blocks with
  `{"decision":"block"}` (Claude, Codex) or `{"decision":"continue"}` (Antigravity); a
  block ledger caps blocks (rounds + 4 per build, or 30 in 6 hours) so it "never traps an
  agent". — [gate.mjs header lines 18-84](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/scripts/gate.mjs)
- **Project writes**: `.taste-skill/build.json`, `gate.json`, `gate-blocks.json`,
  `history.json`, `layout-history.json`, `waivers.json`, `names.json`, Chrome profiles
  (`.taste-skill/chrome-*`), `shots/`, `share.jpg`, and the copied kit. — [SKILL.md steps 1-6](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md), [gate.md](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/references/gate.md)
- **No writes to agent guidance**: no step writes `AGENTS.md`, `CLAUDE.md` or rule files.
  Settings and hook files are written only when the user adds the manual hook. — same sources.
- **Runtime needs**: Node 22+, Chrome/Edge/Chromium, optional ffmpeg; "It installs nothing
  and needs no API keys." (self-reported) — [README](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/README.md)

### Inferences
- Inference: the frontmatter hook is a write surface that bypasses `improve-harness`: it
  takes effect on invocation without a settings edit the User reviews.
- Inference: in a repository without a `.taste-skill` build the hook costs one `node`
  start per Stop after invocation and then allows the stop.

### Gaps
- The Claude Code docs page fetched on 2026-12-06 lists `hooks` as a supported skill
  frontmatter field but the fetched part did not state when such hooks stop; the target's
  own wording ("once the skill is invoked") is the only source read.

## 3. Context load and host coverage

### Takeaway
Installed, it adds a 970-character description to every session's skill listing. When it
fires, it loads about 31 KB of `SKILL.md` and asks the agent to read five references
(about 122 KB) in full before the first page. Claude Code gets the hook automatically;
Codex and Antigravity need a hand-written hook file; OpenCode is named only on the site.

### Cited Findings
- **Description**: 152 words, 970 characters (local count, 2026-12-06). Claude Code loads
  names and descriptions at startup and caps description plus `when_to_use` at 1,536
  characters; the body loads only on use. — local count; [Claude Code skills docs](https://code.claude.com/docs/en/skills) (fetched 2026-12-06)
- **Body**: `SKILL.md` 30,968 characters, 4,683 words, 381 lines. The five must-read
  references (`copy.md` 14,940, `copy-voice.md` 12,081, `system.md` 16,308,
  `layout-v4.md` 23,888, `sections.md` 54,550 bytes) total 121,767 bytes. All 22
  references total 412,628 bytes. — local `wc -c` at `952435f`
- **Hosts**: Claude Code and Codex plugins ship manifests (`.claude-plugin/marketplace.json`,
  `.codex-plugin/plugin.json`, `.agents/plugins/marketplace.json`); gate.md gives hook
  JSON for Claude Code, Codex and Antigravity. The site lists Claude Code, Codex, Grok
  Build, OpenCode and Antigravity, and names Cursor in its FAQ. — [manifests](https://github.com/Leonxlnx/taste-skill/tree/952435f63acece7d2fcb4b4d3c1786c1c43603e0/.claude-plugin), [gate.md](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/references/gate.md), [site](https://www.tasteskill.dev/)
- **claude.ai upload**: issue #244 (2026-12-02, open) reports "Zip file uncompressed size
  exceeds 30MB"; issue #200 (2026-11-10, open) reports claude.ai cannot sync the plugin. — [issues](https://github.com/Leonxlnx/taste-skill/issues/244), [#200](https://github.com/Leonxlnx/taste-skill/issues/200)
- **Windows**: the hook line needs Git Bash `sh`; `shoot.mjs` kills Chrome with
  `taskkill /T /F`; `install.sh` falls back to a directory junction. — [gate.md](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/references/gate.md), [install.sh](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/install.sh)

### Inferences
- Inference (estimate at about 4 characters per token): about 240 tokens per session for
  the description, about 7.7k tokens for the body, and about 30k more for the must-read
  references on the first page build.
- Inference: the 36.7 MB folder explains the 30 MB claude.ai upload failure.

### Gaps
- OpenCode and Cursor support is claimed on the site but has no manifest or hook file in
  the repo; not tested.
