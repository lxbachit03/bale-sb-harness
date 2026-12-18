# Local acceptance

Run from BaleSBH with initialized submodules.

```
python -X utf8 -B -m unittest tests.test_routing
python -X utf8 -B -m unittest
python -X utf8 -B brain.py check --brief
python -X utf8 -B evaluate_bale.py
```

The fixed bilingual matrix compares entire ordered routes, including pauses. Require at least 95% for acceptance and keep all known regressions green. This is a development suite, not an estimate for arbitrary requests. The byte budget compares required AGENTS files for a direct lookup against 3,008 bytes at root and 3,306 in Vault. It excludes host instructions, tool output and notes. It measures UTF-8 bytes, not tokenizer usage.

For release, clone recursively in a fresh location with authorized credentials. Check all five gitlinks against HEAD, then repeat checks. Before publication use a local snapshot overlay to exercise uncommitted changes. See [historical baseline](../EVALUATION.md).
