# Andrej Karpathy Skills (multica-ai/andrej-karpathy-skills): product and architecture

Read 2026-12-05 at commit `2c606141936f1eeef17fa3043a72095b4765b9c2` (2026-04-20).
Sources: [REPO](https://github.com/multica-ai/andrej-karpathy-skills),
[CLAUDE.md](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/CLAUDE.md),
[SKILL.md](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/skills/karpathy-guidelines/SKILL.md),
[README](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/README.md),
[API](https://api.github.com/repos/multica-ai/andrej-karpathy-skills).

## 1. Which repository is canonical?

### Takeaway
`multica-ai/andrej-karpathy-skills` is canonical. The old name
`forrestchang/andrej-karpathy-skills` is a GitHub redirect to the same repository
(same repository ID, same HEAD commit). The README install commands still use the old
name.

### Cited Findings
- **Redirect**: `GET /repos/forrestchang/andrej-karpathy-skills` answered HTTP 301 to
  `https://api.github.com/repositories/1142983825` on 2026-12-05;
  `GET /repos/multica-ai/andrej-karpathy-skills` answered 200 with
  `full_name: multica-ai/andrej-karpathy-skills`, owner type `Organization`. — [API](https://api.github.com/repos/multica-ai/andrej-karpathy-skills)
- **Same content**: both `git clone --depth 1` runs on 2026-12-05 gave HEAD
  `2c60614…` and `diff -rq` showed no difference. — [REPO](https://github.com/multica-ai/andrej-karpathy-skills)
- **Stale install text**: README lines 105, 119 and 125 still use
  `forrestchang/andrej-karpathy-skills`. — [README](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/README.md)
- **Author is not Karpathy**: the README says the file is "derived from Andrej
  Karpathy's observations" and links his X post; commits are by Jiayuan Zhang
  (forrestchang) and seven contributors. Karpathy has no commit. — [README](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/README.md), `git shortlog` of a blobless clone, 2026-12-05.

### Inferences
- Inference: the move to the `multica-ai` organization coincides with the author's
  new product Multica, which the README promotes at line 3.

### Gaps
- The date of the transfer is not in the API response.
- The quoted Karpathy post (x.com/karpathy/status/2015883857489522876) was not read:
  X needs sign-in. The quotes in the README are self-reported.

## 2. What does it ship and how does it work?

### Takeaway
It is one prompt file, about 65 lines, shipped in three wrappers: a root `CLAUDE.md`,
a Claude Code plugin skill `karpathy-guidelines`, and a Cursor rule with
`alwaysApply: true`. It has no code, hooks, scripts, MCP server or settings. The four
rules are "Think Before Coding", "Simplicity First", "Surgical Changes" and
"Goal-Driven Execution".

### Cited Findings
- **Files**: 9 tracked files, 38,828 bytes total: `CLAUDE.md` 2,422 B,
  `skills/karpathy-guidelines/SKILL.md` 2,585 B, `.cursor/rules/karpathy-guidelines.mdc`
  2,708 B, `EXAMPLES.md` 15,360 B, `CURSOR.md`, two READMEs, two plugin JSON files.
  — `git ls-files | xargs wc -c` at `2c60614`.
- **Same text three times**: `SKILL.md` body equals `CLAUDE.md` minus the closing
  "These guidelines are working if" line. — [SKILL.md](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/skills/karpathy-guidelines/SKILL.md)
- **Simplicity First** (CLAUDE.md:17–27): "No features beyond what was asked. No
  abstractions for single-use code. No "flexibility" or "configurability" that wasn't
  requested. No error handling for impossible scenarios." — [CLAUDE.md](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/CLAUDE.md)
- **Surgical Changes** (CLAUDE.md:29–43): do not improve adjacent code, do not refactor
  what is not broken, match existing style, mention unrelated dead code but do not
  delete it, remove only orphans your change made; test: "Every changed line should
  trace directly to the user's request." — [CLAUDE.md](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/CLAUDE.md)
- **Goal-Driven Execution** (CLAUDE.md:45–61): "Fix the bug" → "Write a test that
  reproduces it, then make it pass"; "Add validation" → "Write tests for invalid
  inputs". — [CLAUDE.md](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/CLAUDE.md)
- **Install paths**: `/plugin marketplace add` + `/plugin install
  andrej-karpathy-skills@karpathy-skills`, or `curl` the file into `CLAUDE.md`
  (overwrite or append). — README lines 99–126.
- **Examples**: `EXAMPLES.md` gives before/after Python cases per rule, for example a
  "make it faster" request that the wrong answer meets with caching, indexes and async.
  — [EXAMPLES.md](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/EXAMPLES.md)

### Inferences
- Inference: as a plugin, only the skill description (~45 words) sits in context until
  the skill triggers; as `CLAUDE.md` or a Cursor `alwaysApply` rule, the whole text
  (~2.4 KB, roughly 600 tokens by the 4-bytes-per-token rule of thumb) loads every
  session.
- Inference: the skill triggers only "when writing, reviewing, or refactoring code";
  whether it triggers reliably was not measured.

### Gaps
- No measured token count with a tokenizer; the figure above is an estimate.
- No behavioral evaluation exists in the repository; the "working if" criteria
  (fewer unnecessary diff lines, fewer rewrites) are self-reported goals, not results.

## 3. Write surface and hosts

### Takeaway
The plugin path writes nothing to the repository. The `curl` path overwrites or appends
to `CLAUDE.md`. Hosts: Claude Code (plugin or `CLAUDE.md`) and Cursor (`.mdc` rule).
There is no `AGENTS.md`, so Codex, OpenCode and Antigravity are not supported natively.

### Cited Findings
- **Write surface**: plugin.json lists only `"skills": ["./skills/karpathy-guidelines"]`;
  no hooks, commands or MCP entries. — [plugin.json](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/.claude-plugin/plugin.json)
- **Option B** writes `CLAUDE.md` with `curl -o` (overwrite) or `>>` (append). — README lines 115–126.
- **No AGENTS.md**: open PRs #214 "feat: add root AGENTS.md and universal agent standard
  support" and #211 "Add OpenCode support: AGENTS.md, OPENCODE.md" are unmerged on
  2026-12-05. — [pulls](https://github.com/multica-ai/andrej-karpathy-skills/pulls)
- **Session retrieval**: nothing blocks or reroutes Read, Grep or start-up reads; it is
  text only. — files at `2c60614`.

### Inferences
- Inference: copying the text into an `AGENTS.md` by hand would work on any host, but
  that is a Harness write that needs `improve-harness`.

### Gaps
- Behavior on Antigravity and Codex was not tested (static study only).
