---
name: blast-radius
description: Find what a change could break beyond its diff, and prove the one fact its safety rests on by running the real code. Use for "blast radius of X", "what could this break", "is this change safe", or a small diff the User does not trust yet.
---

# Blast radius

Find what a change breaks somewhere else, before it lands. Listing callers is the easy
part; a symbol search finds them in seconds. The job is the breakage a search cannot
show.

Adapted from pstack's `blast-radius` (MIT, see [LICENSE-pstack.md](LICENSE-pstack.md)).

The run reads and proves; it changes no repository file. Proof scripts live in the
session scratch folder (a temporary folder outside the repository when the host has
none). Writing or editing a test in the repository needs the User's explicit yes for
this task. When the repository has its own rules on authority, tests or searching (an
`AGENTS.md`, `CLAUDE.md` or Harness constraints), those rules apply on top of this
file; local searches follow the host's search rule.

## The proof ladder

A writeup that sounds right reads the same whether or not it is true. For each fact the
change's safety depends on, climb this ladder as far as is cheap, and report the rung
it reached:

1. **Said**: you stated it. Worth nothing alone.
2. **Pointed**: a real `file:line`, or the library's own source at its pinned version.
3. **Walked**: you traced the bad case step by step and showed it cannot reach.
4. **Ran**: a script or existing test calls the real code and fails loud if you are wrong.
5. **Reproduced**: you saw it in the running app or tool.

Rung 4 is usually one small script that imports what the project ships and calls the
exact function in question.

## Steps

1. **Read the change**: the diff (working tree, a commit, or the files the User names),
   the symbols it adds, changes and deletes, and what it now does differently, including
   what the diff does not spell out. Done when you can say the behavior change in one
   sentence.
2. **Find the load-bearing fact**: most risky-looking changes are safe because of one
   fact ("this call only drops cache entries that are already dead"). If it holds, most
   risks clear at once. Spend the time here, not on a long list of maybes. Done when the
   fact is one testable sentence.
3. **Look where search stops**: the source of each library the change calls, at its
   pinned version and with any local patch; when things run (startup, teardown, async
   order, retries); and what a symbol search misses: JSON shapes, file formats, config
   keys, DB columns, feature flags, another language or tool reading the same data, code
   three hops downstream. In a repository that agents read, include the docs that name
   the changed thing: Markdown links, routing files, skill copies.
4. **Weigh each risk**: give it a real likelihood and a real cost. Cite a real
   `file:line`; a search that finds nothing is an answer too. Keep confirmed risks and
   cleared ones in separate lists. Every caller and API you name exists.
5. **Prove the load-bearing fact**: before running anything, read the code path it
   executes; keep the run local and free of writes outside the scratch folder. A run
   that installs dependencies, touches shared services, real data, credentials or
   global settings asks the User first. To compare with the version before the change,
   build it in the scratch folder (`git show <rev>:<path>`, or `git worktree add` there)
   and leave the working tree, index and stash as they are. Run it and paste what
   happened. Done when the fact reached rung 4 or 5, or is marked
   unproven with the reason.
6. **Widen for a wide change**: when the change spans several subsystems, offer the User
   one independent reviewer subagent on the same question, with its cost, and merge its
   findings after reading them.

## Hand back

- **What it does**: the change, including the part that is not obvious.
- **The load-bearing fact**: stated as one sentence, its rung by name (Said, Pointed,
  Walked, Ran, Reproduced), and the proof output; or "unproven" and why.
- **Risks**: how each breaks, `file:line`, likelihood and cost, how to check; proof for
  the ones that matter.
- **Cleared**: what you checked and why it is fine.
- **Before it lands**: the cheapest check or repro that would catch the real bug,
  including the scratch script's path.

Use the repository's tone rules when it has them, cite real code, and strip anything
private before it goes anywhere public.
