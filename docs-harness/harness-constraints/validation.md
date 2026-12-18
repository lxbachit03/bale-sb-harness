# Validation by change

- Documentation or skill paths — run the public structure check after moving files. Check the changed links and review the Git diff.
- Routing — add a synthetic example with the expected ordered domains and run `python -X utf8 -B -m unittest tests.test_routing`.
- CLI and contracts — exercise writes in a temporary Vault. Run the full [checks](../README.md) and verify all five offline scenarios. Report missing dependencies separately.
- Personal notes — follow the private Vault instructions and check links there. Keep private examples out of public tests.

Stop dependent work on missing required inputs or conflicting user edits. Report actual outcomes and distinguish local changes from pushed commits.
