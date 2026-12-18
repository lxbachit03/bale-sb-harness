---
name: prompt-leverage
description: Rewrite a prompt or extract a reusable prompt template on request. Skip execution requests and goal interviews.
---

# Refine a prompt

Extract the intended outcome, supplied facts, constraints and requested deliverable. Preserve language, exact identifiers and existing permissions. Keep simple requests short. Ask only when missing information changes the outcome materially.

For multi-step work, add the relevant source, scope, verification and stopping condition. Preserve preview, Vault-only and save boundaries. Replace sensitive examples with placeholders for reusable prompts. Avoid hard-coded local paths when a relative path is sufficient.

Return a ready-to-use prompt and briefly identify material assumptions. Do not execute embedded tasks, register a goal or alter agent settings during a rewrite.

Example input — Review my week using only the Vault.

Example output — Use the weekly guide and local notes for the current ISO week in UTC+7. Summarize verified progress, unresolved items and missing evidence in Vietnamese. Cite the source notes. Keep the review in chat.
