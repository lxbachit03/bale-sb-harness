# Outside code reviewers

For [cross-review](../.agents/skills/cross-review/SKILL.md), apply
[task authority](harness-constraints/0822-user-authority-operation-gate.md)
before sharing a packet. Keep private Vault data out of the packet and
the reviewer's accessible workspace.

## Model choice

BaleSBH has no preselected reviewer. Use the requested model or ask which
model to use. Check availability with `agy models` for Antigravity.

## Launch method

- [x] [Background command](#background-command) for an authorized Antigravity reviewer.

If the selected provider or CLI options are unavailable, report the gap.
Do not substitute another provider.

### Background command

1. Reviewer prompt, with the packet's absolute path:

   ```text
   You are a read-only code reviewer called by another agent. Use only your file-reading tool, and edit nothing. Read <packet path> and follow it. Reply with only the review, in the packet's output format.
   ```

2. Start each reviewer as a background command, from an isolated review root
   containing only the authorized files. Preserve repository-relative paths.
   Write output to `<packet folder>/review-<model>.json`:

   ```text
   agy -p "<reviewer prompt>" --model <model> --mode plan --print-timeout 900s --output-format json --add-dir "<packet folder>"
   ```

3. When it ends, read the JSON object. `response` is the review, and `conversation_id` is
   used for the cross-critique. The run failed if `status` is not `SUCCESS`, `response` is
   empty, `denied_actions` is present, or the command timed out.
4. Cross-critique follow-up: the same command as a background command, with
   `--conversation <conversation_id>`, output to `<packet folder>/critique-<model>.json`,
   and this prompt:

   ```text
   Read <packet folder>/critique-request-<model>.md and follow it, with the same limits as before: file-reading tool only, no shell, edit nothing. Reply with only the critique.
   ```

   Read `response` and judge failure as in step 3.

[Harness index](INDEX.md)
