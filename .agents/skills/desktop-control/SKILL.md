---
name: desktop-control
description: "Drive a web page or a Windows app through its UI with the tool docs-harness/DESKTOP-CONTROL.md names for this host, verify the result and report it."
disable-model-invocation: true
---

The User calls this with a UI task: what to do, in which app or page. The tools
and their steps live in [`docs-harness/DESKTOP-CONTROL.md`](../../../docs-harness/DESKTOP-CONTROL.md);
this skill runs that file's route for one task.

## Steps

1. **Fix the task.** Done when you know the target (app window or page), the
   actions, and the result the User wants back. With no task given, ask for it.

2. **Pick the route.** Read DESKTOP-CONTROL.md. Name your host and the target
   kind (web page or Windows app), and run its Code Mode check when the host is
   Claude. Done when one table cell gives your tool.
   - When that cell says to stop (a Windows app outside terminal `claude` with
     Code Mode), tell the User and give the line to rerun there:
     `/desktop-control <the task>`. End the skill.

3. **Run it.** Follow the route's steps in DESKTOP-CONTROL.md, or the skill it
   points to for that cell. Done when every action ran and you observed the
   result in the UI itself (a fresh snapshot or page read), not from the
   action's own reply.
   - A refusal ends this step: keep its command and error for the report.

4. **Clean up.** On Codex, keep the requested visible agent-desktop result
   open. Close temporary windows and sessions this run opened. Verify the
   remaining windows against the requested result.

5. **Report.** In a few lines: the result as observed, the tool and route used,
   each refusal or failed action, and anything left open.
