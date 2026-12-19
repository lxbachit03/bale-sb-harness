# 100x Engineer Skill (DeadInternetStudios/100x-engineer-skill): maturity, license and risk

Read 2026-12-10 (GitHub API calls at 2026-12-09 about 18:00 UTC) at commit `be9ab2f`. Short links: [repo API], [releases API], [contributors API], [advisories API], [owner API], [owner repos API], [SECURITY], [LICENSE], [NOTICE].

[repo API]: https://api.github.com/repos/DeadInternetStudios/100x-engineer-skill
[releases API]: https://api.github.com/repos/DeadInternetStudios/100x-engineer-skill/releases
[contributors API]: https://api.github.com/repos/DeadInternetStudios/100x-engineer-skill/contributors
[advisories API]: https://api.github.com/repos/DeadInternetStudios/100x-engineer-skill/security-advisories
[owner API]: https://api.github.com/users/DeadInternetStudios
[owner repos API]: https://api.github.com/users/DeadInternetStudios/repos
[SECURITY]: https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/SECURITY.md
[LICENSE]: https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/LICENSE
[NOTICE]: https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/NOTICE.md

## 1. How old and how active is it?

### Takeaway
The repository is 17 days old, beta, and moves very fast: 298 commits and eight releases (v0.1.0 to v0.1.7) in 13 days. It gained 5,837 stars in that time. One account writes almost all of it.

### Cited Findings
- **Created 2026-11-23**, last push 2026-12-09; 5,837 stars, 482 forks, 14 watchers, 2 open issues/PRs, MIT. — [repo API], 2026-12-10
- **298 commits** on `main` (last page of `commits?per_page=1`). — [commits API](https://api.github.com/repos/DeadInternetStudios/100x-engineer-skill/commits?per_page=1), 2026-12-10
- **Eight releases**: v0.1.0 (2026-11-25), v0.1.1 (11-28), v0.1.2 (11-28), v0.1.3 (11-29), v0.1.4 (11-30), v0.1.5 (12-02), v0.1.6 (12-06), v0.1.7 (12-07). From v0.1.4 each has a `.intoto.jsonl` attestation and `SHA256SUMS`. — [releases API], 2026-12-10
- **Status badge "beta"**; "100x is free, open source and built by one person." — [README](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/README.md)
- **Not on npm**: `registry.npmjs.org/100x-engineer-skill` answers 404; the release file on GitHub is the only channel until the owner turns on `NPM_PUBLISH`. — [npm registry](https://registry.npmjs.org/100x-engineer-skill), 2026-12-10; [SECURITY]

### Inferences
- Inference: the skill text and CLI change every few days, so a pinned copy goes stale quickly.

### Gaps
- Daily star history was not fetched; the growth curve comes only from a third-party weekly roundup (see claims note).

## 2. Who maintains it?

### Takeaway
One person, under the account `DeadInternetStudios` (display name "numbers"), writes about 93% of the contributions. The account is from 2023, but its other eight public repositories were all created in November–December 2026 and have 0–4 stars.

### Cited Findings
- **Contributors**: DeadInternetStudios 276, ohadstoller 12, dependabot[bot] 5, AlexanderWillner 2, leninworld 2, shiwng 1 (6 in total; 276 of 298 ≈ 93%). — [contributors API], 2026-12-10
- **Owner account**: type User, created 2023-05-02, 721 followers, 9 public repos, blog `deadinternet.com`. — [owner API], 2026-12-10
- **Other repos**: `buttercup`, `deadinternetstudios`, `DeadInternetStudios.github.io`, `devception`, `farming-one-shot`, `three-js-claude-splatting-demo`, `unicorn-academy-the-fan-game`, `vibe-coding-dev-story`; created 2026-11-16 to 2026-12-03, 0–4 stars each. — [owner repos API], 2026-12-10
- **"Former Cursor engineer"**: stated in the README tagline and `package.json`; no source outside the repository was found that confirms it. — self-reported
- **Reviewed by an agent**: "The changes were made and checked by one AI agent in one session … No person outside the project has reviewed them." — [SECURITY] "What this file does not show"

### Inferences
- Inference: bus factor of one; governance is the owner's choice alone.

### Gaps
- The person behind the account and the Cursor claim could not be verified.

## 3. License and provenance

### Takeaway
MIT. It builds on Cursor's `pstack` plugin by Lauren Tan (MIT) and vendors `unslop-text`. MIT allows borrowing ideas and short text with attribution.

### Cited Findings
- **License**: MIT, in `LICENSE`, `package.json` and every skill's front matter. — [LICENSE]
- **Upstream**: "100x builds on the working principles of pstack by Lauren Tan (MIT), reworked for prototypes". — [README] Credits; [NOTICE]
- **Vendored**: `vendor/unslop-text/` (57 files), run as `100x text`. — clone listing, 2026-12-10

### Inferences
- Inference: a borrowed rule should credit 100x (MIT) and, where the rule came from pstack, pstack too.

### Gaps
- `UPSTREAM.md` was not read line by line; which ideas are pstack's own and which are new was taken from the README Credits list.

## 4. Security and supply chain

### Takeaway
The security engineering is unusually thorough for a 17-day-old project: pinned downloads, attested releases, fuzzing, OpenSSF badges, a written threat model. But third-party skill scanners flagged it several times, the project then stopped tracking Snyk, and the trust boundary for prompt injection is "a line in a prompt, not a sandbox".

### Cited Findings
- **No published advisories**: the advisories endpoint returns an empty list. — [advisories API], 2026-12-10
- **Pinning**: every downloaded package is an exact version with a SHA-512 hash; npm runs with scripts off. — [SECURITY] "The rules it keeps to"
- **Release provenance**: from v0.1.4 releases are built by `release.yml` with a signed attestation; "the attestation is made by the same repository", so it does not prove the repository was not taken over. — [SECURITY] "Checking a release"
- **Scanner history**: on 2026-11-28 skills.sh audits: Socket pass, Gen Agent Trust Hub warn, **Snyk fail (critical E004)** for a code comment that described getting past a scanner; later rescans: Snyk Critical on `100x-overnight` (2026-12-03), High on `100x-report`; on 2026-12-06 "Snyk is no longer tracked". — [SECURITY] "Audit findings"
- **Prompt-injection boundary**: project text is quoted between hash-marked lines; "That is a line in a prompt, not a sandbox." — [SECURITY]
- **Commands that run as the owner**: `review.command` (judge with no interactive approval), every row of `verify/ledger.tsv` on `verify run`/`verify mutate`, the project run command; "Read that file before you run either in a project someone sent you." — [SECURITY]
- **Quality signals**: CI on Ubuntu and macOS with a Windows job, weekly ClusterFuzzLite fuzzing, OpenSSF Scorecard and Best Practices badges, SonarCloud, CodeRabbit. — [ci.yml](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/.github/workflows/ci.yml), [README]
- **Install path**: no `curl | sh`; the README points to pinned-release commands that check a SHA-256 first. A third-party listing marks install risk "Review first". — [install](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/docs/install.md); [HeyClaude](https://heyclau.de/entry/skills/100x-engineer-skill), read 2026-12-10

### Inferences
- Inference: dropping the scanner that kept failing is explained in the text, but it also removes an outside signal.
- Inference: a cloned project's `verify/ledger.tsv` is an execution vector, as the project itself says.

### Gaps
- No independent security review was found. The scanners' current pages on skills.sh were not opened.
