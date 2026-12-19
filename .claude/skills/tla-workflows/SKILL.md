---
name: tla-workflows
description: Check workflows with TLA+ and TLC, coordinate worker orders with Permission Epoch, or compare a model with worker activity.
---

# TLA+ workflows

Choose the path that matches the request. Resolve files relative to this skill.

## Guide the user

For `$tla-workflows` alone, ask just the opening question. Translate it into
the user's language. Offer the same choices when the goal is unclear.

> Bạn muốn làm gì?
>
> 1. Kiểm chứng một quy trình bằng TLA+.
> 2. Điều phối Worker bằng Permission Epoch.
> 3. Đối chiếu mô hình TLA+ với hoạt động của Worker.

Ask one short question at a time in the user's language. Use the host's
question tool when available, otherwise ask in chat. Make each choice
answerable by number. Offer relevant project examples, such as a ticket
lifecycle or a worker regrant. Accept combined choices. For a custom task,
ask only for its name or a short phrase, then propose the details yourself.
Wait for the answer before acting on it.

Reuse the request, earlier answers and project rules. Resolve routine details
yourself, including tool settings and disposable paths for simulated work.
Ask only about missing decisions that change the work, verdict or authority.
Proceed once those are clear. Handle follow-ups such as revocation directly.
Answer usage questions without starting a run.

## Follow the selected path

- **Verify a workflow.** Use [model checking](references/model-checking.md)
  for designs, existing specifications or counterexamples. Identify the workflow
  by name. Read its rules and suggest what must never happen or must eventually
  happen. Resolve ambiguous outcomes with a concrete scenario. Map each
  requirement to a property and report the checked bounds.
- **Coordinate workers.** Use [worker orders](references/worker-orders.md)
  to issue, check, revoke or accept an assignment. If the task is unclear,
  offer concrete assignments, such as a read-only review of ticket rules.
  Fill gaps with a proposal covering the target, worker count, division of
  work, allowed actions and deliverable. A menu choice alone does not
  authorize dispatch.
  After a regrant, issue a new order even for the same action and target.
  This path uses Python and SQLite alone.
- **Compare both.** Use both guides for one shared scenario. Once the scenario
  is known, ask which evidence to use if unspecified. Offer existing logs or
  a new authorized trial. Only the trial needs new orders.
  Replay the same sequence of grants, orders and attempts.
  Match observations to model transitions by task, worker, action, target and
  epoch. Check the actual effect at the receiver. Report the first divergence
  or identify the missing observation. Separate model results from live outcomes.

For design reviews and explanations, leave live permissions unchanged.
Delegation and changes to real targets require authority for that work.
