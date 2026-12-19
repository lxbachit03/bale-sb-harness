# Coordinate workers by permission epoch

An epoch identifies one grant for a task, action and target. A regrant or
scope change starts a new epoch. A follow-up question preserves the current
grant unless the user changes it. A new epoch always requires a new order.

Use the existing authority source and receiver when available. For cooperative
local work, [epoch.py](../scripts/epoch.py) provides a coordinator-owned
SQLite ledger. Its only atomic effect is accepting a result reference.
It does not authenticate callers or control shell commands, files or services.
Keep worker access limited to the assigned work. Use the receiver's own
identity and authorization checks for external effects.

## 1. Bind the task

Identify who authorized the task, allowed action, exact target, worker and
completion condition. Check the project's authority and delegation rules.
A ledger entry records existing permission. It cannot create permission.

Use a private task directory outside the checkout for the ledger. Use separate
ledgers for independent scopes. Keep the same path and task ID across turns.
The coordinator runs the commands below from the skill directory. Substitute
the actual values for uppercase arguments. Use stable identifiers without
secrets.

```text
python -I scripts/epoch.py DB TASK init
python -I scripts/epoch.py DB TASK grant ACTION TARGET
python -I scripts/epoch.py DB TASK issue WORKER
```

Use `init` once. Each `grant` replaces the previous grant, even if the scope
matches. On resume read `status` before making any changes. Dispatch only
after the returned order matches the authorized scope.

In `epoch.py`, a worker can have one unanswered order per epoch. After a
regrant, you can issue B for authorized work without waiting for A.
Keep A for audit. A late submission of A cannot consume B. While B is
pending, a second issue for that worker returns `already_issued`. Once B
has a result, a new assignment needs its own order ID.

## 2. Dispatch and check

Send the worker the immutable order fields, deliverable and return channel.
For example, ask the worker to prepare a patch and return its digest with
the task ID, worker ID, order ID, epoch, action and target. Give it only the
authority needed for preparation. A worker keeps its role and returns the
original order unchanged.

```text
python -I scripts/epoch.py DB TASK check WORKER ORDER_ID EPOCH ACTION TARGET
```

A successful check is a snapshot. Require the original fields again at
acceptance. For work that outlives the current turn, communicate revocation
promptly and stop affected work where the host permits. Confirm the receiver
recorded the revocation. Identify any effects already in flight.

## 3. Handle changes and results

| Event | Coordinator action |
| --- | --- |
| Permission withdrawn | Record `revoke` immediately. Discard pending authority and retain the old IDs for audit. |
| Same permission granted again or target changed | Record the new authorized scope with `grant`. Issue a fresh order. Never retag or resubmit the old result as new work. |
| Result arrives | Match the worker and original order to the reply and verify its deliverable. Use `submit` to record a non-sensitive reference or digest. |
| Task ends | Record `close`. This is terminal. Preserve the final status for recovery. |

```text
python -I scripts/epoch.py DB TASK revoke
python -I scripts/epoch.py DB TASK submit WORKER ORDER_ID EPOCH ACTION TARGET RESULT_REF
python -I scripts/epoch.py DB TASK close
python -I scripts/epoch.py DB TASK status
```

These are alternatives. Use only the command corresponding to the actual
event. `submit` rechecks the grant and order inside the write transaction.
Exit 0 means the named operation succeeded. Exit 1 means denied. Stop using
the rejected order. Exit 2 means error. After an interruption or an ambiguous
result inspect `status` and the actual target before deciding whether any
work remains. A non-null result marks an accepted order.

If applying a result elsewhere, the destination must check the current
authority and epoch when committing that effect. A local receipt cannot
authorize a later write. If the destination cannot enforce this, retain the
draft and report the unprotected step. For real changes use the project's
normal authorization process.

Finish with each order's outcome, observed effects and unresolved work.
Distinguish an accepted reference from a verified change at the destination.
