# Taste Skill (Leonxlnx/taste-skill): claims and independent evidence

Read 2026-12-06 at commit `952435f`. Sources: [README](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/README.md),
[site](https://www.tasteskill.dev/), [Tessl registry](https://tessl.io/registry/skills/github/Leonxlnx/taste-skill/design-taste-frontend/evals),
one web search on 2026-12-06 ("taste-skill" Leonxlnx review agent skill frontend design).

## 1. What the target claims

### Takeaway
The claims are about output quality: sites "at the figma.com and x.ai level" that do not
look generic or "AI-made". All of them are self-reported. The proof offered is four
screenshots from earlier v2 runs and a launch film.

### Cited Findings
- **Quality bar** (self-reported): "professional company websites at the `figma.com` and
  `x.ai` level instead of assembling a generic landing page". — [README](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/README.md)
- **Examples** (self-reported): four WebP screenshots in `examples/v2/` from "earlier v2
  runs", with photograph credits; they predate 2.5. — [README](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/README.md), [examples/v2/CREDITS.md](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/examples/v2/CREDITS.md)
- **Site demo** (self-reported): a browser-check demo going from "3 FAIL, 2 WARN" in round 1
  to "0 FAIL, 0 WARN" in round 2; no numeric benchmark. — [site](https://www.tasteskill.dev/) (fetched 2026-12-06)

### Inferences
- Inference: the checker makes the rules enforceable, so the skill's outputs follow its
  own rules; whether those rules make a better site is a taste claim with no measurement.

### Gaps
- No before/after comparison, user study or eval with and without the skill was found.

## 2. Independent checks

### Takeaway
No independent quality evaluation was found. Registries list the skill; Tessl shows no
review, no evals and a failed security scan for `952435f`. The only independent technical
reviews found are the GitHub issues (#195, #202, #211, #223), which report defects, not
quality.

### Cited Findings
- **Tessl** (fetched 2026-12-06): review and quality pages "No review data available";
  evals "No evaluations available"; security "Failed to scan". — [review](https://tessl.io/registry/skills/github/Leonxlnx/taste-skill/design-taste-frontend/review), [evals](https://tessl.io/registry/skills/github/Leonxlnx/taste-skill/design-taste-frontend/evals), [security](https://tessl.io/registry/skills/github/Leonxlnx/taste-skill/design-taste-frontend/security)
- **Search results** (2026-12-06): registry and directory listings (Tessl, mcpservers.org,
  mcp.so, Enterprise DNA, TrueFoundry, Maxim) and forks; Enterprise DNA states it has not
  installed or tested the skill. — [Enterprise DNA](https://enterprisedna.co/directories/skills/design-taste-frontend), [mcpservers.org](https://mcpservers.org/agent-skills/leonxlnx/design-taste-frontend)
- **#195** (closed 2026-11-06): "The workflow and deliverable are static-HTML only"; the
  2.5 README now describes builds inside an existing framework project. — [#195](https://github.com/Leonxlnx/taste-skill/issues/195)
- **#223** (open, 2026-11-24): "inspector false positives, navigation errors, and conflicts
  between the brief" and the rules. — [#223](https://github.com/Leonxlnx/taste-skill/issues/223)
- **#244** (open, 2026-12-02): "Doesn't work" on claude.ai, upload above 30 MB. — [#244](https://github.com/Leonxlnx/taste-skill/issues/244)

### Inferences
- Inference: popularity (126k stars) is the main signal of value, and stars measure
  attention, not output quality.

### Gaps
- Output quality could be checked only by running the kit on a brief, which `rnd`
  does not do.
