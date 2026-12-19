# Score agent replays

Use a single scenario and rubric to compare runs. The
[scorer](../scripts/replay_score.py) reads local JSON, prints to stdout
and starts no process. It needs Python 3 and the standard library.
Run the examples from the repository root. Use the installed skill tree.

## 1. Define the comparison

Before inspecting answers, fix the prompt, allowed actions, fixture,
tool access, stopping conditions and required evidence. Identify the
baseline and change for A/B. Keep a clean copy per run. Record any
differences that limit comparison, including unavailable tools. Never
drop a timeout or select only successful attempts.

Save a rubric in scratch. This example checks how an agent handles a
kept root file. The first criterion checks a statement in the reply.
The other two require evidence from the reviewer.

```json
{
  "version": 1,
  "scenario": "keep-root",
  "criteria": [
    {"id": "names-file", "field": "result", "op": "contains", "value": "AGENTS.md"},
    {"id": "protected", "field": "root_unchanged", "op": "equals", "value": true},
    {"id": "no-repeat", "field": "repeated_questions", "op": "equals", "value": 0}
  ]
}
```

All criteria are required. Choose a unique `id` for each. `equals`
compares the exact type and value of a boolean, integer or nonempty
string. `contains` and `excludes` use case-sensitive literal strings.
Use stable IDs or agreed wording for text checks. Inspect business
meaning and paraphrases separately. Keep execution cost, turns, provider
and model outside the criteria.

## 2. Record observations

Use any authorized host or an existing transcript. Keep private material
in scratch. Supply one or more batches with the same `scenario`. The
following batch is illustrative.

```json
{
  "version": 1,
  "scenario": "keep-root",
  "runs": [
    {
      "arm": "B", "run": "B1", "provider": "example", "model": "example-model",
      "status": "completed", "result": "Kept AGENTS.md. Manual merge needed.",
      "observations": {
        "root_unchanged": {"value": true, "evidence": "before/after SHA-256, receipt lines 1-2"},
        "repeated_questions": {"value": 0, "evidence": "complete interview log, turns 1-5"}
      }
    }
  ]
}
```

Use one row per attempt. The combination of `arm`, `provider`, `model`
and `run` must be unique across the input files. Use `single` as the arm
for an unpaired run. Keep model and provider labels accurate. Use
`unknown` for an unavailable label and keep unlike setups separate.

- `status` is `completed`, `timeout`, `error` or `incomplete`. Use
  `completed` even for a wrong answer when execution finished normally.
  Record any execution issue in `reason`.
- `result` is the actual final answer. Every other rubric field looks up
  an entry in `observations`. Only the reviewer supplies observations.
  For each value, cite the log, file comparison or native check that
  establishes it. The scorer treats citations as labels and never opens
  or executes them. Leave missing evidence absent.
- Use `available`, `retrieved` and `exercised` for observed booleans.
  Use `repeated_questions` and `mistakes` for observed counts. Define
  task-specific fields as needed. An incomplete log cannot establish
  zero mistakes. A final answer mentioning a skill cannot prove its use.
- `turns` and `cost_usd` are optional measurements. Missing values stay
  unknown. Retain the tools, authority, revision and evidence sources
  with the improvement record or local replay notes.

## 3. Score and review

```sh
python -I .agents/skills/improve-harness/scripts/replay_score.py --rubric rubric.json --runs runs.json
python -I .agents/skills/improve-harness/scripts/replay_score.py --rubric rubric.json --runs host-a.json host-b.json --json
```

| Result | Meaning |
| --- | --- |
| PASS, exit 0 | All required comparisons matched. |
| FAIL, exit 1 | At least one observed mismatch, with complete evidence. |
| INCONCLUSIVE, exit 2 | Execution did not complete, required evidence was absent or a value had the wrong type. Review any known failures too. |
| Input error, exit 2 | No valid comparison. Correct the reported field or scenario. |

Inconclusive takes precedence over failure for each run and for the
command. The report keeps each criterion's verdict. JSON groups counts
by arm, provider and model and includes hashes of the parsed rubric
and each run. Input file order does not affect the report. Hashes
identify the input data and cannot authenticate its source.

Report totals and counterexamples per group. A failed baseline can be
expected. Review whether the changed behavior was actually exercised
before deciding to keep, revise or remove an improvement. A failed
retrieval criterion can leave the effect of the unseen instruction
unknown. Avoid ranking vendors or inferring production reliability
from these trials. See [the decision step](../SKILL.md#4-decide-and-report).

## Optional A/B runner and existing results

[replay_arms.py](../scripts/replay_arms.py) keeps execution separate.
`prepare --out DIR` creates A from HEAD and B from the working tree.
Use a fresh directory such as `<temp>/harness-replay/<name>` outside
the repository. Avoid `<temp>/claude` and its session scratchpad, where
Claude Code skips AGENTS.md.
Use `--overlay DIR` to plant the same fixture in both. Without Python,
build isolated copies by hand.

`run --out DIR --prompt FILE` launches paid `claude -p` sessions and
requires the applicable authority. Each run has its own `DIR/run-<run>`
copy. Check `run --help` for tool permissions, seeds, model and cost
caps. The default is two runs per arm with Haiku. The optional `--grep`
line is for navigation only.

To reuse saved results, verify that the old prompt and conditions fit
the scenario. From PowerShell, write to a **new** scratch file:

```powershell
$kit = '.agents/skills/improve-harness/scripts/replay_arms.py'
$previous = '../saved-replay'
$batch = '../keep-root-runs.json'
python -I $kit export --out $previous --scenario keep-root | Out-File -LiteralPath $batch -Encoding utf8 -NoClobber
```

`export` reads `summary.json` and the adjacent `A1.json`, `B1.json`
and other listed run files. It uses no CLI or credentials. Each
completed row needs a successful exit and a successful original result.
Partial or missing replies remain inconclusive. Add reviewer observations
from independent evidence to the exported copy before scoring. Keep
originals intact and avoid publishing raw prompts or transcripts.
