---
name: formal-verification
description: Choose verification for code, Agent decisions and Harness rules. Check registered evidence or combine TLA+, Z3, Lean and Rocq with observed behavior.
---

# Formal Verification

## Guide the user

For `$formal-verification` alone, ask only this question in the user's
language. Use the host's question tool when available, otherwise ask in chat.

> Bạn muốn kiểm chứng điều gì?
>
> 1. Kiểm tra một quyết định hoặc tìm quy tắc mâu thuẫn.
> 2. Tìm lỗi trong một quy trình hoặc chuỗi sự kiện.
> 3. Chứng minh hoặc bác bỏ một tính chất.
> 4. Kiểm tra thuật toán có đúng với đặc tả hay không.
> 5. Đối chiếu các mô hình với nhau hoặc với hành vi thực tế.
> 6. Kiểm chứng các thay đổi trong repo.
> 7. Để Agent chọn phương pháp từ mô tả của tôi.

Wait for the answer. Accept numbers, combined choices and free text.
Ask one missing decision at a time. Reuse the request, prior answers and
available sources. A rule ID, workflow name, file or short example can
suffice. With a complete request, skip the menu.

- **Missing target.** Offer numbered examples that fit the choice, such
  as #009 and #058, a worker regrant or a ticket transition. For 7, ask
  what could go wrong if the user has not described it yet.
- **Changes (6).** Inspect the named diff or revision. For current local
  changes include staged, unstaged and relevant untracked files. Map
  changed rules, transitions and algorithms to affected claims. If the
  range is unclear or empty, ask which change to check.
- **Ambiguous claim.** Propose a concrete failure and the expected result
  from the source. Ask only if competing interpretations change the verdict.
  For a comparison, reuse supplied observations. If necessary, offer
  existing logs or an authorized trial on disposable data.

## Decide the scope

For a complete request, start from the expected observable result.
Use the same decision for direct coding, tickets and Harness changes.

1. **Advice, status or intake.** Give the recommendation, inspect the
   requested status or record the source, then stop. Keep reviews
   read-only. A request for verification can include local checks.
2. **Routine work.** For a local change with clear examples and no
   affected formal claim or registered input, use ordinary project
   checks. Skip solver setup, the menu and extra paperwork. A CRUD
   change can still affect a rule such as uniqueness under retries.
3. **Relevant change.** Name the rule that could break, its source and
   an observation that would contradict it. Check the local catalog for
   affected inputs and prerequisites. For an edit to a rule, transition,
   algorithm or registered input, save the [working-tree baseline](../../../docs-harness/formal-verification/README.md#compare-an-improvement)
   before editing. Compare it with the final inputs and inspect the
   diff for unregistered behavior.
4. **Choose the proof.** Honor requested methods and required acceptance
   checks. For other claims add a method only for a specific gap, such
   as combinations beyond the examples or competing event orders.
   Stop when the required claims have adequate evidence. Optional checks
   and unrelated drift do not add acceptance criteria.

## Check existing evidence

For a registry or freshness request, changes to modeled behavior, or
before relying on earlier results, consult the [registry](../../../docs-harness/formal-verification/README.md).
Run `python -I scripts/registry.py` from this skill, optionally with
`--model ID`. This checks the working tree. Match the requested revision
and claim before using a result. Check unregistered changes separately.

Check the reported registry directory. Consumer data belongs in
`docs-harness/formal-verification/local/`. Keep the former root store
intact. For authorized setup or migration follow
[consumer setup](../../../docs-harness/formal-verification/README.md#consumer-setup).
On missing or empty data report the coverage gap. Continue independent
checks. A new claim can use a scoped model in scratch. When a required
proof is unavailable, leave that claim open and name the next check.
Check `formal-git` in `harness-check --formal` for exposed personal files.
Other checkouts need their own data or a verified private backup.

For a Harness improvement or authorized ticket solution, reuse its
[before/after comparison](../../../docs-harness/formal-verification/README.md#compare-an-improvement)
if it covers the current files. Check the affected claims and prerequisites
against the requested outcome. Keep unrelated stale rows separate.
Return evidence to the existing improvement record, the ticket's
[Validation section](../../../docs-harness/tickets/README.md#formal-evidence-when-solving)
or the direct coding reply. Retain models and results in a project
registry only when recording them is in scope.

When asked to save or update evidence, follow
[capture and review](../../../docs-harness/formal-verification/README.md#register-or-reverify-a-check)
**before running** the verifier. Check the registered claim and prerequisites,
capture the reviewed command, then inspect its output and preview the
verdict. Use `--write` only for the authorized check. Report affected
dependents. Never copy hashes from a status report into evidence.

For a [Harness status report](../../../docs-harness/formal-verification/README.md#harness-status),
reuse the formal rows. Identify the check to rerun and its prerequisites.
Leave verification and repairs for a request that includes them.

For a status request, report the affected checks, reasons and next steps
and stop. For verification, rerun the affected procedures in dependency
order. A matching fingerprint only applies to the recorded verdict.
Do not refresh evidence as a side effect of checking it.

## Select by evidence

Honor explicit methods and limits. Choose the smallest set that answers
the request. Explain the choice briefly. For usage, recommendations or
planning alone, answer and stop before running checks.

| Question | Procedure to follow | Evidence |
| --- | --- | --- |
| Can a decision, bound or calculation violate a rule for some input? | [Z3 constraints](../z3-constraints/SKILL.md) | A witness or an exclusion under the encoded rules. Use project arithmetic for numbers and the permission model for modeled grants. |
| Can a sequence reach a bad state, block valid work or miss progress? | [TLA+ workflows](../tla-workflows/SKILL.md) | TLC trace or bounded search with explicit properties and scheduling assumptions |
| Does a claim hold for all inputs or arbitrary finite histories? | [Lean proofs](../lean-proofs/SKILL.md) | Checked theorem or refutation with its hypotheses and axioms |
| Does an executable algorithm satisfy an independent specification? | [Rocq proofs](../rocq-proofs/SKILL.md) | Checked implications, with extraction and replay when needed |

For proofs, prefer the project's existing Lean or Coq/Rocq development.
For shared work give each participant the same revision, claim, units
and expected result. Compare effects at the receiver. A worker order
alone cannot establish that an operation completed.

## Run and report

For multiple methods, model comparison, runtime replay or the Permission
Epoch pilot, follow [coordination](references/coordination.md). Read only the selected
specialists' instructions and required guides. Pass each the complete
claim, inputs, scope and earlier answers. Continue at its working steps
without repeating its opening menu. Resolve its tools relative to that
skill. Run the selected checks when verification was requested.

Stay within [task authority](../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md).
A menu choice gives no permission to edit policy, dispatch workers, issue
real grants or install dependencies. When a solver, TLC, Lean or Rocq is missing, offer the
[install guide](setup/README.md) and wait for the User's yes.

For implementation claims, replay a meaningful witness, boundary or
trace on the actual code under the same assumptions. Report the first
difference. Separate the recorded verdict and its freshness, the new
model result and the observed behavior. A theorem about a reference
function alone leaves correspondence with production code open.

Report in the user's language. Give the method, evidence and bounds.
Interpret the result against the claim.
For example, a conflict-free rule set can still leave an action uncovered.
Distinguish a counterexample from a failed tool. For an unresolved claim
name the smallest check or input needed.
