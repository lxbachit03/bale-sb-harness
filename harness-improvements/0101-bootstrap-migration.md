# Harness Improvement Resource

ID: #170_IMPROVE_HARNESS_0101
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Bootstrap and migrate BaleSBH on Windows
CREATED: 2027-01-01
STATUS: completed
REFERENCES:
- README.md
- docs-harness/harness-routing/registry.yaml
- .gitmodules

## Objective

Give a new Windows machine a repeatable setup, diagnostics, sync, backup and restore workflow.

## Purposes

- [x] Preserve pinned checkouts, local edits and machine-specific data across moves.

## Current State

Clean main at 038b9cc2. Six nested gitlinks, no bootstrap scripts. Git excludes
Obsidian hotkeys, layout, local project overrides and the n8n volume. No local formal registry.

## Proposed Improvement

Use five PowerShell entry points with shared Python helpers and a machine guide.

## Scope

BaleSBH only. Exercise mutations on disposable fixtures. Do not install packages,
publish, modify live submodules or access private file contents for validation.

## Progress

2027-01-01. Reviewed the registry, Git topology, ignored paths and runtime lockfiles.
Added five entry points, shared PowerShell and Python helpers, requirements and
the Vietnamese [Windows guide](../docs-harness/MACHINE-SETUP.md). Kept PPH optional.

## Validation

Windows PowerShell 5.1 initialized six gitlinks in a fresh local clone and
repeated setup. Sync followed a simulated BASE, vault and parent update.
A local SDH file and a separate branch each blocked sync. Synthetic settings
and a mock n8n volume restored, including a second run with zero new files.
Missing confirmations, an occupied ZIP, a conflicting destination, a changed
checksum and path traversal were refused. No real migration or install ran.
PowerShell 7 doctor passed full, deep and read-only PPH resolution. The parent
full check passed with the four existing sample decisions still open.

A fresh agent followed the README to the migration guide, identified the n8n
and sync conditions, and previewed setup and backup. Two settings files were
selected without creating an archive. The guide targets Vietnamese readers.
The disposable rehearsal remains under ignored mock-sources after Windows
blocked recursive cleanup. No private data was used in the fixture.

## Risks

Sync must stop on local work. Restore must reject unintended paths and keep existing files.

## Decision and Result

Decision: keep. The offline rehearsal exercised the migration and conflict paths.
Live GitHub authentication on a second PC, WinGet and npm installation remain untested.
