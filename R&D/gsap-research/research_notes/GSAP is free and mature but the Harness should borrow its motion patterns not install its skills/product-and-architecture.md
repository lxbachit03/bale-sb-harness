# GSAP (greensock/GSAP): product and architecture

Read 2026-12-06. Version 3.15.1, commit `5e6c35ff8eedea12d4f229129def635277d8b0f2` (2026-11-03),
shallow clone in the session scratch folder; no code run. Sources: [README] =
https://github.com/greensock/GSAP/blob/master/README.md, [pkg] =
https://github.com/greensock/GSAP/blob/master/package.json, [npm] =
https://registry.npmjs.org/gsap, [llms] = https://gsap.com/llms.txt.

## 1. What GSAP does and how it is built

### Takeaway
GSAP is a browser JavaScript animation engine: it changes numeric properties over time
(CSS, SVG attributes, canvas objects, plain JS objects) through tweens and timelines.
The core is one file; 24 optional plugin files in `dist/` add scroll-linked animation
(ScrollTrigger), SVG morphing, text splitting, FLIP layout transitions, dragging and
physics. It has zero runtime dependencies and ships UMD, ES-module and TypeScript builds.

### Cited Findings
- **Zero dependencies**: the README says "Zero dependencies"; the npm metadata for
  3.15.1 lists no `dependencies` and no `scripts` (no install hook). — [README], [npm]
- **Build layout**: the package exposes `esm/` (ES modules), `dist/` (UMD and minified
  files) and `types/`; `"sideEffects": false`. Folder sizes in the clone: `dist/` 4.3 MB,
  `esm/` 1.1 MB, `src/` 969 KB (measured 2026-12-06). — [pkg]
- **Core size**: `dist/gsap.min.js` is 73,368 bytes, 28,447 bytes gzipped;
  `ScrollTrigger.min.js` is 44,694 bytes, 18,049 gzipped; `SplitText.min.js` 7,966 bytes
  (measured on the clone, 2026-12-06).
- **Plugins in `dist/`**: CSSRulePlugin, CustomBounce, CustomEase, CustomWiggle,
  Draggable, DrawSVGPlugin, EasePack, EaselPlugin, Flip, GSDevTools, InertiaPlugin,
  MorphSVGPlugin, MotionPathHelper, MotionPathPlugin, Observer, Physics2DPlugin,
  PhysicsPropsPlugin, PixiPlugin, ScrambleTextPlugin, ScrollSmoother, ScrollToPlugin,
  ScrollTrigger, SplitText, TextPlugin (clone listing, 2026-12-06).
- **Install routes**: a CDN script tag
  (`https://cdn.jsdelivr.net/npm/gsap@3.15/dist/gsap.min.js`) or `npm install gsap`;
  plugins must be registered with `gsap.registerPlugin(...)`. — [README]
- **React package**: `@gsap/react` exposes a `useGSAP()` hook for cleanup. — [README]
- **Accessibility hook**: `gsap.matchMedia()` runs setup code only while a media query
  matches, and reverts the animations when it stops matching; the official docs use it
  for `prefers-reduced-motion`. `matchMedia(` occurs in `gsap-core.js` (3),
  `ScrollTrigger.js` (5) and `Observer.js` (1) in `src/`. — [llms] entry
  https://gsap.com/docs/v3/GSAP/gsap.matchMedia().md; clone grep 2026-12-06.
- **No network calls**: a grep of `src/` for `fetch(`, `XMLHttpRequest`, `sendBeacon`,
  `WebSocket`, `localStorage`, `document.cookie` and `new Image(` found 0 matches
  (2026-12-06). URLs in `src/` are license headers, XML namespaces and bug-report links.

### Inferences
- Inference: GSAP can run inside a single-file HTML page with one or two `<script>` tags
  and no build step, which matches how the Harness's HTML outputs are delivered.
- Inference: the engine itself sends no data off the machine; the only network event is
  loading the script from a CDN.

### Gaps
- Runtime performance claims ("up to 20x faster than jQuery", in [pkg] description) are
  self-reported; no independent benchmark was read.

## 2. What it writes and which hosts it supports

### Takeaway
The library itself is not an agent tool: it writes nothing to the machine, the repository,
`AGENTS.md`, `CLAUDE.md`, hooks, settings or MCP config. It runs in a browser page.

### Cited Findings
- **Write surface**: none for the library; `npm install gsap` writes only
  `node_modules/gsap` and the lockfile (standard npm behaviour; no install scripts in
  3.15.1). — [npm]
- **Session retrieval**: not applicable; the library does not touch Read, Grep or the
  session-start reads.
- **Host coverage**: not applicable to agent hosts. Browser support: the README claims
  it works "in every major browser" (self-reported). — [README]
- **Agent material**: an official `llms.txt` docs index exists at [llms] (514 lines,
  25,415 bytes, 2026-12-06), with each docs page available as Markdown (for example
  `/docs/v3/GSAP/gsap.matchMedia().md`). `https://gsap.com/llms-full.txt` answers 200 but
  is only 5,925 bytes (2026-12-06). The official agent skills are covered in the note
  `agent-skills-and-mcp.md`.

### Inferences
- Inference: GSAP adds no context load to an agent session unless a skill or instruction
  is installed for it. The Markdown docs can be fetched on demand instead.

### Gaps
- Contents of `llms-full.txt` were not read in full; its small size suggests it is an
  index, not the full docs.

## 3. Version line: 3.x stable, 4.0 in beta

### Takeaway
The stable line is 3.15.1 (2026-11-04). A 4.0 beta line is on npm, with new entry points
(`Spring`, `LiveValue`, `css-free`). A Harness rule that names GSAP should pin an exact
3.x version.

### Cited Findings
- **Dist-tags**: `latest` 3.15.1, `beta` 4.0.0-beta.5; 94 published versions; package
  created 2014-08-25 (registry read 2026-12-06). — [npm]
- **Recent releases**: 3.14.0 (2025-12-08), 3.15.0 (2026-04-13), 3.15.1 (2026-11-04),
  4.0.0-beta.3 (2026-11-05), beta.4 (2026-11-11), beta.5 (2026-11-30). — [npm]
- **4.0 exports**: `.`, `./css-free`, `./all`, `./Observer`, `./ScrollTrigger`,
  `./ScrollNormalizer`, `./ScrollSmoother`, `./LiveValue`, `./Spring`, ... — 
  https://unpkg.com/gsap@4.0.0-beta.5/package.json (read 2026-12-06)
- **No GitHub releases**: `api.github.com/repos/greensock/GSAP/releases` returned an
  empty list (2026-12-06); versions are published on npm only.

### Inferences
- Inference: a 4.0 stable release may change APIs that a written Harness pattern relies
  on; pinning avoids silent drift.

### Gaps
- No official 4.0 announcement or migration guide was found in a web search on
  2026-12-06; breaking changes are not determined.
