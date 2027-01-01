---
name: rocq-proofs
description: Prove or refute claims in Rocq (Coq), check algorithms against specifications, audit or repair proofs, extract OCaml, compare executions, or migrate Coq sources.
---

# Rocq Proofs

## Guide the user

For `$rocq-proofs` alone, ask only this opening question in the user's
language. Use the host's question tool if available. Otherwise ask in chat.

> Bạn muốn làm gì?
>
> 1. Chứng minh tính đúng đắn của một thuật toán.
> 2. Chứng minh thuật toán tương đương với đặc tả.
> 3. Tìm phản ví dụ cho một mệnh đề.
> 4. Kiểm tra hoặc sửa một chứng minh Coq/Rocq.
> 5. Trích xuất chương trình OCaml từ mô hình đã chứng minh.
> 6. Đối chiếu mô hình với hành vi thực tế.
> 7. Chuyển dự án Coq cũ sang Rocq.

Wait for the answer. Accept numbers, combined choices and short phrases.
Ask one missing decision at a time. If the target is unclear, offer
numbered examples from the project, such as preserving other orders or
submitting two orders in either order. A short name is enough. Read its
source and propose the details. Reuse earlier answers and decide routine
tool settings and scratch paths yourself. Act directly on complete requests.
Answer usage questions without starting a run.

## Follow the selected path

Read the [verification guide](references/proving.md) before running tools.
Resolve paths relative to this skill.

- **Algorithm.** Identify the inputs, permitted state changes and invariant.
  Prove a positive case and account for refusals.
- **Equivalence.** State an independent predicate. Prove soundness and
  completeness under explicit premises. Check the observable result too.
- **Counterexample.** Negate the exact claim. For a universal claim give
  a checked input that satisfies the premises and violates the conclusion.
- **Audit or repair.** Establish the expected theorem names and statements
  first. Keep reviews read-only. Before a repair [save the statements](references/proving.md#keep-the-claim-fixed-during-a-repair),
  then rerun every affected assumption check against that file.
- **Extraction.** Identify the functions and their correctness theorems.
  Audit them before exporting and exercise the compiled result.
- **Comparison.** Use supplied observations. If the evidence is unspecified,
  offer existing logs or an authorized trial on disposable data. Compare
  each decision and resulting state. A menu selection grants no delegation.
- **Migration.** Establish the existing and target versions. Inventory
  imports and dependencies before proposing or applying changes.

Report what was proved, refuted or left open. Include assumptions, the
toolchain and reproducible evidence. Report extraction, compilation and
runtime agreement separately. A proof applies to its stated model.
