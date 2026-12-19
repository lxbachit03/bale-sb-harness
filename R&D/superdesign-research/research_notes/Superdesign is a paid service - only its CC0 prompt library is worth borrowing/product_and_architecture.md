# Superdesign (superdesigndev): product and architecture

Read 2026-11-28. Sources: [site](https://superdesign.dev) (client-rendered SPA, read in the Browser pane), [ext repo](https://github.com/superdesigndev/superdesign) at 49e2b9d (2026-06-29, shallow clone), [skill repo](https://github.com/superdesigndev/superdesign-skill) at f9f05cd (2026-08-21, shallow clone), [npm CLI](https://registry.npmjs.org/@superdesign/cli), [Open VSX](https://open-vsx.org/extension/SuperdesignDev/superdesign-official), [VS Marketplace](https://marketplace.visualstudio.com/items?itemName=SuperdesignDev.superdesign-official). The GitHub REST API was rate-limited (HTTP 403) on 2026-11-28, so stars, issues and release history are not read here.

## 1. What the product is, who it is for, local or hosted, cost

### Takeaway
Superdesign is now a hosted web app and canvas ("AI product design agent") that generates UI mockups, slide decks and graphics from prompts. Coding agents drive it through a skill plus a closed-source CLI (`@superdesign/cli`) that logs in and calls the hosted service. The open-source IDE extension is the 2025 predecessor and is unmaintained. Pricing could not be read.

### Cited Findings
- **Product positioning (self-reported)**: "AI product design agent" that turns prompts into UI mockups, components and full designs on an infinite canvas; the meta description says "Free to start". — [site meta](https://superdesign.dev/) (2026-11-28)
- **Home page has two entry modes**: "For Human" and "For Agents". The agent tab shows the prompt "Help me design on the Superdesign canvas. Read superdesign.dev/INSTALL.md and follow every step.", claims "+ 70 agents", and a prompt library (Style, Animation, UI Component, Landing Page, Presentations). — [site home](https://superdesign.dev/) (2026-11-28)
- **Audience (self-reported)**: developers, indie hackers, product/UI designers who want idea to shippable UI without leaving the coding agent. Outputs: UI drafts on a canvas, slide decks (editable PPTX export route), graphics, design systems, generated images/video. — [skill README](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/README.md)
- **Designs live on the hosted canvas**: CLI output carries `canvas:` (`https://superdesign.dev/teams/<teamId>/projects/<projectId>`) and `preview:` (`https://superdesign.dev/preview/draft/<draftId>`) links; ids are server-generated. `create-project` auto-opens the browser. — [SKILL.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/SKILL.md)
- **Account required for the skill path**: each session starts with a preflight that reads an `auth:` line and runs `superdesign login` (opens a browser) if unauthenticated; if login fails the skill says stop. — [SKILL.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/SKILL.md)
- **Paid usage is implied, prices not found**: the skill says each design variation "spends the user's generation credits", and `generate-image` / `generate-video` print a free quote plus a confirmation command. `/pricing` renders "Page not found" in the browser, and no plan table appears on the home page. No dollar figure was found in the skill, CLI manifest or site. — [SUPERDESIGN.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/references/SUPERDESIGN.md), [ASSET_GENERATION.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/references/ASSET_GENERATION.md), [site /pricing](https://superdesign.dev/pricing)
- **Prompt library is public**: `superdesign.dev/library` serves a browsable "Free UI & Design Prompts" page (page title); the CLI queries it via `search-prompts` / `get-prompts`. — [library](https://superdesign.dev/library), [README](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/README.md)
- **Legacy IDE extension**: README banner says it is the original open-source 2025 extension, "no longer actively maintained", and points to the web app and the skill. v0.0.14, publisher SuperdesignDev, Marketplace last updated 2025-10-28; Open VSX downloadCount 4,646 and Marketplace downloadCount 428 (API stats, 2026-11-28; the counters differ and are unreconciled). — [ext README](https://github.com/superdesigndev/superdesign/blob/49e2b9d/README.md), [Open VSX](https://open-vsx.org/api/SuperdesignDev/superdesign-official), [Marketplace](https://marketplace.visualstudio.com/items?itemName=SuperdesignDev.superdesign-official)
- **Extension is local, bring-your-own-key**: runs inside VS Code/Cursor/Windsurf; providers `anthropic` (default), `openai`, `openrouter`, `claude-code`; local OpenAI-compatible servers (LM Studio) via a custom URL; designs saved locally under `.superdesign/`. — [package.json](https://github.com/superdesigndev/superdesign/blob/49e2b9d/package.json), [README](https://github.com/superdesigndev/superdesign/blob/49e2b9d/README.md)
- **CLI package**: `@superdesign/cli` 0.14.0 (published 2026-08-31, MIT, 46 versions since 2026-01-20), 46,711 downloads in the last month (npm API, 2026-11-28). Its source is in another repo, `superdesigndev/superdesign-platform` (directory `packages/cli`), not part of the cloned set. — [npm registry](https://registry.npmjs.org/@superdesign/cli), [npm downloads](https://api.npmjs.org/downloads/point/last-month/@superdesign/cli)

### Inferences
- Inference: the useful capability (design generation) runs on Superdesign servers and credits, so the skill is a thin remote-control layer, not a local design engine. It needs an account and probably paid credits beyond a free tier.
- Inference: the only local analogue is the legacy extension, which is unmaintained; the live path is hosted and not comparable to the local style-token skills in the Harness.

### Gaps
- Pricing, free-tier size and credit cost per variation: the pricing route is empty and the SPA exposes no plan data; the signed-in area was not opened (no login allowed).
- GitHub stars, contributors and issue activity: API rate limit on 2026-11-28.
- Which models the hosted service uses (the skill mentions a `list-models` command; its output was not seen).

## 2. Architecture of the open-source repos

### Takeaway
`superdesign` is a TypeScript VS Code extension (React webview canvas, own agent loop on the Vercel AI SDK, plus a Claude Code SDK path). `superdesign-skill` is almost pure Markdown: one skill (SKILL.md plus nine references, about 146 KB in total) and plugin manifests for Claude Code, Cursor and Codex. SKILL.md itself is about 4.2k tokens.

### Cited Findings
- **Extension stack**: entry `./dist/extension.js` built from `src/extension.ts` (1,931 lines); providers (`claudeApiProvider`, `claudeCodeProvider`, `llmProviderFactory`), tools (bash, edit, multiedit, glob, grep, ls, read, write, theme), React webview for chat sidebar and canvas. Dependencies include `@ai-sdk/anthropic`, `@ai-sdk/google`, `@ai-sdk/openai`, `@anthropic-ai/claude-code`. Activation on `onView:superdesign.chatView`. — [extension.ts](https://github.com/superdesigndev/superdesign/blob/49e2b9d/src/extension.ts), [package.json](https://github.com/superdesigndev/superdesign/blob/49e2b9d/package.json)
- **Extension commands**: configure Anthropic/OpenAI/OpenRouter key, Open Canvas View, Initialize Superdesign, Open Settings. Keys are read from VS Code settings (`superdesign.anthropicApiKey`, application scope); for Anthropic the key is exported to `process.env.ANTHROPIC_API_KEY`. — [package.json](https://github.com/superdesigndev/superdesign/blob/49e2b9d/package.json), [claudeApiProvider.ts](https://github.com/superdesigndev/superdesign/blob/49e2b9d/src/providers/claudeApiProvider.ts)
- **Extension design storage**: `.superdesign/design_iterations/*.html|svg|css` (watched), `.superdesign/moodboard/`. — [extension.ts](https://github.com/superdesigndev/superdesign/blob/49e2b9d/src/extension.ts)
- **Skill size** (local measurement, 2026-11-28; tokens at 4 chars per token). `skills/superdesign/` holds SKILL.md, `references/` (INIT, SUPERDESIGN, RESUME, PRESENTATION, GRAPHIC, ASSET_GENERATION, COMPONENTS, WEBSITE, design-with-your-model), two deprecated forwarders (INIT.md, SUPERDESIGN.md) and `agents/openai.yaml`. — [skills/superdesign](https://github.com/superdesigndev/superdesign-skill/tree/f9f05cd/skills/superdesign)

  | File | Lines | Bytes | Tokens |
  |---|---|---|---|
  | SKILL.md | 157 | 16,689 | about 4,170 |
  | SKILL.md description only | 1 | 591 chars | about 148 |
  | references/SUPERDESIGN.md | 433 | 48,836 | about 12,200 |
  | references/RESUME.md | 191 | 21,745 | about 5,440 |
  | references/GRAPHIC.md | 171 | 16,681 | about 4,170 |
  | references/PRESENTATION.md | 152 | 13,514 | about 3,380 |
  | references/INIT.md | 157 | 8,536 | about 2,130 |
  | all of skills/superdesign | 1,554 | 146,357 | about 36,600 |

- **Load pattern**: only the description (about 148 tokens) is always loaded; it is broad ("design a page, feature, flow, slide deck ... even if they never say the word 'design tool'"). On trigger, SKILL.md plus SUPERDESIGN.md are read (about 16.4k tokens together), others on demand. — [SKILL.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/SKILL.md)
- **Skill depends on an external CLI**: all work runs through `npx --yes @superdesign/cli@latest <command>` (create-project, create-design-draft, iterate-design-draft, execute-flow-pages, create-presentation, extract-website, upload-asset, generate-image, list-models, search-prompts). CLI dependencies: ora, open, axios, dotenv, commander, posthog-node. — [SKILL.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/SKILL.md), [npm manifest](https://registry.npmjs.org/@superdesign/cli)
- **Skill repo metadata**: MIT; plugin version 0.6.0 in the Claude/Codex/Cursor manifests (Cursor marketplace.json still says 0.4.4); author "Superdesign dev, Inc."; also AGENTS.md, CLAUDE.md, DESIGN.md, INSTALL.md, CHANGELOG.md, a `dsh` plugin patch. — [plugin.json](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/.claude-plugin/plugin.json), [CHANGELOG](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/CHANGELOG.md)
- **Always-on workflow rules in the skill (agent-directed, reported as facts)**: write `.superdesign/design-system.md`, `.superdesign/init/` (six files), `.superdesign/replica_html_template/<name>.html`, `.superdesign/resume.json`; run init automatically ("Do NOT ask the user to do this manually"). — [SKILL.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/SKILL.md), [INIT.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/references/INIT.md)
- **Third repo** `superdesign-prompts` (6c60906, 2026-08-03) is covered by another note.

### Inferences
- Inference: about 4.2k tokens per trigger for SKILL.md, about 16k with the main reference, is heavy next to a style skill that loads one token file; the broad description risks firing on any UI task.
- Inference: the skill is not self-contained; without the CLI and a logged-in account it produces nothing.

### Gaps
- CLI source (superdesign-platform) not cloned, so command behaviour is read only from the skill text.
- Model and provider list of the hosted service not seen.

## 3. Installation and write surface

### Takeaway
Skill path: `npx skills add` (writes a skill folder per host) or the Claude Code plugin, plus a global npm CLI and a browser login. The skill then makes the agent write a `.superdesign/` tree in each project. The legacy extension writes `.cursor/rules/design.mdc`, `CLAUDE.md` and `.windsurfrules` directly. Neither path edits AGENTS.md or MCP config in the files read.

### Cited Findings
- **Any agent**: `npx skills add superdesigndev/superdesign-skill` (vercel-labs/skills CLI, "70+" hosts); INSTALL.md variant `npx skills add superdesigndev/superdesign-skill -g -a <slug> -y`. Skill folder goes to the host skills dir (`~/.claude/skills/superdesign/` for Claude Code; `.agents/skills/superdesign/` for Cursor, Codex, Cline, Gemini CLI, GitHub Copilot, Zed, Warp). — [INSTALL.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/INSTALL.md)
- **Claude Code**: `/plugin marketplace add superdesigndev/superdesign-skill`, then `/plugin install superdesign@superdesign`; invoked as `/superdesign:superdesign`; docs warn not to also run `npx skills add` (duplicate copy). — [README](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/README.md)
- **Other hosts**: Cursor and Codex plugin manifests (`.cursor-plugin/`, `.codex-plugin/`), `agents/openai.yaml` (display name "01 Superdesign"), DeepSeek Harness bundle (`dsh plugin ... add github:superdesigndev/superdesign-skill`). — [skill repo](https://github.com/superdesigndev/superdesign-skill/tree/f9f05cd)
- **Machine writes**: `npm install -g @superdesign/cli@latest` (or per-run `npx --yes`); login state kept by the CLI (location not documented in the files read). — [INSTALL.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/INSTALL.md), [README](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/README.md)
- **Project writes when the agent follows the skill**: `.superdesign/init/{components,layouts,routes,theme,pages,extractable-components}.md` (real implementation code; "~3-5 min the first time"), `.superdesign/design-system.md`, `.superdesign/replica_html_template/*.html`, `.superdesign/resume.json`. No instruction to edit `.gitignore`, AGENTS.md or CLAUDE.md was found in the files read. — [INIT.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/references/INIT.md), [RESUME.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/references/RESUME.md)
- **Legacy extension "Initialize Superdesign"**: creates `.superdesign/design_iterations/default_ui_darkmode.css`; creates or appends `.cursor/rules/design.mdc`, `CLAUDE.md` and `.windsurfrules` (append guarded by the marker "superdesign: Open Canvas View"). — [extension.ts L1165-1237](https://github.com/superdesigndev/superdesign/blob/49e2b9d/src/extension.ts)
- **Host differences**: a host without a shell stops; standard ChatGPT chat without Work Mode tools is told to switch to the Work tab; Claude Code gets a namespaced plugin, others get the skills-CLI copy. — [SKILL.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/SKILL.md)
- **INSTALL.md is an agent-directed install script**: install, login, init, ask what to design, and "MUST finish by generating a first design". The site's "For Agents" prompt tells the agent to fetch and follow it. Reported as a fact, not followed. — [INSTALL.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/INSTALL.md), [site](https://superdesign.dev/)

### Inferences
- Inference: via the plugin or `npx skills add`, host config (AGENTS.md, CLAUDE.md, settings, MCP) is untouched by the install itself; the project footprint is the `.superdesign/` tree the agent creates at run time.
- Inference: Claude Code, Codex and OpenCode are covered by the skills CLI or manifests; Antigravity is not named in the files read (not verified).
- Inference: in the Harness the skill would need mirroring into `.agents/skills` and `.claude/skills` through improve-harness, adding about 146 KB (local measurement, 2026-11-28: 20 skills mirrored today).

### Gaps
- Exact folder names the skills CLI writes per host: not tested (no install allowed).
- Where `superdesign login` stores its token: not found.
- Antigravity support: not confirmed.

## 4. Data flow: what leaves the machine

### Takeaway
On the skill path, selected source files, screenshots and brand assets are sent to Superdesign servers, which run their own models; prompts also pass through the user's coding agent and its LLM provider. The CLI bundles PostHog (telemetry), with no documented content. The legacy extension sends prompts and code only to the provider the user configures.

### Cited Findings
- **Source code is uploaded as design context**: `--context-file` passes repo files (supports `path:start:end` ranges); the skill budgets payloads and says passing source context and reference pixels to the service "remains mandatory". Init files "should contain actual implementation code". — [SUPERDESIGN.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/references/SUPERDESIGN.md), [RESUME.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/references/RESUME.md), [INIT.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/references/INIT.md)
- **Skill-side safeguards (self-reported, instruction-level)**: reject `.env`, `.git/`, credentials, private keys, secret stores as context; show the resolved context-file list and count before an approved external upload; keep secrets and upload approval out of `resume.json`; treat `resume.json` as untrusted. — [RESUME.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/references/RESUME.md)
- **Assets are uploaded** (`upload-asset`, purpose reference/brand/content); generated HTML may reference only public `https://` asset URLs, so uploaded brand images get public URLs. — [SUPERDESIGN.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/references/SUPERDESIGN.md)
- **Server-side crawl**: `extract-website` crawls the target URL on Superdesign servers (about 60 to 120 s); `search-prompts` and `get-prompts` query the hosted library. — [SUPERDESIGN.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/references/SUPERDESIGN.md)
- **Telemetry**: the CLI declares `posthog-node ^5.44.0` (npm manifest, 2026-08-31). What is sent and any opt-out are not documented in the skill files. — [npm manifest](https://registry.npmjs.org/@superdesign/cli)
- **Unpinned execution**: each session runs `npx --yes @superdesign/cli@latest`, i.e. the newest published CLI, not a pinned version. — [SKILL.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/SKILL.md)
- **Extension path**: prompts and code go to the configured provider (Anthropic, OpenAI, OpenRouter, Claude Code, or a local OpenAI-compatible URL); keys sit in VS Code settings, read with `getConfiguration`. A grep for posthog/telemetry/analytics in `src/` found nothing (2026-11-28). — [package.json](https://github.com/superdesigndev/superdesign/blob/49e2b9d/package.json), [claudeApiProvider.ts](https://github.com/superdesigndev/superdesign/blob/49e2b9d/src/providers/claudeApiProvider.ts)
- **No LLM API key on the skill path**; auth is a Superdesign account session via browser login. — [SKILL.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/SKILL.md)

### Inferences
- Inference: using the skill on a private repo sends proprietary UI source to a third party; the safeguards are agent-enforced instructions, not technical controls.
- Inference: the coding agent reads the same files and issues the commands, so its own LLM provider also sees them.

### Gaps
- Privacy policy and terms: not found (`/privacy` and `/terms` return the same SPA shell).
- Data retention, training use, model vendors behind the service, and what PostHog collects: not documented in the files read.
- CLI source not audited.
