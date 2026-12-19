# 100x Engineer Skill (DeadInternetStudios/100x-engineer-skill): claims versus evidence

Read 2026-12-10 at commit `be9ab2f`. Short links: [README], [PROTOCOL], [lavx], [dosa], [heyclaude], [repowise], [pi-herdr#178].

[README]: https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/README.md
[PROTOCOL]: https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/evals/PROTOCOL.md
[lavx]: https://news.lavx.hu/article/open-source-weekly-week-49-100x-engineer-skill-and-7-more
[dosa]: https://ai.dosa.dev/tools/100x-engineer-skill
[heyclaude]: https://heyclau.de/entry/skills/100x-engineer-skill
[repowise]: https://repowise.dev/repo/deadinternetstudios/100x-engineer-skill/code-health
[pi-herdr#178]: https://github.com/darkrei08/pi-herdr-orchestration/issues/178

## 1. Is there a measured result that 100x improves output?

### Takeaway
No. The project has a careful blind bake-off protocol, but no result is published. The README has an empty placeholder where the benchmark headline should go. The protocol itself limits the question to the fast mockup mode on small web prototypes.

### Cited Findings
- **Placeholder**: the README holds the comment "Benchmark headline goes here: one line and one picture, the same agent with and without 100x, with a link to the method." — [README] line 57
- **Rule for results**: "A number that is not in a file under `docs/evals/` is not in the README." The clone has no `docs/evals/` folder. — [PROTOCOL] "Reporting"; clone listing 2026-12-10
- **Scope of the protocol**: "It covers one fast mode of the skill on small web prototypes. It says nothing about a full 100x run with its judge rounds". — [PROTOCOL] "The question"
- **Known leaks**: in the run of 2026-11-21, five of twenty `skill-on` pages said "UNREVIEWED mockup", and the judge's reasons named it in 7 of 10 verdicts on four of those pairs. — [PROTOCOL] "Threats"
- **Model substitution**: on 2026-11-20 every Cursor helper ran `composer-2.5-fast`, including ones started with another model slug. — [PROTOCOL] "Threats"

### Inferences
- Inference: the honest reading is "not shown". The project's own rules forbid claiming more.

### Gaps
- The result of the 2026-11-21 run is not in the repository, so it could not be read.

## 2. What do the headline claims mean?

### Takeaway
"Formally verified, production-ready code" is marketing. The README narrows it: a pass is a proof only for the model the agent wrote and its bounds; bounded and sampled checks are not proofs; layout and copy get waivers. "Real-life products built with 100x" are self-reported, several "with 100x assistance".

### Cited Findings
- **Tagline**: "turns prompts into formally verified, production-ready code". — [README] line 35, self-reported
- **Narrowing**: "Exhaustive: … the property holds for that model and its bounds"; "Bounded: … not a proof"; "Sampled: … silent about the rest"; "Layout and copy have nothing to state, so they get a recorded waiver". — [README] "What verified means here"
- **Examples illustrated**: the stock-chart run "is made up, so the run is illustrated"; "We made up the times." — [README]
- **Products list**: eight showcased products; four say "built with 100x assistance", four say "built entirely with 100x"; no build logs are linked. — [README] "Real-life products", self-reported
- **One real review shown**: the README went through 100x; "9 problems in the first round … 7 were fixed and 2 waited". — [README], [readme-review.md](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/docs/examples/readme-review.md), self-reported

### Inferences
- Inference: the verification layer is real engineering (an explicit-state checker, mutation proof, a hash-stale ledger), but its value depends on the agent writing a faithful model, which nobody checks independently.

### Gaps
- No independent run of the checker on a third-party project was found.

## 3. How was it received?

### Takeaway
Reception is mostly listings and trend roundups, not tests. The one independent evaluation found (another agent-harness project) chose to adapt the concept and not install it.

### Cited Findings
- **Trend roundup**: a weekly roundup reports growth from 2,029 to 4,970 stars in week 49. — [lavx], read 2026-12-10
- **Listing**: calls it a promising, fast-growing beta that adds verification and review, and warns of long run times and heavy token use. — [dosa], read 2026-12-10
- **Listing**: marks it "Not reviewed", install risk "Review first". — [heyclaude], read 2026-12-10
- **Automated score**: code health 8.6/10 from metrics. — [repowise], read 2026-12-10
- **Independent evaluation**: `darkrei08/pi-herdr-orchestration` issue #178 (2026-12-02): "Direct overlap with engineering-excellence, tdd, review and evidence contracts"; "Formal-verification claims require local validation"; verdict "ADAPT CONCEPT: incorporate small-block proof language into guidance only where it adds coverage." — [pi-herdr#178] comment, 2026-12-02
- **Directory submission**: the maintainer submitted it to `github/awesome-copilot` as an external plugin (issue #6658, 2026-11-29, closed). — [awesome-copilot#6658](https://github.com/github/awesome-copilot/issues/6658)
- **Badges**: "Upstar #1 Riser Of The Week in Agent skills" and "GitNova Seismic Peak" are popularity awards shown in the README. — [README]

### Inferences
- Inference: popularity is high and fast; evidence of better outcomes is absent.

### Gaps
- No user report of a full multi-hour run, with cost, outside the project was found.
