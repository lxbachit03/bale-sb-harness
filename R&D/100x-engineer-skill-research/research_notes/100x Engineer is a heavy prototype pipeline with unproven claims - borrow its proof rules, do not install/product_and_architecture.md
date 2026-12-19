# 100x Engineer Skill (DeadInternetStudios/100x-engineer-skill): product and architecture

Read 2026-12-10 at commit [`be9ab2f`](https://github.com/DeadInternetStudios/100x-engineer-skill/tree/be9ab2fdd5544253ac2be6fbf7078670240e0aa3) (2026-12-09, release 0.1.7), from a `git clone --depth 1` in the session scratch folder. Short links: [README], [SKILL], [SECURITY], [apps], [harnesses], [install], [prove-it].

[README]: https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/README.md
[SKILL]: https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/skills/100x/SKILL.md
[SECURITY]: https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/SECURITY.md
[apps]: https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/skills/100x/references/apps.md
[harnesses]: https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/docs/harnesses.md
[install]: https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/docs/install.md
[prove-it]: https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/standalone/prove-it/SKILL.md

## 1. What does it do, and how?

### Takeaway
100x is a suite of 13 `SKILL.md` skills plus a Node.js command line tool (`100x`). The skills drive one agent through an eight-stage pipeline that turns a brief into a polished prototype: plan, core, build, depth, polish, must-not-break test, second-model review, preview deploy, finish. The CLI keeps the clock, takes Playwright screenshots, starts the judge, keeps a verification ledger and refuses to write the final report while evidence is missing. A normal run takes hours.

### Cited Findings
- **Two parts**: "skills your agent reads, and the `100x` command line tool". The tool "keeps the clock, takes screenshots, runs the judge, checks the proof and writes the report". — [README]
- **13 skills (modes)**: `100x`, `-mockup`, `-overnight`, `-wrapup`, `-solo`, `-judge`, `-grind`, `-status`, `-continue`, `-report`, `-adhd`, `-setup`, `-bakeoff`. A word in a brief never picks a mode. — [README], [SKILL]
- **Pipeline**: eight stages, each ending with a commit, a git tag `100x/<stage>` and a log row; Polish has three passes, each with a judge; Review runs up to 5 judge rounds by default. — [SKILL]
- **Cost**: "A normal run takes hours … a run uses a good part of your plan"; `/100x-mockup` takes about 15 minutes; "Not for small things". — [README]
- **"Formal verification"**: the agent writes six properties per block (state, transitions, preconditions, postconditions, invariants, liveness) and copies `property-checker.mjs`, an explicit-state model checker whose transitions are the project's own functions. Results are labelled exhaustive, bounded or sampled. — [README], [property-checker.mjs](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/skills/100x/assets/property-checker.mjs)
- **Ledger**: `verify/ledger.tsv` in the project; each row holds a hash of the covered code and goes stale when it changes; each property must fail once on a planted bug (`100x verify mutate`) before it counts. — [README]
- **Size at the pinned commit**: 812 tracked files; 15,420 lines in `lib/**/*.mjs`; 91 test files; main `skills/100x/SKILL.md` is 21,374 bytes; its `references/` hold 191,562 bytes; the 13 skills total 129,053 bytes with `prove-it` and `unslop-text`. — measured with `wc` on the clone, 2026-12-10
- **Standalone `prove-it`**: a 4,839-byte skill with no CLI dependency: name the claim, pick the smallest check that could prove it wrong, run it after the last edit, state the scope (exhaustive, bounded or sampled), say what is unverified. — [prove-it]

### Inferences
- Inference: the product is a prototype factory for web or app projects, not a general coding or review aid. Its value depends on a project with a run command, a UI and a second model.
- Inference: "formally verified" means model checking of a small model that the agent writes. The proof covers that model and its bounds, as the README itself says.

### Gaps
- No run was made: the research runs none of the target's code. Behaviour is read from text and code only.

## 2. What does it install or write?

### Takeaway
The install writes to the home folder and links skills into shared skill folders that many apps read. During a run the skills commit and tag in the project, may create a branch, write `.100x/` and `verify/`, and can arm a scheduled watchdog and preview deploys. It reads `CLAUDE.md` and `AGENTS.md` as the owner's rules and writes neither.

### Cited Findings
- **Home folder writes**: `~/.100x/` (settings, install record, run list, night plans, signing key `~/.100x/audit.key`, downloaded packages), `~/.local/bin/100x`, one link per skill in `~/.agents/skills`; `--also <id>` links other apps' folders. — [SECURITY] "What the tool does on your machine"
- **Project writes**: `.100x/` (prompt, state, decisions, screenshots, review files, report), `verify/ledger.tsv`, and `.git/info/exclude` to keep `.100x/` out of git. — [SECURITY]; [lib/init.mjs](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/lib/init.mjs) line 186
- **Git actions**: "Commit locally and often … Never push"; every stage ends with commit and tag; a big change to an existing repo works "on branch `100x/<slug>`"; finish may run `git tag -f 100x/finish`. — [SKILL], [finish.md](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/skills/100x/references/finish.md)
- **Owner rules are read, not written**: the skill reads global and local `CLAUDE.md`, `AGENTS.md`, `.cursor/rules`, and asks one question when a rule forbids something the run needs. — [rules.md](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/skills/100x/references/rules.md)
- **Persistence**: four things can keep running: the gallery server (`127.0.0.1`), its Run button, `100x review-run`, and a watchdog (a scheduled message in the agent app, gated by an end time of at most 7 days). — [SECURITY]
- **Global judge command**: `review.command` is a shell command set only in the global config; the Claude template is `claude -p … --allowedTools "Read,Glob,Grep,Edit(.100x/**),Bash(…)"`; the Codex template uses `--sandbox workspace-write` and is written "From memory of its docs". — [apps]
- **Network**: no analytics; downloads Playwright 1.65.1 and Chromium on `100x browsers`, `@cursor/sdk` 1.4.2 on `100x helper setup`, both pinned by SHA-512; `deploy.preview` defaults to `auto`. — [SECURITY]

### Inferences
- Inference: links in `~/.agents/skills` make the 13 skill descriptions visible to every app that reads that folder (Codex and OpenCode among them), not only to the app where the user installed it.
- Inference: the per-stage commit, tag and branch behaviour needs explicit User authority in this Harness (`#009`), and differs from the User's commit-on-main preference.

### Gaps
- Not determined whether the Claude Code plugin install (`/plugin`) also writes `~/.agents/skills`; the plugin manifest only names `./skills`.

## 3. Which hosts are supported?

### Takeaway
It loads in any app that reads a `SKILL.md` folder; the installer knows 73–75 apps. Only Cursor and Claude Code have had full runs by the author. Codex and OpenCode read the shared folder but are not stated as tested. Antigravity's folder is "not stated by a source", and its judge template is not a sandbox.

### Cited Findings
- **Tested**: "Cursor and Claude Code have had full 100x runs by the author." — [harnesses] "What is not claimed"
- **Claude Code**: `/100x`, folder `~/.claude/skills`, from its own docs; also a Claude plugin, where skills are called `/100x-engineer:<mode>`. — [harnesses], [SKILL]
- **Codex**: `$100x`, folder `~/.agents/skills`. — [harnesses]
- **OpenCode**: `@100x`, folder `~/.agents/skills`. — [harnesses]
- **Antigravity**: call form "not stated by a source", folder `~/.gemini/config/skills`; "`-p` ran here as a judge; the folder and the chat are untested"; the `agy` judge "can run commands the allow list does not name … do not read the list as a sandbox"; "Nobody has run a full review through it yet." — [apps]
- **Windows**: install "not measured" on Windows; needs Git for Windows `sh.exe` for `review.command`; makes junctions when symlinks are refused; launchers go to `%USERPROFILE%\.local\bin`, not on PATH by default. CI runs a `windows-latest` job. — [install], [ci.yml](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/.github/workflows/ci.yml)

### Inferences
- Inference: on the four Harness hosts, only Claude Code has author-run evidence; Codex, OpenCode and Antigravity are "loads the file" claims.

### Gaps
- No independent report of a run on Codex, OpenCode or Antigravity was found.

## 4. What does it add to every session?

### Takeaway
At rest, 13 skill descriptions totalling 4,451 characters (about 1.1k tokens at 4 characters per token). On use, the main skill is 21 KB and the stage references add up to 192 KB, read stage by stage.

### Cited Findings
- **Descriptions**: 13 `description` fields, 4,451 characters in total; each skill also carries a 600-character `compatibility` field. — measured on the clone, 2026-12-10
- **On invocation**: `skills/100x/SKILL.md` 21,374 bytes; "Read a stage's reference when you enter that stage, not before." — [SKILL]

### Inferences
- Inference: a full run reads most of the 192 KB of references over hours, plus judge prompts; the context cost is per run, not per session.

### Gaps
- Whether hosts load the `compatibility` field into context was not determined.
