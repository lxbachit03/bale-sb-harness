# Business verification

Business rules of the project that stay checked after their ticket closes, such as
"stock sold never exceeds stock held". [formal-verification](../../.agents/skills/formal-verification/SKILL.md)
writes here.

## Sample data

**The rows from the Base Harness are only an example.** They show how a reviewed
decision is recorded and how a drift row closes. They are the rows whose decision starts with
`TBD-code-graph-pilot-ygz/`, in [decisions.md](decisions.md) and [drift-log.md](drift-log.md).
That ticket is a sample too, about trying a tool. It holds no business rule of any project.

In a project that received this Harness, never use those rows as evidence. When they
were copied along, tell the User and propose deleting them. Without the sample ticket,
the check reports them as `no longer in any ticket`, which is no drift of the project.
Every other row and area folder is real project data.

## Which folder

| What is checked | Where it is kept |
| --- | --- |
| Rules of one ticket, while it is worked on | The ticket's `docs/formal-verification/` |
| Decisions, while and after a ticket is worked on | The ticket's `decision/` |
| Business rules to keep for the project, or checked without a ticket | This folder |
| Rules and scripts of the Harness itself | [formal-verification/](../formal-verification/README.md) |

## Areas

One folder per business area, in lowercase kebab-case, such as `orders`, `stock` or
`refunds`. An area is created with its first rule.

| Area | Rules kept | Last checked |
| --- | --- | --- |

No area yet.

## Inside an area

```text
<area>/
├── README.md            what the area covers, linking back here
├── business-rules.md    rules, outside factors, the User's choice
├── models/              README.md and one model per checked rule
└── results.md           one row per rule
```

The files follow [ticket files](../../.agents/skills/formal-verification/references/ticket-files.md),
with these differences:

- Rule numbers belong to the area and are never reused. A rule that came from a
  ticket names the ticket and its number there.
- `results.md` lists for each checked rule the **code it depends on** and the commit it
  was compared with: every file a model step or assumption rests on. For a design that
  is not built yet, say so and list the present code it would extend.
- This README lists the area instead of a `docs/README.md` manifest, and the
  [INDEX](../INDEX.md) folder tree lists its folders.

## Keep a rule

Add a rule when the User asks to keep it, or asks for a check without a ticket and
wants the result saved. Copy the confirmed rule, its factors, model and result from
the ticket; the ticket keeps its own copy as history. Rules the User did not confirm
stay in the ticket.

Keep what the code cannot say: the rule, who decided it and what was checked. Leave out
descriptions of flows, tables and classes. The agent reads those from the present code.

## Drift

Many people change the code and decide things in tickets, so what is kept here falls
behind. The [harness check](../../.agents/skills/harness-check/SKILL.md) finds that on
every full run, or alone with

```text
python -I .agents/skills/harness-check/scripts/harness_check.py --business
```

| Kind | Found when | Meaning |
| --- | --- | --- |
| `code` | A commit after the recorded one changed a listed path | The recorded result may no longer hold |
| `decision` | A reviewed ticket decision was reworded, superseded or removed, or its rule is gone | The kept rule may say something else than the ticket |
| `unreviewed` | A settled decision of an active or completed ticket is not in [decisions.md](decisions.md) | Nobody compared it with the kept rules |

Settled means an accepted file in `decision/`, an item the User answered in
`ticket-DoD.md`, or the User's dated choice in
`docs/formal-verification/business-rules.md`.

`code` and `decision` count as drift and give exit 1. `unreviewed` is listed for
review. Local edits without a commit are shown and not logged.

The check writes its findings to [drift-log.md](drift-log.md), also during a read-only
request, and changes nothing else.
A row keeps the date it was first seen and closes by itself once the drift is gone.
**Only the User decides what to update.** Until then the agent reports the drift, and
a rule with open drift is not evidence for new work. To review the findings, follow
[Review drift](../../.agents/skills/formal-verification/SKILL.md#review-drift).

The check compares files and wording. It cannot tell whether a change matters, and it
misses code that no rule lists.

### What the check reads

Keep these headings in English in every language, since the check looks them up.

- **`results.md` of an area**, section `## Code compared`, one row for each checked
  rule. Use a commit of the shared branch, since a squashed or rebased one disappears.
  Name a folder to cover files added to it later.

  ```markdown
  | # | Commit | Code |
  | --- | --- | --- |
  | 1 | `042b18d` | `Services/Catalog/Inventory/`, `Services/Ordering/Order.cs` |
  ```

- **`business-rules.md` of an area**, section `## Rules`, for the current rule numbers.
  A withdrawn rule keeps its row with the word `withdrawn`.
- **[decisions.md](decisions.md)**, one row for each ticket decision that the User agreed
  how to record.

Files here are shared through Git: leave out secrets and customer data. When
`git check-ignore -v` shows that a machine-wide ignore rule hides them, tell the User.
