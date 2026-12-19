# GSAP (greensock/GSAP): alternatives and fit with this Harness

Read 2026-12-06. GSAP 3.15.1; `greensock/gsap-skills` at `aed9cfd`. Harness baseline
measured on 2026-12-06 at `main` (`27c092f`) by a read-only Code Mode search worker and
checked by reading the cited lines. Sources: [artifacts-guide] = the claude-artifacts
server's `guide` tool, topic `pages` (tool output, read 2026-12-06); [ads] =
`.agents/skills/asset-design-systems/`; [hallmark] =
`.agents/skills/asset-design-systems-hallmark/`; [uupm] =
`.agents/skills/asset-design-systems-uiux-promax/`; [lesson] = `.agents/skills/lesson-path/`.

## 1. What the Harness already does with motion and scripts

### Takeaway
The Harness's design and lesson skills produce single-file HTML with CSS-only motion
behind a reduced-motion branch. None of them loads a script from a CDN. GSAP appears only
as a framework name in the UI UX Pro Max catalogue rows. The Artifact contract already
allows a pinned script from cdnjs, jsDelivr or unpkg, so GSAP is allowed but never
recommended.

### Cited Findings
- **Repository size**: 828 tracked files (md 664, html 46, yaml 42, py 35, no extension
  16, sh 10, json 9, ps1 3, dotfiles 2, pdf 1); 32 `SKILL.md` under `.agents/skills` and
  32 mirrored under `.claude/skills` (`git ls-files`, 2026-12-06).
- **Overlapping skills**: `asset-design-systems`, `asset-design-systems-hallmark`,
  `asset-design-systems-uiux-promax`, `lesson-path`. No animation skill exists; no
  tracked file mentions "greensock" (0 hits, 2026-12-06).
- **Artifact contract**: "Scripts only from cdnjs (preferred), jsDelivr/npm, unpkg,
  Tailwind CDN, jQuery, pinned to exact versions at least two weeks old". —
  [ads] `references/anthropic.md:63`
- **Live artifact rules**: scripts may load from cdnjs, `cdn.jsdelivr.net/npm/` and
  unpkg; "a library only if it does real work, as a UMD build pinned to an exact version
  at least two weeks old"; "One purposeful motion, off under prefers-reduced-motion". —
  [artifacts-guide]
- **GSAP on the allowed CDNs**: `https://cdnjs.cloudflare.com/ajax/libs/gsap/3.15.1/gsap.min.js`
  and `https://cdn.jsdelivr.net/npm/gsap@3.15.1/dist/gsap.min.js` both return 200; the
  cdnjs API reports version 3.15.1, license "Standard 'No Charge' GreenSock License"
  (2026-12-06). — https://api.cdnjs.com/libraries/gsap?fields=version,license
- **Hallmark motion rule**: "never `transition: all`; never animate `width`, `height`,
  `top` or `left`; every animation has a `prefers-reduced-motion: reduce` branch and the
  content shows with scripting off". — [hallmark] `references/foundation.md:63`
- **asset-design-systems**: fallbacks include `prefers-reduced-motion` (`SKILL.md:94–96`);
  no JavaScript rule; output is a local `.html` file.
- **UI UX Pro Max catalogue**: eight reference files name GSAP as a framework option, for
  example "Frameworks: gsap, framer-motion" (`references/kinetic-typography.md:37`) and
  "GSAP ScrollTrigger, split text" (`kinetic-typography.md:8`). The skill does not
  require any library. — [uupm]
- **lesson-path**: the page is built by `build_page.py` from a template with one inline
  `<script>`; no `<script src>`; transitions only under
  `@media (prefers-reduced-motion:no-preference)` (`assets/lesson-page.html:92`). — [lesson]
- **Earlier study**: the UI UX Pro Max R&D study listed its "20 GSAP motion skeletons
  (`motion.csv`)" among things the target adds, under a "borrow ideas only" verdict. —
  `R&D/ui-ux-pro-max-research/research_notes/UI UX Pro Max is popular but too heavy for the harness - borrow ideas only/alternatives_and_fit.md:62`
- **Hosts**: Claude Code, Codex, OpenCode and Antigravity each have a
  `utilizing-tools-*` skill and a `docs/tools/<host>/README.md`. — `docs/README.md:15–19`

### Inferences
- Inference: GSAP fits as an optional library for HTML outputs that need sequenced or
  scroll-scrubbed motion. It does not fit as a default: the Harness's own rules ask for
  CSS motion that degrades to visible content without scripts.
- Inference: `lesson-path` gains nothing from GSAP. Its page works offline from one file;
  a CDN script would add a network dependency for decoration.

### Gaps
- No HTML output was built with GSAP inside a Claude artifact in this study; the CDN
  allowlist match is read from the rules, not observed in a rendered page.

