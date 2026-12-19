# GSAP (greensock/GSAP): maturity, license and risk

Read 2026-12-06. Version 3.15.1, commit `5e6c35ff`. Sources: [gh] =
https://api.github.com/repos/greensock/GSAP, [contrib] =
https://api.github.com/repos/greensock/GSAP/contributors, [npm] =
https://registry.npmjs.org/gsap, [dl] = https://api.npmjs.org/downloads/point/last-week/gsap,
[lic] = https://gsap.com/standard-license, [wf] = https://webflow.com/blog/gsap-becomes-free.

## 1. Age, activity and maintainers

### Takeaway
GSAP is one of the oldest and most used JavaScript animation libraries. It is active, but
it is maintained by a very small team: two accounts own almost every commit to the public
repository, which is a distribution mirror without tests.

### Cited Findings
- **Age**: copyright "2008-2026" in the README; GitHub repository created 2012-09-21;
  npm package created 2014-08-25. — [gh], [npm]
- **Reception**: 31,903 stars, 2,537 forks, 441 watchers, 12 open issues; last push
  2026-11-04 (read 2026-12-06). — [gh]
- **Usage**: 9,050,915 npm downloads in the week 2026-11-29 to 2026-12-05; `@gsap/react`
  1,740,880 in the same week. — [dl], https://api.npmjs.org/downloads/point/last-week/@gsap/react
- **Usage claim**: "over 12 million sites" (self-reported in the README; not checked
  independently). — https://github.com/greensock/GSAP/blob/master/README.md
- **Maintainers**: contributors list shows `jackdoyle` 95 commits, `gsap-dev` 93,
  `PeterDaveHello` 1 (2026-12-06). npm lists one maintainer, Jack Doyle. — [contrib], [npm]
- **Repository content**: the clone holds `README.md`, `SECURITY.md`, `package.json`,
  `src/`, `esm/`, `dist/`, `types/`; no tests, CI config or build scripts (clone listing,
  2026-12-06).

### Inferences
- Inference: the public repository is a release mirror; development and tests happen
  elsewhere. Code review by outsiders is limited to reading the shipped source.
- Inference: bus factor is low, but Webflow ownership (section 2) gives the project
  corporate backing.

### Gaps
- Internal test coverage is not determined; it is not public.

## 2. License and governance

### Takeaway
GSAP is free of charge, including every former Club plugin, but it is **not open source**.
The "Standard No Charge" license belongs to Webflow. It forbids use in visual no-code
animation builders that compete with Webflow, lets Webflow terminate the license, and
lets Webflow amend it by posting new terms. Generating GSAP code with AI tools is
explicitly allowed.

### Cited Findings
- **License field**: `"Standard 'no charge' license: https://gsap.com/standard-license."`
  in `package.json`; GitHub reports `license: null` (no SPDX license). — [npm], [gh]
- **Ownership**: "Thanks to Webflow, GSAP is now 100% FREE including ALL of the bonus
  plugins"; Webflow's post announces the change. The license's effective date is
  2025-04-30, last modified 2025-05-30. — README, [wf], [lic]
- **Grant**: "non-exclusive, worldwide license to use, reproduce, display, and implement
  GSAP Products solely for Permitted Uses" (any website, web application or digital
  interface). — [lic]
- **Prohibited Uses**: use "in tools that allow users to build visual animations without
  code" that compete with Webflow's visual animation building; reverse engineering to
  build Competitive Products; removing notices. — [lic]
- **Termination and amendment**: Webflow "may terminate this GSAP License ... in its
  discretion if you fail to comply"; Webflow may modify the license by posting revised
  terms, and continued use means acceptance; earlier versions stay under their earlier
  terms. — [lic]
- **AI generation**: the FAQ answers that AI-generated GSAP code "is not a Prohibited
  Use". — [lic]
- **Retired summary**: the page source still holds the older "Plain English Summary"
  (no charge "as long as end users are not charged a fee") inside an HTML comment; it is
  not shown to readers (page source read 2026-12-06). — [lic]
- **4.0 beta**: `gsap@4.0.0-beta.5` declares `SEE LICENSE IN LICENSE.md`; that file
  points to the same standard license and repeats the two FAQ answers above. —
  https://unpkg.com/gsap@4.0.0-beta.5/LICENSE.md

### Inferences
- Inference: the Harness's uses (agent-generated HTML pages, lessons, artifacts) are
  Permitted Uses. A Harness tool that lets a User build animations visually without code
  could fall under Prohibited Uses; no such tool exists in the Harness today.
- Inference: the license is a governance risk, not a cost risk. A later amendment could
  restrict new versions; pinned older versions stay usable under their terms.

### Gaps
- No legal review; the reading above is a plain-language reading of the posted terms.

## 3. Security and supply chain

### Takeaway
The security surface is small: no dependencies, no install scripts, no network calls in
the source. The main supply-chain choice is how a page loads it: a pinned CDN URL or a
vendored copy.

### Cited Findings
- **Advisories**: `security-advisories` endpoint returned an empty list (2026-12-06). —
  https://api.github.com/repos/greensock/GSAP/security-advisories
- **Security policy**: `SECURITY.md` asks for reports to info@greensock.com with a
  72-hour response target. — https://github.com/greensock/GSAP/blob/master/SECURITY.md
- **Registry signals**: 3.15.1 carries registry signatures but no provenance
  attestation (`dist.attestations` absent, read 2026-12-06). — https://registry.npmjs.org/gsap/3.15.1
- **No install hooks, no dependencies** in 3.15.1. — [npm]
- **CDN**: the README's tag uses a floating minor version
  (`gsap@3.15/dist/gsap.min.js`). — README
- **Package-name risk**: third-party MCP servers use GSAP in their names (for example
  `bruzethegreat-gsap-master-mcp-server` on npm); they are not from GreenSock. —
  https://classic.yarnpkg.com/en/package/bruzethegreat-gsap-master-mcp-server

### Inferences
- Inference: a Harness rule should pin an exact version (`gsap@3.15.1`) rather than the
  README's floating `@3.15`, so a page renders the same tomorrow.
- Inference: Windows behaviour is not a factor; the library runs in the browser.

### Gaps
- No Subresource Integrity hashes were computed in this study.
