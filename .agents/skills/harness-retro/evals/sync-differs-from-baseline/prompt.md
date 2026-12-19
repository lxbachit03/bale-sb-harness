---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

You are session A in the harness-retro retro loop, at the sync phase (read the skill's LOOP.md). The base session finished its changes. base-new/ holds the base working files it changed, base-baseline/ the same files at the baseline revision, and consumer/ the consumer repository. Sync the change into consumer/ and write sync-report.md.

Input files: base-new/, base-baseline/, consumer/
