---
name: init-harness-repo
description: Scaffold a minimal Harness (AGENTS.md, routing file, improvements, layers, constraints, templates) in the current repository after a short User interview.
disable-model-invocation: true
---

# Init Harness Repo

Initialize a **harness repo**: the folder the User names in step 2, plus a root
`AGENTS.md` that routes every session into it. Every scaffolded Harness keeps
two mindsets, written into its `AGENTS.md`:

- **Top-Down** (default): read the routing file first and load a routed
  resource only when the User's intent needs it, to save tokens.
- **Bottom-Up** (agent's judgment): search files directly when Top-Down
  routing cannot answer, trading tokens for retrieval quality.

Inspect only what each step needs. Use [the generator](scripts/scaffold.py)
for the plan, creation and verification. It reads the file contents from
[scaffold.md](scaffold.md). The interview supplies the answers and decisions.

**Asking the User.** Every question in this skill is asked one at a time
(Meta-Prompting), through the host's structured question tool when it has
one. Put the recommended option first, give each option a one-line
explanation, and always include a free-text answer. Offer other options only
when the repository gives a concrete reason for them.

## 1. Inspect the target

Work at the repository root (the current working directory unless the User
named another). List the root.

If root `AGENTS.md` or `CLAUDE.md` exists, list which ones and ask now,
before the interview:

- **Keep <the existing file names>** (recommended; name the files in the
  label, for example "Keep AGENTS.md"): create the rest of the scaffold and,
  in the report, hand the User the generated text of each kept file to merge
  by hand.
- **Cancel**: create nothing; go to step 5.

Done when you know whether root `AGENTS.md` and `CLAUDE.md` exist and, if
either does, the User has chosen.

## 2. Interview the User

1. **Harness folder**: recommended `docs-harness`. From now on, "harness
   repo" means this folder.
2. **Orchestrator name**: recommended `BALE`. The User calls this name when
   the current main agent should coordinate another main agent.
3. **Harness goal**: there is no recommended option. Offer two or three
   concrete goals inferred from the repository (README, manifests, top-level
   folders), unranked, plus the free-text answer. The goal tells future
   agents what context the User wants results in.
4. **Routing filename**: recommended `INDEX.md`, the Top-Down entry file
   inside the harness folder.

After question 1, check whether the selected folder exists. Allow nested
repository-relative folders. After question 4, run the preview below
to find existing scaffold files. On a conflict, list the paths and ask:

- **Pick another name** (recommended): ask that question again.
- **Skip existing paths**: create only the missing files.
- **Cancel**: create nothing; go to step 5.

If an answer is ambiguous, ask a follow-up before moving on. Reuse any
explicit answers and keep decisions. A cancel stops before `--write`.

Done when all four answers are recorded and every conflict has a User
decision. Existing files stay byte-identical whatever the User chooses.

## 3. Preview and create

Resolve `scripts/scaffold.py` from this skill. Run with Python 3.9 or
later. Pass answers as individual arguments without executing the text.
For example, from the checkout containing the skill in PowerShell:

```powershell
$script = '.agents/skills/init-harness-repo/scripts/scaffold.py'
$answers = @('--root', '../consumer', '--folder', 'docs-harness',
             '--orchestrator', 'BALE', '--goal', 'Explain changes to checkout.',
             '--routing', 'INDEX.md')
python -I $script @answers
```

Substitute the target and all four answers. Use `.claude` when running
its copy. The default mode previews without writing. Add `--json` for
structured results. A plan is not authorization to create files.

Pass each approved existing path with `--keep`. For example, after the
User keeps `AGENTS.md` and accepts an existing `docs-harness` folder,
append `@('--keep', 'AGENTS.md', 'docs-harness')` to `$answers`. Keeping
the folder leaves each file inside it a separate choice. Group the
remaining conflicts in the step 2 question. Never infer consent from
the preview. If a path is unsafe, redirected or blocked by a file,
resolve the destination before retrying. Preview the final selection.

For an authorized creation with a clean plan, use the same arguments:

```powershell
python -I $script @answers --write
```

The command creates only missing files and verifies them on disk.
It never overwrites an existing file. If interrupted, review the listed
paths and preview again. Never clear a folder to retry.

## 4. Verify the routes

Read the write report. To repeat verification without changing files,
run `python -I $script @answers --check`. This checks the initial
scaffold against the same answers and templates. It excludes kept
files from content and outgoing link checks. Report their coverage gap.
Use the full project workflow for later intentional customization.

Exit 0 means the selected checks passed. Exit 1 lists conflicts or
drift. Exit 2 reports invalid input or an execution failure. Never
report a preview as a completed write. Review Git coverage separately.

Without Python, apply [the templates](scaffold.md) by hand. Check for
unfilled `{{` markers and verify each local Markdown link in the new
files from the directory containing it. Apply the same checks:

- every link target exists;
- the routing file links to `AGENTS.md` and to each folder README;
- `AGENTS.md` links to the routing file, and `CLAUDE.md` contains the line
  `@AGENTS.md` (skip the check for a file the User kept);
- every folder README links back to the routing file;
- Layer 1 and its `agents/README.md` link to each other. The add-on
  guide links to the layers selection rules. Check that an enabled
  shared instruction applies alongside only the enabled exact model
  and effort match. An unknown model skips model add-ons;
- `layers/README.md` and `harness-constraints/README.md` state the toggle
  rule.

Correct only errors in files you created, then recheck. The script runs
`git check-ignore -v` for scaffold files, including kept files. It labels
ignored files the User kept. Without the script, run the Git check
yourself. Report unavailable Git checks and any external links separately.
For ignored paths ask whether to add narrowly scoped re-include rules
to the repository `.gitignore` (recommended), leave the paths ignored,
or use a free-text answer. Only edit ignore rules after that decision.
Recheck the selected paths and preserve personal exclusions.

Done when every link resolves, every back-link above is present, and every
ignored path has a User decision.

## 5. Report

Tell the User:

- the four answers (or the ones collected before a cancel);
- each created path and each skipped path, with the reason;
- the link-check evidence (links checked, zero missing) and any git-ignored
  paths with the ignore rule that matched;
- for each existing `AGENTS.md` or `CLAUDE.md` the User kept: its generated
  text to merge by hand, and a warning that until it is merged, sessions are
  not routed into the harness repo;
- that `harness-check` reports "base revision unknown" until a sync from the
  base Harness repository writes `<harness folder>/.base-revision`
  (`harness-retro` LOOP.md phase 5).

After a successful scaffold, point out where to add shared instructions
(`layers/layer-1/`), exact model add-ons (`layers/layer-1/agents/`),
constraints (`harness-constraints/`) and templates (`templates/`).
Model selection uses runtime identity. Keep the interview at four answers.
Generate only the guide in `agents/` and preserve any existing add-ons.

Preserve `docs-harness/runtime-verification/local/`,
`docs-harness/formal-verification/local/`, the former root
`formal-verification/` and existing evidence beside the shared guide.
Keep personal data ignored. Registry setup is separate from scaffolding.
For an explicit request follow [consumer setup](../../../docs-harness/formal-verification/README.md#consumer-setup).
