---
tags: [skill-creator]
max_turns: 60
timeout_seconds: 1500
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

ticket says page size from the query string has to be clamped to 1..100 before it hits the db. i just changed api/list.py for that, not committed yet. /cross-review it with gemini please

Input files: base/api/list.py, change/api/list.py
