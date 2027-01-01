# Files for a ticket's verification

Keep the rule list, the User's choice and the results in the ticket, so another
session can continue from them. Write prose in the User's language.

## Where and when

```text
<ticket folder>/docs/formal-verification/
├── README.md            with business-rules.md
├── business-rules.md    before asking the User
├── models/              with the first model
│   ├── README.md
│   └── R<rule number>_<ShortName>.tla, .cfg, .py, .lean or .v
└── results.md           after the first run
```

Create each file when it has content; leave out empty stubs and empty folders. The
call to this skill for a ticket covers these files, their rows in the ticket's
`docs/README.md` manifest and their folders in the INDEX folder tree. Give each
folder and each file its own manifest row; in the tree, add the ticket's own folder
too when it is absent. The ticket's other files stay as they are: a missing
`ticket.md`, `ticket-DoD.md` or `decision/` is a gap to report.

- **Pasted text, a link or a document outside `docs-harness/tickets/`:** answer in
  the reply only, and offer intake if the User wants the files.
- **`docs/README.md` is missing:** create it from the
  [manifest template](../../../../docs-harness/templates/ticket-docs-README.md), with
  `TBD` for an unknown owner.
- **`business-rules.md` exists:** read it first. Keep the rule numbers and earlier
  answers, add new rules at the end and mark a dropped rule as withdrawn. When a
  choice is already recorded, continue with those numbers instead of asking again.

## business-rules.md

Use these sections in this order:

1. **Header.** Status (waiting for the User, or chosen on a date), the ticket link,
   what was read with its revision, and what was not read.
2. **Rules.** The table of step 3, plus the rules that tests or review can settle.
3. **Outside factors.** The table of step 4 with letters A, B, C as IDs, and the
   groups with no relevant factor.
4. **Questions.** At most three, with the rule number and your suggestion. Reuse the
   ID of a question that `prd-research` or `ticket-DoD.md` already holds.
5. **The User's choice.** Your recommended numbers, then the date, the chosen
   numbers, corrections and answers. Leave it marked as waiting until the User
   replies, and copy the reply in their words.

## results.md

One row for each rule, chosen or not:

| # | Result | Method | Range tried | Planted fault caught | Still open |
| --- | --- | --- | --- | --- | --- |

Use one of four results: holds within the range, violated, inconclusive or not
checked. **Holds** needs a run, its range and a planted fault that the check caught.
When the feature is not built yet, the result is about a design: give the design that
copies the present code and the proposed design one row each, and name the design in
the row. Save the `.cfg` of each planted fault beside the model, so the reader can run
it again.
Below the table give each checked rule its command with the exit code, the failing
sequence in business words, the outside factors that were modeled or assumed, and
the comparison with the real code. With a `ticket.md`, summarize the results under
its Validation section when the work includes solving the ticket.

## README.md files

A few lines each: what the folder holds, and a link to the `docs/README.md`
manifest, which lists every file with its source and status.

The base repository holds an example with sample rules, in `01-sample-ticket` under
`docs-harness/tickets/active/`.
