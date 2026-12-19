# Live test: read-router on the FRD PDF (originals against the Harness build)

Date: 2026-12-11 (Asia/Bangkok). Claude Code 2.1.341, Windows 10. Main model Sonnet; one or two runs
per case, so costs are samples, not a benchmark. The User asked to rank accuracy above token savings.

Source: `docs-harness/tickets/active/01-sample-ticket/FRD_Package with multi currency.pdf`
(2,096,500 bytes, 97 pages). `pdftotext -layout` gives 2,876 lines, 136,870 bytes (`frd.md`).

Arms: **N** no mod; **A** `nhatanhai-read-router` 0.1.0 (local marketplace copy); **B**
`read-router@claude-mods` 0.2.0 (plugin cache). Isolation: `claude -p --model sonnet
--setting-sources local --plugin-dir <arm> --allowedTools Read,Grep,Glob --max-budget-usd 1`.
B's `files on` was set with `/read-router files on` for P3 only and set back to `off` after
(checked: "File notes: off" before, "off in every chat" after).

Six questions with exact answers spread over the file (7.8 email 34.84 USD; 7.13.4.1 Challenge
Fee formula; 7.17.5.1 seven Currency List columns, Delete hidden for USD; 7.25.4.1 "Amount" header
and Convert to USD formula; 7.29 case 4: 37.5 USD, 975,000 VND, EUR; 7.30.4.1 Currency between
Initial Balance and Account Status, USD before release). Scored by key-fact matching per answer.

## Results

| Case | Arm | What the first Read returned | Turn-1 answer | 6 questions | Cost USD (sum) |
| --- | --- | --- | --- | --- | --- |
| P1 PDF pages 54-55 | A / B | Read error "pdftoppm is not installed" (both); mods skip `.pdf` | could not answer (both) | n/a | 0.043 / 0.040 |
| P2 `frd.md` in project, questions in the same prompt | N ×2 | 69,717 chars (Read cut at L1316), then whole file with `allow_large` | n/a | 6/6, 6/6 | 0.419, 0.421 |
| | A ×2 | Haiku notes, 5,174 / 4,574 chars, then 8-9 ranged Reads and Greps | n/a | 6/6, 6/6 | 0.110, 0.171 |
| | B ×2 | same as N (project file passes whole) | n/a | 6/6, 6/6 | 0.353, 0.246 |
| P4 in project, turn 1 "read whole file, 5-line summary", turn 2 the 6 questions | N ×2 | whole file | covers 7.1-7.31 | 6/6, 6/6 | 0.746, 0.722 |
| | A ×2 | notes of L1-L1316 only | **wrong both times**: "Section 7.15 is cut off at the end of the file"; Back Office sections 7.17-7.31 missing | 6/6, 6/6 (re-read ranges in turn 2) | 0.166, 0.157 |
| | B ×1 | whole file | covers 7.1-7.31 | 6/6 | 0.508 |
| P3 file outside the project (`AppData/Local/Temp`), same two turns | A ×1 | notes, then one ranged Read and a heading Grep | covers 7.1-7.31 | 6/6 | 0.205 |
| | B `files on` ×2 | "Unverified summary" of L1-L1316 | **incomplete both times** (ends at WeTrader 7.15); both state they did not see the full text | 6/6, 6/6 | 0.178, 0.185 |
| P3 under `~/.claude/jobs/…` | A ×1 | notes, then 17 ranged Reads of 99 lines (46 s) | covers 7.1-7.31 | 6/6 | 0.554 |
| | B `files on` ×2 | whole file: B treats any `/.claude/` path as an instruction file | covers 7.1-7.31 | 6/6, 6/6 | 0.747, 0.716 |

Time: turn 1 took 24-28 s with notes, 9-11 s without.

## Findings

1. **PDF**: both versions pass `.pdf` reads untouched (`ext === 'pdf'`). On this machine the Read
   tool cannot render PDF pages (no `pdftoppm`; `pdftotext` is present), so a PDF is read only
   through a text copy, and that copy is where the mods differ.
2. **Truncation bug, both versions**: Claude Code's Read returned L1-L1316 of 2,876. The mod sent
   that part to Haiku as if it were the file. The notes then said the file ends at L1316 (A: "read
   the whole file … you do not need to read the file again"; B's notes: "Nothing after that exists
   in the file" under an "Unverified summary" frame). Without the mod the model sees the cut and
   re-reads with `allow_large`. In 4 of 6 note runs the turn-1 summary missed sections 7.17-7.31.
3. When the questions named exact facts, Sonnet re-read ranges and every arm scored 6/6. The loss
   is in open tasks (a summary, a review) where the notes are the only source.
4. B's frame made the model say it had not seen the full text (2/2); A's frame did not (0/2 in P4).
5. B with `files off` (its default) and any project file behaves as N: no accuracy loss, no saving.
6. The main development session saw the same bug: `nhatanhai-read-router` turned the 137 KB
   `pdftotext` output into notes of L1-L1206 and took the User's request ("2 versions") for file
   content ([main-session-intercept-note.txt](main-session-intercept-note.txt)).

## Files

- `runs/<case>-<arm>-<n>[a|b].jsonl`: stream-json of each run (a = turn 1, b = turn 2).
- `tools/parse.py` (per-run summary), `tools/firstresult.py` (first tool result of a run).
