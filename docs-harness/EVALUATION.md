# BALE acceptance report · 2026-12-17

## Scope and verdict

Five of five synthetic scenarios passed in the local coordinator. The host AI interprets intent and reviews output. Python selects domains, applies deterministic planning rules, records steps, verifies invariants and emits local evidence. Cloud delivery is simulated. No model calls, transactions, remote actions or scheduled jobs were enabled by the runner.

The tested coordinator commits are `1de04fa` and `cda6b2e`. Domain snapshots are business `ce29cd8`, development `46cc6a7`, finance `15b1f45` and live `3f47f0d`. These commits are local. The private Git link remained at `c16115de`.

## Evidence

| Input | Checked outcome | Context bytes | Full / brief tokens |
| --- | --- | ---: | ---: |
| Bakery business plan | Three stages, customer test and decision threshold | 488 | 354 / 57 |
| B2 English, support calls | Topic and level preserved, exercise differs from A2 | 666 | 313 / 50 |
| VND 20m income and 14.5m expenses | Simulated surplus 5.5m, separate deficit and break-even tests | 292 | 345 / 54 |
| Delegate to Claude Duet | Matching ID, provider and digest, sent false. Codex Dot also tested. | 209 | 396 / 95 |
| SaaS, VND 20m | All four steps in order with upstream hashes | 1655 | 1299 / 204 |

The SaaS demonstration budgets 3m for discovery, 9m for prototyping, 4m for the pilot and 4m for reserve. English practice uses the interview step. Finance consumes business shares and verifies the cap. The simulated review receives dependency names and bounded metadata only. These are example assumptions, not spending instructions.

`evaluate_bale.py` used actual contract files and index headers in an isolated workspace. Each CLI call used a new process. All five plans matched execution. All IDs were retrieved by query. An index-body canary stayed out of the output. The byte metric covers serialized domain context only. The final measurement used the existing local o200k_base tokenizer on CLI stdout, 2707 versus 460 tokens, about 83% less for brief output. IDs and timestamps cause variation. This excludes host instructions, tool overhead and model reasoning. No tokenizer dependency is required to run BALE.

## Reproduction and negative cases

Run from the coordinator with all four domain submodules initialized.

```sh
python -X utf8 -B -m unittest -v
python -X utf8 -B evaluate_bale.py
python -X utf8 -B brain.py check --brief
```

- 28 tests passed with no skips. The vault check covered 28 Markdown files and reported zero warnings. Integration tests fall back to fixtures without sibling repos. The evaluator requires actual contracts.
- With an invalid finance contract the SaaS run paused after two steps. Repair and repeated resume preserved earlier results, reached four steps and recorded one final verification. Incomplete jobs could not be saved.
- A low cap, missing contract, malformed allocation, secret-like data, unsupported route, traversal, tampered receipt and live transport were rejected or paused. Preview created no state. Read-only contract files stayed unchanged. Synthetic saves were repeatable and searchable.
- Portability test on Windows with Python 3.14 and Git used five fresh local clones under a path containing spaces and Unicode. The evaluator and 28 tests passed before loading the private submodule. After initializing from a local copy of the pinned vault, the original check passed. A synthetic run was recalled and saved from separate processes. Vault search found the new entry. The parent tracked no note files. The disposable clones were removed.
- The initial audit recorded 65 pre-existing changed, missing or untracked paths. All were checked against the baseline, excluding only the BALE suffix added to the central instructions. Pre-existing edits were left outside the new commits. The parent still records a single mode-160000 entry for the Vault. No public commit contains job state or private notes.

## Limits and next experiments

Routing covers the documented English and Vietnamese intents. It is not a general intent classifier. Verify plans before running, especially for ambiguous amounts and multiple languages. English exercises use declared levels, not a tested learner model. Financial checks concern arithmetic only. A simulated provider receipt cannot demonstrate real delivery, availability or authentication.

The local SQLite database requires a trusted machine. Secrets are screened heuristically. Protect private files and never use raw sensitive input. Validate future providers with an approved sandbox, add held-out routing cases and compare lesson outcomes against user feedback. Follow the [improvement loop](BALE.md#evaluation-and-improvement).
