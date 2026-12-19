# Change record — 2026-12-18 lesson-path mentors

## Observed gap

The upstream lesson-path produced an interactive page but did not define a domain mentor for a course. The coordinator also needed an explicit route that writes learning material only in the selected Vault domain.

## Change

- Added the `lesson-path` skill from base-harness-repo revision `f7d0232` to BaleSBH and routed it through the selected domain.
- Defined one root `MENTOR.md` per full course; chapters inherit it. The profile specifies role perspectives, teaching behavior, source boundaries, and high-stakes limits.
- Added a Claude adapter that points to the shared `.agents` implementation.
- Updated full-course checks to require a tailored mentor and a one-off explanation case to avoid creating course files.
- Applied the same mentor rule to the SDH lesson-path procedure and its current course paths.

## Verification

- Source and destination skill trees contain the same upstream files before local changes; the source repository remains untouched.
- Catalog and task-index paths resolve to the canonical skill; all 9 BaleSBH skill folders have matching Claude adapters, and the new adapter points back to the canonical file. The root entrypoint scan found 34 local links and no broken paths.
- The full-course regression case requires `MENTOR.md`; the one-off case expects no course folder or mentor artifact.
- Manual link and Git-scope reviews are recorded in the task response; the two SDH course trees have 149 local links with no broken targets.

## Limitations

A live Claude host invocation is not available here; the adapter path and front matter are checked statically.

## Rollback

Remove the added skill and adapter, revert the catalog/index and evaluation changes, remove this record, and revert the SDH skill/mentor additions. Preserve unrelated Vault work.