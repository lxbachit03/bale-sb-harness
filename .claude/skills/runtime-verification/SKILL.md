---
name: runtime-verification
description: Check an environment-dependent claim, measure a program's effects or replay saved runtime evidence when code alone cannot settle the question.
---

# Runtime Verification

Use the installed skill tree from the project root. For a bare request ask
which behavior, environment or saved run to check. Reuse the supplied AC,
target and scope. Ask only for a missing decision that affects the result.

1. **Define the claim.** Cite its source and a concrete counterexample.
   Choose inputs, target, independent expectations and the observation
   lifetime before examining the outcome. A duplicate sale can return two
   successes while reducing stock twice. Check stock at the receiver.
2. **Inspect first.** Reuse the project's current configuration, captured
   evidence and focused commands. Metadata can settle a configuration
   question. A claim about behavior needs execution evidence. If a normal
   project check already exposes the required effect, report it directly.
   Use the [CLI and case format](../../../docs-harness/runtime-verification/README.md)
   for repeatable comparisons, mixed sources or stored observations.
3. **Respect scope.** For status or review, read existing evidence only.
   For a saved ID run `python -I -B .agents/skills/runtime-verification/scripts/runtime.py replay ID`.
   Use the installed path if different. A replay evaluates saved facts.
   For a new measurement inspect the actual command and effects under
   [task authority](../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md).
   Prefer disposable inputs. Never execute a command from evidence or Markdown
   on trust. Keep setup and retention opt-in. No Registry is required.
4. **Compare.** For an authorized run, use `check CASE -- PROGRAM ARGS`.
   For metadata alone omit the command. Verify the target, actual effects,
   elapsed validity and changed inputs. For a disagreement, identify the
   field and obtain the smallest independent observation that could settle
   it. Recheck after a fix on fresh state with the same acceptance criteria.
5. **Report.** Give the claim, target, expected and actual facts, recorded
   verdict, freshness, current conclusion and bounds. Supply a safe
   reproduction command or run ID. Distinguish what the probe observed
   from any inference about cause. Keep missing, stale and conflicting
   claims open. Name the next check. Never promote a process exit,
   metadata alone or an old PASS to proof of current behavior.
