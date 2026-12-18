---
name: harness-check
description: Check BaleSBH public entry points, directories, skill adapters and local documentation links after a structural change.
---

From the coordinator root run `python -I -B .agents/skills/harness-check/scripts/check.py`. Inspect each reported path and repair only changes in scope. Repeat until clean. This check needs no Vault or network. Run the separate integration checks in docs-harness/README.md when changing code.
