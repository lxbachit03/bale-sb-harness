# Agent Skills (addyosmani/agent-skills): maturity, license and risk

Read 2026-12-05 at commit `57d90c8` (v0.6.19). Sources: [GitHub page](https://github.com/addyosmani/agent-skills) (browser-equivalent web read, because `api.github.com` answered 403 for every endpoint on 2026-12-05), [releases](https://github.com/addyosmani/agent-skills/releases), [security](https://github.com/addyosmani/agent-skills/security), local history from a treeless clone (`git clone --filter=blob:none`) in the scratch folder.

## 1. Age, activity and maintainers

### Takeaway
Young (first commit 2026-02-15, under 10 months) but very active and popular. Addy Osmani wrote 453 of 957 commits; 119 distinct author names appear. Releases ship about weekly.

### Cited Findings
- **Stars 122.7k, forks 12.8k, watchers 584** (GitHub page, read 2026-12-05). — [GitHub page](https://github.com/addyosmani/agent-skills)
- **957 commits** on `main` (page and `git rev-list --count HEAD`, 2026-12-05). — [GitHub page](https://github.com/addyosmani/agent-skills)
- **First commit 2026-02-15** ("Add AGENTS.md", `0954a4e`). — [commit 0954a4e](https://github.com/addyosmani/agent-skills/commit/0954a4e)
- **Authors**: Addy Osmani 453 commits, ayobamiseun 62, Federico Bartoli 47, Rudy Celekli 42, Joan Leon 42; 119 distinct author names (`git log --format=%aN`, 2026-12-05). The page's Team section lists three maintainers: Addy Osmani, Federico Bartoli, Joan León. — [GitHub page](https://github.com/addyosmani/agent-skills)
- **111 commits in the last 30 days** (`git log --since=2026-11-05`, 2026-12-05). — [commits](https://github.com/addyosmani/agent-skills/commits/main)
- **Releases**: 0.6.19 (03 Dec), 0.6.18 (24 Nov), 0.6.17 (18 Nov), 0.6.16 (14 Nov), 0.6.15 (31 Oct); 21 git tags. — [releases](https://github.com/addyosmani/agent-skills/releases)
- **Open issues 51, open pull requests 51** (nav counts, 2026-12-05). — [issues](https://github.com/addyosmani/agent-skills/issues)

### Inferences
- Inference: release churn is high (5 releases in 5 weeks); a pinned copy would drift fast.
- Inference: the star count is large for a 10-month-old repository; stars measure attention, not proof of effect.

### Gaps
- Contributor count from the GitHub UI was not visible; 119 is author names in git, which may double-count aliases.

## 2. License, security and tests

### Takeaway
MIT license. No published security advisories and no `SECURITY.md`. The repository ships its own validators and a three-tier eval framework, but no published pass rates.

### Cited Findings
- **License MIT**, "Copyright (c) 2025 Addy Osmani". — [LICENSE](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/LICENSE)
- **"There aren't any published security advisories"**; "No security policy detected" (2026-12-05). — [security](https://github.com/addyosmani/agent-skills/security)
- **Eval framework**: trigger, routing and behavioural cases per skill (`evals/cases/*.json`), plugin evals (`evals/plugin/`), CI workflow `test-plugin-install.yml`. — [evals/](https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488/evals)
- **`code-simplification` eval expectation** includes "No new features are added during the simplification" and "Complexity is reduced rather than relocated". — [evals/cases/code-simplification.json](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/evals/cases/code-simplification.json)
- **Rejected-change ledger is empty** (header only). — [evals/skill-impact.md](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/evals/skill-impact.md)
- **Self-reported** comparison claims "an in-repo eval framework that checks the skills actually route and behave". — [docs/comparison.md](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/docs/comparison.md)

### Inferences
- Inference: the evals test that skills fire and behave on fixtures; no published number shows less over-engineering than a no-skill baseline.

### Gaps
- No independent measurement of effect was found. No eval was run (the run executes no target code).

## 3. Supply chain

### Takeaway
The pack is plain Markdown, so the main risk is instruction content, not code. Install paths go through host plugin managers or the third-party `npx skills` CLI.

### Cited Findings
- **Quick start uses `npx skills add addyosmani/agent-skills`**, the vercel-labs skills CLI. — [README](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/README.md)
- **Windows note**: README suggests `git config --global url."https://github.com/".insteadOf git@github.com:` when SSH clone fails. — [README](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/README.md)
- **Hook scripts are Bash and need `jq`, `shasum`/`sha1sum`.** — [hooks/session-start.sh:18-21](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/hooks/session-start.sh)

### Inferences
- Inference: the README's workaround is a global Git setting change; it needs the User's authority under #009.
- Inference: Bash hooks run on Windows only through Git Bash or WSL.

### Gaps
- No telemetry was found in the files read; the scripts were not audited line by line.