## 2. Alternatives

### Takeaway
For the Harness's outputs, native CSS (transitions, `@keyframes`, and now scroll-driven
animations) covers most needs with no dependency. Among libraries, Motion and anime.js
are MIT-licensed; GSAP is the most complete for timelines, ScrollTrigger and SVG/text
plugins but carries Webflow's proprietary license. Motion also ships an official AI kit
with an MCP server.

### Cited Findings
| Option | License | Stars (2026-12-06) | npm weekly downloads (2026-11-29 to 12-05) | Agent material |
| :--- | :--- | ---: | ---: | :--- |
| GSAP 3.15.1 | Webflow "No Charge" (proprietary) | 31,903 | 9,050,915 | official skills (MIT), `llms.txt`, no MCP |
| Motion 15.0.1 (`motiondivision/motion`) | MIT | 36,132 | 41,688,313 (`motion`); 76,305,074 (`framer-motion`) | official AI Kit: skill + MCP |
| anime.js 5.0.0 (`juliangarnier/anime`) | MIT | 75,527 | 1,312,273 | not checked |
| CSS transitions, `@keyframes`, Web Animations API | web standard | n/a | n/a | n/a |

Sources: https://api.github.com/repos/greensock/GSAP,
https://api.github.com/repos/motiondivision/motion,
https://api.github.com/repos/juliangarnier/anime,
https://api.npmjs.org/downloads/point/last-week/gsap (and `/motion`, `/framer-motion`,
`/animejs`), https://registry.npmjs.org/motion/latest,
https://registry.npmjs.org/animejs/latest, https://motion.dev/docs/ai-kit.
- **CSS scroll-driven animations**: InfoQ reports that Firefox 159 shipped them on by
  default, making the feature Baseline; WebKit documents support from Safari 26. —
  https://infoq.com/news/2026/12/firefox-159-scroll-animations,
  https://webkit.org/blog/17101/a-guide-to-scroll-driven-animations-with-just-css/

### Inferences
- Inference: download counts favour Motion, but much of it is React use through
  `framer-motion`; the Harness outputs plain HTML, where GSAP's UMD build and timelines
  are the simpler fit.
- Inference: if native scroll-driven animation is Baseline, ScrollTrigger's main
  advantage for simple scroll reveals shrinks; it keeps an edge for pinning, scrubbed
  timelines and callbacks.

### Gaps
- The Baseline status of scroll-driven animations rests on one news source (InfoQ,
  December 2026); MDN and caniuse were not read to confirm it. The InfoQ page answers
  405 to automated fetches (2026-12-06), so its claim is known only from the web search
  summary.
- anime.js agent material was not checked.

## 3. Fit checks

### Takeaway
As a library, GSAP passes every check except license purity. As installed agent skills,
`gsap-skills` fails on context load, write surface and steering. The fit is "Borrow":
write a short, neutral motion-library rule into the existing design skills, with GSAP as
the named option for complex motion, and point to `gsap.com/llms.txt` for details.

### Cited Findings
- **Overlap**: design skills already own motion rules (Hallmark foundation, ADS
  fallbacks, Artifact contract); no skill owns JavaScript animation libraries. See
  section 1.
- **Write surface**: library none. Skills: `/plugin marketplace add` changes Claude Code
  plugin settings; `npx skills add` and the copy route write to user-level skill folders
  (`~/.claude/skills/`, `~/.codex/skills/`, `~/.config/opencode/skills/`,
  `~/.gemini/antigravity/skills/`). — https://github.com/greensock/gsap-skills
- **Session retrieval**: neither the library nor the skills block or reroute Read, Grep
  or session-start reads; the skills ship no hooks.
- **Host coverage**: skills claim Claude Code, Codex, OpenCode and Antigravity (plus
  Cursor, Copilot, Pi); the library is host-independent.
- **Context load**: skills add about 650 tokens of descriptions to every session and up
  to about 23,000 tokens of bodies when triggered (note `agent-skills-and-mcp.md`). The
  library and `llms.txt` add nothing until used.
- **Data and supply chain**: no network calls in GSAP's source; zero dependencies; no
  install scripts; CDN load is the only network event; pin `3.15.1` (4.0 is in beta). See
  `maturity-license-risk.md`.
- **License and governance**: library under Webflow's revocable, amendable "No Charge"
  license with a no-code-builder prohibition; skills under MIT. See
  `maturity-license-risk.md`.

### Inferences
- Inference: verdict Borrow. Adopting the skills would load vendor steering into every
  session; adopting GSAP as a default would contradict the CSS-first rules.

### Gaps
- No pilot page was built; the value of a GSAP rule for real User requests is untested.
