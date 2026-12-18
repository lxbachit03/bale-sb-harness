---
name: bale-review
description: Diagnose incorrect BaleSBH routing or disputed local results using synthetic regression cases.
---

Read docs-harness/evaluation/README.md. Reproduce the smallest failing request without names, notes, IDs or amounts from the user. Identify the expected target and ordered aliases before changing code. Add the synthetic request to tests/routes.tsv or a focused unittest for execution errors. Confirm the failure. Fix the responsible rule, run the affected test and the full checks. Log the cause and proof in docs-harness/PROGRESS.md. Never publish, change policy or schedule a job during review.
