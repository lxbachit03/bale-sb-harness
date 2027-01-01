# Retro loop: consumer session A and base session B

For a plan-only request, use [Preview a sync](#preview-a-sync) and stop.
The two-session loop starts when the User accepts step 6 of [SKILL.md](SKILL.md). **A** is the session
that ran the retro in the consumer repository. **B** is a session in the base Harness
repository that A starts through the Herdr app. A coordinates. B is a worker
([#074](../../../docs-harness/harness-constraints/1120-session-role-and-judgment.md)): it
answers A, starts no agent, and edits only the base repository and its reply files.

The User's yes at SKILL.md step 6 authorizes **local drafts** in both repositories: the
unstaged, uncommitted edits B applies and A syncs. The **User** decides at phase 7 whether
to keep, change or drop them, and whether to commit or push each repository. Stop and ask
the User before editing a file the User owns, such as `docs/raw-requirements/`, and when
the host refuses a step.

## Preview a sync

Use the [guard](scripts/sync_guard.py) from the updated base. From the
base root run the following with Python 3.9+ and Git.

```powershell
python -I .agents/skills/harness-retro/scripts/sync_guard.py $consumer --plan .
```

The planner reads the base working tree and the consumer. A Git SHA in
`docs-harness/.base-revision` selects the changes since that commit,
including staged, unstaged and non-ignored new files. The consumer's
own Git revision is independent. A previous partial sync can leave older
differences outside this delta. Name those paths explicitly to inspect them.
A missing marker or one that includes
uncommitted work selects an inventory without a trusted ancestor.
Existing differing files then require review. A malformed or unavailable
revision needs a verified baseline.

- Use `--baseline REV` to select an agreed commit in the base.
- Add `--baseline-dir DIR` for phase 1 copies that override individual
  paths at that commit. Used alone, the directory is a full snapshot.
- Supply individual repository-relative paths with forward slashes or
  `--list FILE` (UTF-8, one path per line) to limit the scope. An empty
  list selects nothing. Without a list or paths the tool discovers them.
- Use `--json` for every path, reason and backup flag. It includes the
  consumer's protected filenames and hashes for `--before`. Keep it local.

| Result | Meaning |
| --- | --- |
| `copy` | The target is missing or matches its baseline. |
| `merge` | Git combined both edits in a disposable three-way preview. Preserve the consumer changes. |
| `skip` | Already current, only changed locally, protected, outside scope or in an uninstalled skill tree. |
| `conflict` | Inspect overlapping edits, missing history, removals, binary changes or diverging skill mirrors. Keep the local file. |

Text comparison ignores line-ending style and one final newline. Binary
comparison uses bytes. The planner excludes host installation files,
project records and private verification data. The active and completed
plan lists belong to the Consumer, including both README files.
The parent `docs-harness/plans/README.md` remains shared.
Keep the Consumer's own plan entries when resolving INDEX conflicts.
Exit 0 means no conflicts, 1 means review the listed conflicts,
and 2 means the plan is incomplete. Report the baseline, counts, backup
needs and conflicts. For a preview, leave both trees and the revision
marker untouched. Approval, backup and application are separate actions.

## Rehearse an upgrade

Use this path when the User asks to try an upgrade on a copy. Keep
reports, file lists and backups private and outside both repositories.

1. Record the installed revision, Git status and hashes of local changes
   and Harness files. Include ignored files, ticket evidence, settings and
   personal verification data. [Preview the delta](#preview-a-sync).
2. Copy the agreed files to a disposable folder. Check their hashes and
   avoid links back to the original. For a Harness-only trial, use an empty
   Git repository there so the checker sees untracked Harness files.
   Report omitted code, branch links and Git history as coverage gaps.
3. Compare the installed checker with the candidate on the same input.
   In the base repository run `python -I .agents/skills/harness-check/scripts/harness_check.py --root "$copy" --json`.
   Save this candidate baseline. Count ticket paths as well as findings.
4. Recreate the plan against the copy. Verify the same actions, save its
   JSON, and apply only the agreed files there. Try conflict resolutions
   separately. Keep local rules and the project folder tree. Check links
   to new sections, including those in files held for review.
5. Run the copied checker with `--quick --session --model <id>`, then a
   full check with `--json`. Compare findings by check, path and message
   with step 3. Inspect the skill mirrors and exercise relevant
   [ticket checks](../../../docs-harness/tickets/README.md#automated-ticket-checks).
   Include `--formal` for an installed Registry. Report exit 2 as incomplete.
6. Run `--before` with the copy's plan. It covers protected stores only.
   Compare all changes with the allowed paths and recheck the original
   hashes and Git state. Report old issues, new issues, unverified claims
   and unresolved choices separately. Leave the live marker untouched.

## Message rules

Both sessions apply these to every message.

- **Round**: one message from A and the reply from B. Open each message with its phase and
  round, for example `Discuss, round 2 of 5`.
- **Source**: give every number and every fact about a file, check or command its source: the
  command with its output line, `path:line`, a record ID, or the User's words with their
  date. Your own notes, memory and impressions are not a source: trace the figure to one,
  or mark it `unverified`. An `unverified` figure decides nothing until a source backs it.
- **Recheck**: check each fact in your own repository before you rely on it. Treat what the
  other session says about its repository as a claim with a source, not as a fact you
  verified.
- **Correction**: when you find an earlier claim of yours wrong, open your next message with
  the correction, its source, and every agreement that rested on it; the other session
  re-decides those agreements in its reply.
- **File**: write each message to `round-<N>-<A|B>.md` in the **loop folder**,
  `%TEMP%\retro-loop\<handoff date>\`, outside both repositories, which A names in its first
  message. Then send only a one-line pointer to the file and print the done marker of
  [HERDR-APP.md](../../../docs-harness/HERDR-APP.md) section 4, a fresh number each time. Read
  the other session's file, not its screen. Keep a message under 70 lines.

## Caps and escalation

| Phase | Cap |
| :--- | :--- |
| 2. Discuss | 5 rounds |
| 2 to 6 again after a failed test | 3 loops |
| Follow-ups for open items in one reply | 2, as HERDR-APP.md section 4 step 5 says |

**Escalate** to the User when a cap is reached, when the sessions still differ on an item
after two rounds on it, or when a step needs authority neither session holds. Escalation is
one question: each session's position in one line with its sources, and the options. Wait
for the answer; that phase's round count starts again after it.

## Phases

### 1. Start or reuse B

Ask the User once for the base repository path, B's model and effort, and whether a running
B terminal (`hc ls`) should be reused. Then run `git -C <base> rev-parse HEAD` and write
`Baseline: <sha>` into a new `Agreed scope` section of the handoff; phase 5 compares
against it. Start B with [HERDR-APP.md](../../../docs-harness/HERDR-APP.md) sections 2 and 5,
Harness context Load, a Claude worker; a start command the host may refuse follows
HERDR-APP.md section 3. Without the Herdr app or `hc`, the User relays each message file:
slower, same message rules.

The first message to B carries: the absolute handoff path; the loop folder path; B's role
(worker for A, starts no agent, follows `AGENTS.md` first); the message rules above;
read-only until a message that starts with APPLY. When B's `git status --short` lists
uncommitted changes, copy those base working files into `baseline/` in the loop folder, under
their repository paths: they are the baseline for those paths.

Done when you hold B's terminal address (or the User relays), B has answered the first
message with its marker, its `git rev-parse HEAD` and its `git status --short`, and the
`baseline/` copies exist for every uncommitted path it listed.

### 2. Discuss

A asks B to recheck each handoff candidate in the base repository and answer per candidate:
accept, modify or reject; why; the smallest change and its owner file in the base
repository; conflicts with a constraint or an earlier improvement record; merges and order.
Each round answers the other session's open points by number.

Done when both sessions state the same **agreed scope**, a numbered list where each item
names its change, owner file, order and proof, and A has written it, with B's confirming
round, under the baseline in the `Agreed scope` section.

### 3. Inform

A sends the User the agreed scope in one message and goes on: the step 6 yes covers local
drafts. An item that edits a User-owned file waits for the User's answer.

Done when the User has that message and A has sent B a message that starts with APPLY and
lists the items.

### 4. Apply in the base repository

B applies each approved item through `improve-harness`, one record per item, and leaves
every change unstaged and uncommitted.

Done when B reports per item: changed paths, record ID, `harness_check.py --record` RESULT,
the full check RESULT, the proof that ran and the proof not attempted; and once, the
baseline and whether base HEAD moved since it.

### 5. Sync to the consumer

A writes the consumer repository; B gives its changed paths. The **baseline** is the
revision in the `Agreed scope` section, or the phase 1 copy in `baseline/` for a path that
was uncommitted then. Exclude each skill's `evals/` folder and the base-only
paths listed under `index-links` in the [checklist](../harness-check/references/manual-checks.md).

**Protect project data first**, even on initial installation or a deletion.
[Preview the sync](#preview-a-sync) for B's agreed paths only. Use the
phase 1 SHA in `$baseline` and the saved files for paths dirty at that
time. Reconcile missing copies and any base HEAD movement with B first.
Save the JSON outside both repositories.

```powershell
$guard = Join-Path $base '.agents/skills/harness-retro/scripts/sync_guard.py'
$before = Join-Path $loopFolder 'before-sync.json'
$list = Join-Path $loopFolder 'proposed-paths.txt'
Set-Content -LiteralPath $list -Value $paths -Encoding utf8
$options = @('--plan', $base, '--baseline', $baseline, '--list', $list, '--json')
$saved = Join-Path $loopFolder 'baseline'
if (Test-Path -LiteralPath $saved) { $options += @('--baseline-dir', $saved) }
python -I $guard $consumer @options | Set-Content -LiteralPath $before -Encoding utf8
```

Check `$LASTEXITCODE` and inspect the plan. On exit 2, correct the inputs
before relying on it. On exit 1, hold the conflicting files for a decision
and continue independent agreed work with a scoped plan. Keep the original
protected snapshot for the final comparison.
Report `skip` paths as preserved. Never mirror a whole directory.
Preserve both `docs-harness/plans/active/` and `docs-harness/plans/completed/`
in full. The guard includes their contents in the protected snapshot.
For a new installation prepare missing local list READMEs with links
to the Consumer INDEX and parent guide before the sync snapshot.
Leave Base plan entries out. Under `docs-harness/formal-verification/` and
[`docs-harness/runtime-verification/`](../../../docs-harness/runtime-verification/README.md),
sync only each shared `README.md`. Use a guard that covers both stores.
In `docs-harness/business-verification/` the guide's area list, `decisions.md`,
`drift-log.md` and every area folder belong to the Consumer. When `decisions.md` is
absent, create it from the Base copy without its rows. The Base no longer has
`docs-harness/domain/`: keep a Consumer's folder, and ask the User what to do with it.
Protect `local/` including its hidden ignore
rule, any older data beside the guide and the former root store
`formal-verification/`. Leave missing files absent. Never remove ignored
data while cleaning or replacing Harness files. Initialization and
[migration](../../../docs-harness/formal-verification/README.md#consumer-setup)
are separate project changes. If Python is unavailable, restrict review
to AGENTS.md, Harness documents and installed skills with the same
exclusions and compare protected files by path and bytes before and after.

Recheck the plan if any input changes. Before editing an existing untracked
consumer file, back it up with the base copy of `improve-harness`'s
`backup_host_files.py`. For `copy`, use the base working file. For `merge`,
apply only the agreed delta from the saved file or baseline revision and
inspect the result against the local edits. If a hunk no longer fits,
preserve the file and ask the User.

Keep each skill folder byte-identical in every skill tree the consumer has.
After resolving all in-scope paths, run
`python -I $guard $consumer --before $before` before advancing the
revision. This compares protected data only. Exit 1 lists changes to
protected files. Exit 2 means the check
could not run. On either result, preserve local edits, investigate and
repeat the check before marking this sync complete. Then write the
base revision to the consumer's `docs-harness/.base-revision`: `git -C <base> rev-parse
HEAD`, followed by `plus uncommitted <record IDs>` when B's changes are not committed.

Done when every path is listed as copied, patched, skipped or asked, protected
bytes match, the backup folder is named, `.base-revision` is written, and
the consumer's `harness-check` `skill-mirror` row is `ok`.

### 6. Test in the consumer

A runs `harness-check` as its SKILL.md step 1 says, and the proof each record's Validation
names, then reports to B per record: the RESULT line, each row that changed, each proof with
its result, and the proof not attempted, all with sources.
For an installed consumer registry include `--formal`. Report files
exposed to Git and changed runner fingerprints. Keep personal data local.

Done when B has added the consumer result to each record and both sessions state, per
record, whether its objective holds in the consumer.

### 7. Loop or close

A failed proof or a new gap sends only those items back to phase 2, within the cap. When
both sessions agree, A reports to the User per repository: changed paths, records, checks,
proof not attempted and open questions, and, as open, every record still `active` with the
replay it names. The User then keeps, changes or drops each item; commit or push a
repository only when the User asks for that repository. Leave B's terminal running for the
User (HERDR-APP.md section 6).

Done when the User has that report and has decided each item.
