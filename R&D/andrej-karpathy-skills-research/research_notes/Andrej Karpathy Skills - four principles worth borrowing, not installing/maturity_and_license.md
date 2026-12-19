# Andrej Karpathy Skills (multica-ai/andrej-karpathy-skills): maturity, license and risk

Read 2026-12-05 at commit `2c606141936f1eeef17fa3043a72095b4765b9c2`.
Sources: [API](https://api.github.com/repos/multica-ai/andrej-karpathy-skills),
[REPO](https://github.com/multica-ai/andrej-karpathy-skills),
[PULLS](https://github.com/multica-ai/andrej-karpathy-skills/pulls),
[PR156](https://github.com/multica-ai/andrej-karpathy-skills/pull/156),
git history from a blobless clone on 2026-12-05.

## 1. Age, activity and adoption

### Takeaway
The repository is ten months old and very popular, but it has been idle since
2026-04-20: about 7.5 months without a commit, no releases, and 110 open pull
requests. The star count is real on GitHub (238,586 by the API), but stars measure
attention, not effect.

### Cited Findings
- **Created** 2026-01-27; **last push** 2026-04-20T10:05:04Z. — [API](https://api.github.com/repos/multica-ai/andrej-karpathy-skills), read 2026-12-05.
- **Stars 238,586; forks 23,696; watchers 1,326**; `open_issues_count` 139. — [API](https://api.github.com/repos/multica-ai/andrej-karpathy-skills), read 2026-12-05. The web page showed "239k" stars and 23.7k forks the same day. — [REPO](https://github.com/multica-ai/andrej-karpathy-skills)
- **28 commits**, 8 author names; Jiayuan Zhang / Jiayuan 17, Shehab Tarek 5. — `git rev-list --count HEAD`, `git shortlog -sn`.
- **Releases: 0.** — `GET /releases`, 2026-12-05.
- **Pull requests: 110 open, 65 closed**; newest open is #219. — [PULLS](https://github.com/multica-ai/andrej-karpathy-skills/pulls), web read 2026-12-05.
- **Issues tab** showed 0 open issues on 2026-12-05, while the API counts 139 open
  issues plus PRs. — [issues](https://github.com/multica-ai/andrej-karpathy-skills/issues)
- **Repo size** 20 KB; plugin version `1.0.0` in both JSON files, never bumped. — [API](https://api.github.com/repos/multica-ai/andrej-karpathy-skills), plugin.json.

### Inferences
- Inference: the 110 unreviewed PRs (new principles, AGENTS.md, other hosts) show
  demand that the maintainer does not process; the text is effectively frozen.
- Inference: a frozen 65-line text is low risk to read and copy; it is a poor fit to
  depend on as a live plugin that should improve.

### Gaps
- The 139 vs 110+0 mismatch was not resolved; the API ran out of unauthenticated
  quota (60/hour, shared with sibling sessions) before the issue list could be read.
- The aggregator figure the batch started from was not compared; this note uses only
  GitHub figures.

## 2. License

### Takeaway
There is **no LICENSE file**. GitHub reports `license: null`. MIT is declared only in
`plugin.json`, the `SKILL.md` front matter and the README's last line. A PR that adds
the MIT file has been open since 2026-05-25 with no review.

### Cited Findings
- **API** `license: None`. — [API](https://api.github.com/repos/multica-ai/andrej-karpathy-skills), 2026-12-05.
- **Declared MIT**: `plugin.json` `"license": "MIT"`, `SKILL.md` line 4, README line 171. — files at `2c60614`.
- **PR #156** "Add MIT LICENSE file (matches license declared in plugin.json + SKILL.md)",
  opened 2026-05-25, open, "No reviews", one participant. Earlier attempts #107 and #47
  are closed. — [PR156](https://github.com/multica-ai/andrej-karpathy-skills/pull/156), GitHub search API 2026-12-05.

### Inferences
- Inference: the declared intent is MIT, so quoting or paraphrasing short rules with
  attribution is low risk. Copying the file verbatim into a repository is cleaner after
  a LICENSE file lands.

### Gaps
- No legal review; this is a reading of the metadata only.

## 3. Security and supply chain

### Takeaway
The target ships no executable code, so the supply-chain surface is small. The risks
are the `curl … >> CLAUDE.md` install path, which pulls an unpinned `main` file into
the agent's instructions, and the owner rename.

### Cited Findings
- **No code**: only Markdown, `.mdc` and two JSON manifests. — `git ls-files` at `2c60614`.
- **Unpinned fetch**: README lines 119 and 125 fetch
  `raw.githubusercontent.com/forrestchang/andrej-karpathy-skills/main/CLAUDE.md`. — [README](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/README.md)
- **Security advisories**: not read (API quota exhausted). — gap.

### Inferences
- Inference: whoever controls `main` controls what an agent using Option B reads next
  time it re-runs the command. Pinning to a commit avoids that.

### Gaps
- Security advisories endpoint not read.
