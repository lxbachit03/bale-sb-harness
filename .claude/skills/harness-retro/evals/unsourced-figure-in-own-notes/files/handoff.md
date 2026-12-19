# Harness handoff: no ticket

## 2026-12-10 10:15 UTC

### 3. Tickets link to code files that exist only on other branches

- Category: Automated checks
- Severity: medium
- Evidence: harness_check.py reported 74 failing links from ticket files to code outside docs-harness (check-output.txt line 8), for example `../../../../../TradingService/Foo.cs` and `obj/Debug/x.json`.
- Harness owner: harness_check.py and docs-harness/tickets/README.md
- Proposal: in a consumer repository, report such links as info.
- Scope: Harness-wide
