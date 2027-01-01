---
name: lean-proofs
description: Prove an algorithm or constraint in Lean 4, refute a claim with a checked counterexample, audit or repair a proof, or compare a Lean model with actual behavior.
---

# Lean Proofs

## Guide the user

For `$lean-proofs` alone, ask just this opening question in the user's
language. Use the host's question tool when available, otherwise ask in chat.

> Bạn muốn làm gì?
>
> 1. Chứng minh tính đúng đắn của một thuật toán.
> 2. Chứng minh một quy tắc hoặc ràng buộc.
> 3. Tìm phản ví dụ cho một mệnh đề.
> 4. Kiểm tra hoặc sửa một chứng minh Lean có sẵn.
> 5. Đối chiếu mô hình Lean với hành vi thực tế.

Wait for the answer. Accept numbers, short phrases and combined choices.
Ask one decision at a time. For an unspecified target, offer numbered
project examples such as an old worker order after regrant or a duplicate
submission. A short name is enough. Read its source and propose the claim.
Ask only about an unresolved choice that changes the claim, evidence or
authority. Reuse known answers and choose routine tool settings yourself.
Proceed directly on a complete request. Answer usage questions without a run.

## Work on the claim

Read the [proof and verification guide](references/proving.md) before
checking a claim. Resolve paths relative to this skill.

- **Algorithm.** Model the inputs, transitions and result. State what
  must hold for all inputs and show a reachable successful case.
- **Rule.** Cite its owner. Separate the intended property from the
  implementation being checked. Record exceptions and assumptions.
- **Counterexample.** Check the negated claim in Lean. For a universal
  claim show concrete inputs meeting the premises and violating the result.
- **Audit or repair.** Identify the exact declarations and expected types.
  Keep a review read-only. Before a repair [save the statements](references/proving.md#keep-the-claim-fixed-during-a-repair),
  then rerun the affected proofs and axiom checks against that file.
- **Comparison.** Reuse supplied observations. When the evidence is open,
  offer existing logs or an authorized disposable trial. Match inputs,
  decisions and resulting state. A choice alone grants no worker dispatch.

Report the statement in the user's language, evidence, assumptions and
remaining gaps. Distinguish a proved model property, a checked refutation
and an unresolved claim. Report runtime observations separately.
