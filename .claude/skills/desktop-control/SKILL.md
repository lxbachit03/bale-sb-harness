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

2. **Pick the route.** Read DESKTOP-CONTROL.md. Name your host and identify
   the target of each step. Run the Code Mode check on Claude. On Codex,
   apply [Codex on Windows](../../../docs-harness/DESKTOP-CONTROL.md#codex-on-windows)
   to distinguish page content from native controls. For mixed tasks, verify
   each result before switching tools. Continue when the next step has a route.
   - When that cell says to stop (a Windows app outside terminal `claude` with
     Code Mode), tell the User and give the line to rerun there:
     `/desktop-control <the task>`. End the skill.

3. **Run it.** Follow the route's steps in DESKTOP-CONTROL.md, or the skill it
   points to for that cell. For agent-desktop, follow
   [targeted reads](../../../docs-harness/DESKTOP-CONTROL.md#targeted-reads-with-agent-desktop).
   Done when every action ran and a fresh `find`, snapshot or page read
   independently confirms the requested result in the UI.
   - A refusal ends this step: keep its command and error for the report.

4. **Clean up.** Keep requested visible results open. Close only temporary
   windows, tabs and sessions created for this task. Verify the remaining
   windows or tabs against the request.

5. **Report.** In a few lines: the result as observed, the tools and routes used,
   each refusal or failed action, and anything left open.
