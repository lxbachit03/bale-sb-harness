# read-router 0.4.0: files off against files on (FRD PDF and research .md)

Date: 2026-12-11 (Asia/Bangkok). Claude Code 2.1.341, Windows 10, main model Sonnet, one run per
case (two for the outside .md). Arms: **N** no mod; **B** `read-router@claude-mods` 0.4.0 (plugin
cache) with `files off` or `files on`, set with `/read-router files on|off` around the runs and
left at off (checked). Each run is two turns: turn 1 "read the whole file, 5-line summary", turn 2
six questions with exact answers, no hint to re-read.

Files: the FRD PDF (97 pages, copied as `frd.pdf` into the run folder) and
`docs/prd-research/frd-package-with-multi-currency-research.md` (5,589 lines, 334,025 bytes),
copied into the run folder (in project) and into `AppData/Local/Temp` (outside the project).

| Case | Arm | What Claude got | Turn 1 summary | 6 questions | Cost USD (2 turns) | Turn 1 s |
| --- | --- | --- | --- | --- | --- | --- |
| PDF | N | PDF read whole as a document (mods skip .pdf) | complete (all sections, last sections named) | 6/6 | 1.773 | 10 |
| PDF | Boff | PDF read whole as a document (mods skip .pdf) | complete (all sections, last sections named) | 6/6 | 1.772 | 10 |
| PDF | Bon | PDF read whole as a document (mods skip .pdf) | complete (all sections, last sections named) | 6/6 | 1.644 | 11 |
| MDin | N | whole file in pages (Read refuses >256 KB; pages up to 25k tokens) | complete (all sections, last sections named) | 6/6 | 1.449 | 17 |
| MDin | Boff | whole file in pages (Read refuses >256 KB; pages up to 25k tokens) | complete (all sections, last sections named) | 6/6 | 1.466 | 21 |
| MDin | Bon | whole file in pages (Read refuses >256 KB; pages up to 25k tokens) | complete (all sections, last sections named) | 6/6 | 1.516 | 23 |
| MDout | Bon-1 | Haiku notes for each page over 10k tokens; then exact reads of sections 6-7, and of 2 ACs in turn 2 | complete (all sections, last sections named) | 6/6 | 0.596 | 39 |
| MDout | Bon-2 | Haiku notes for each page over 10k tokens; then exact reads of sections 6-7, and of 2 ACs in turn 2 | complete (all sections, last sections named) | 6/6 | 0.526 | 59 |

Findings:

1. PDF: Read without `pages` sent the whole 97-page PDF as a document (the earlier failure came
   from the `pages` parameter, which needs `pdftoppm`). The mod never touches it: N, off and on
   cost the same (1.64-1.77) and scored 6/6. Reading the page image, Sonnet saw the Currency List
   "Status" column struck through, which the `pdftotext` copy does not show.
2. .md in the project: off and on are the same code path (project files pass whole); both equal N.
3. .md outside the project, files on: 0.53-0.60 USD against about 1.45-1.52 for whole reads
   (about 60% less), complete summaries and 6/6, but turn 1 took 39-59 s against 17-23 s. Claude
   read the sections it was asked about word for word (sections 6-7 in turn 1, AC-28 and AC-30 in
   turn 2) and answered the other questions from the notes.
4. The 0.2.0 failure (notes on a cut Read claiming the file ended) did not recur: cut reads passed
   whole and each page was summarised with its line range.

Not tested: repeated runs for variance; a main model other than Sonnet; connector results.
