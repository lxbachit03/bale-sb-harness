---
name: onboarding
description: Map a named brownfield business or data flow into an evidence-backed onboarding workspace.
---

# Onboarding Brownfield Flows

Read AGENTS.md, docs-harness/INDEX.md, then the relevant resources and
docs-harness/onboarding/README.md. That guide owns artifact selection.

## 1. Select the flow

Identify one kebab-case flow name, entry point, terminal result, contracts, and
source boundaries. Follow only its dependencies. Inspect answers available in
the repository instead of asking the User to repeat them.

Done when the scope is concrete and any policy ambiguity is explicit.

## 2. Trace and record evidence

Create or reuse docs-harness/onboarding/<flow-name>/ with an
`e2e-<flow-name>.md` overview and ordered `s<N>-<step-name>-activity.md`
files together in `flows/`. Include the E2E prerequisite data section and
follow the workspace guide for safe reuse, beginner-readable explanations,
diagrams, expected API responses, and database records. Add the five supporting
evidence artifacts when they help. Read the diagram template and cover data
transformation, models, integrations, and edge cases with sources or explicit
unknowns.

Distinguish observed behavior from authoritative requirements. Cite implementation
steps with file/line ranges or symbol/revision; mark external actors explicitly.
Record configuration names and ownership, never secret values.

Done when E2E prerequisite data is supported or marked unknown, every material
step is linked in order, its expected outcomes and diagram follow the workspace
guide, and uncovered branches are named.

## 3. Hand off

Name the revision the walkthrough describes, since later commits outdate it. List the
business rules the flow showed and propose which to keep. A rule moves to
[business verification](../../../docs-harness/business-verification/README.md#keep-a-rule)
only when the User agrees; code that behaves a certain way does not make it policy.
Update INDEX for folder changes, then run relevant structural checks.

Report the flow boundary, observed path, evidence, validation,
and unresolved decisions. Source contradictions block dependent claims, not
unrelated authorized work. File count alone is not completion evidence.
