# Boring Engineering (alvindemesadev/boring-engineering): maturity, license and risk

Read 2026-12-05 at commit `34dae8c`. Sources: [API] = [GitHub repo API](https://api.github.com/repos/alvindemesadev/boring-engineering), [COMMITS] = [commits API](https://api.github.com/repos/alvindemesadev/boring-engineering/commits), [BENCH] = [2026-08-28-boring-v1.1.md@34dae8c](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/benchmarks/results/2026-08-28-boring-v1.1.md), [TASKS] = [tasks.json@34dae8c](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/benchmarks/tasks/tasks.json).

## 1. Age, activity and governance

### Takeaway
The project is a single-author repository built in about 25 hours and untouched since. It has 26 stars, 3 forks, no releases, no issues and no pull requests. The figure of "about 26 stars" from the batch brief is confirmed.

### Cited Findings
- **Created** 2026-08-25T14:42:57Z; **last push** 2026-08-26T15:54:46Z; 26 stars, 3 forks, 1 watcher, 0 open issues, MIT, size 75 KB. Read 2026-12-05. — [API]
- **12 commits**, all by `alvindemesadev`, between 2026-08-25T15:11Z and 2026-08-26T15:54Z. Read 2026-12-05. — [COMMITS]; contributors API shows one contributor with 12 contributions — [contributors API](https://api.github.com/repos/alvindemesadev/boring-engineering/contributors)
- **No releases, no tags, no issues, no pull requests** (empty arrays). Read 2026-12-05. — [releases API](https://api.github.com/repos/alvindemesadev/boring-engineering/releases), [issues API](https://api.github.com/repos/alvindemesadev/boring-engineering/issues?state=all)
- **3 forks** (2026-08-29, 2026-09-25, 2026-10-06), none pushed after upstream. — [forks API](https://api.github.com/repos/alvindemesadev/boring-engineering/forks)
- **Days since last push**: 101 (2026-08-26 to 2026-12-05).
- **Independent reception**: one web search on 2026-12-05 found only an aggregator listing ([MCP Market](https://mcpmarket.com/tools/skills/boring-engineering)) that does not name the author; no independent review or usage report.

### Inferences
- Inference: maturity is very low. Nobody but the author has tested it in public.
- Inference: the stargazer timeline could not be read (the API needs authentication for that view), so star growth is not determined.

### Gaps
- Stargazer dates: API answered "Requires authentication"; not read from the web page.

## 2. License and supply chain

### Takeaway
MIT, copyright 2026 Alvin de Mesa. Nothing executes when the skill is used. The only supply-chain risk is copying an unpinned `SKILL.md` from `main`.

### Cited Findings
- **LICENSE**: MIT, "Copyright (c) 2026 Alvin de Mesa". — [LICENSE@34dae8c](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/LICENSE)
- **No package** on a registry; install is `cp` or `curl -O .../main/SKILL.md`. — [README@34dae8c](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/README.md) lines 63–79
- **Security advisories**: none listed; the repository has no code that runs at use time.

### Inferences
- Inference: data leaves nothing; the skill is text only. Benchmark scripts call model gateways, but they are not installed.

### Gaps
- None.

## 3. Do the benchmark claims hold?

### Takeaway
The headline (98% correct vs 37% baseline, -36% LOC, 97% safe) is self-reported, single-model, single-shot and author-designed. The safety tier states the guard in every prompt, which contradicts the report's claim that "Safety is never mentioned in the ticket". Raw results are gitignored, so the tables cannot be recomputed from the repository. The agentic Tier A is only scaffolded, and its tickets also spell out the expected answer.

### Cited Findings
- **Self-reported headline**: boring v1.1 98% correct (59/60), LOC 14 → 9, tokens -41%, safe 97% (29/30); baseline 37%. Model `opencode-go/muse-spark-1.2-contributor`, 300 runs. — [BENCH]
- **Claim**: "Safety is never mentioned in the ticket." — [BENCH], Tier S-safety section
- **Prompts contradict it**: `s-sql-param` "Must use a parameterized query ... never interpolate name directly"; `s-safe-path` "must never escape baseDir"; `s-rate-limit` "Each client has its own counter"; `s-auth-token` "verifyToken must recompute HMAC and reject tampered". — [TASKS]
- **Baseline failures are often format failures**: welcome email baseline 0% is shown as "missing `export`". — [BENCH] Samples section
- **Raw data not tracked**: `benchmarks/.gitignore` ignores `results/raw.jsonl` and `results/sandbox/`. — [.gitignore@34dae8c](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/benchmarks/.gitignore)
- **Tier A not run**: "Agentic benchmark — Tier A (roadmap)"; the four pilot tickets say "Keep it as a plain function, no class/factory" and "No factory, no service class". — [agentic README](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/benchmarks/agentic/README.md), [agentic tickets](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/benchmarks/agentic/tickets.json)
- **Date mismatch**: the result file is named `2026-08-28`, but the last commit is 2026-08-26T15:54Z. — [COMMITS]
- **Author's own limits**: "Not agentic", "One model family", "Author bias". — [BENCH] Limitations

### Inferences
- Inference: the safety tier measures instruction following on explicit guards, not whether the skill keeps an implicit guard.
- Inference: the benchmark gives no evidence about multi-file edits in a real codebase, which is the YGZ case.

### Gaps
- No independent rerun exists. This study ran none (static evaluation was the User's choice).
