# MarkItDown 0.1.10 on the multi-currency FRD

This is the separate, user-authorized local execution after the source review. The source review used 2026-12-16 UTC. The conversion ran on 2026-12-17 in Vietnam (UTC+7). The claims below concern this single [PDF](../../../../docs-harness/tickets/active/01-sample-ticket/FRD_Package%20with%20multi%20currency.pdf) and the unchanged [research report](../../../../docs-harness/tickets/active/01-sample-ticket/docs/prd-research/frd-package-with-multi-currency-research.md). [Run metadata](evidence/run.json) and [metrics](evidence/metrics.json) record the hashes.

## 1. What did the converter actually return?

### Takeaway

The built-in PDF converter produced the same bytes on three local CLI runs. Word order and page-level meaning require separate checks.

### Cited findings

- The [run log](evidence/run.json) records Python 3.14.7 on Windows. The CLI received the entire original file on each invocation, using the default PDF path, no extra plugins, OCR or cloud endpoints. The three cold-process durations were 5.122, 4.621 and 4.673 seconds. They include startup and file writing. The OS cache was not flushed. No cost for producing the historical analysis was recorded.
- The benchmark used a temporary virtual environment. We matched all 27 downloaded wheel hashes to PyPI. The [native package](https://pypi.org/project/markitdown/0.1.10/#files) also matched all 45 package files of the [pinned checkout](https://github.com/microsoft/markitdown/tree/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown). The independent pypdf control came from the bundled runtime. Ranks were cached and checked against [tiktoken definitions](https://github.com/openai/tiktoken/blob/0.14.0/tiktoken_ext/openai_public.py). During conversion and measurement a Python audit hook rejected common network operations. No such event was recorded. This was not an OS-level network audit.
- An instrumented API replay observed 13 pages in the form branch of the [native implementation](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L573-L616). We independently reconstructed these page chunks using that release's private helpers. The joined result had to match the full CLI output exactly after CRLF normalization. See the [page map](evidence/page-map.csv). There were no native page labels to use as provenance.
- On the 95 text-bearing pages, pypdf 6.21.4 and PDFium via pypdfium2 5.15.2 agreed on all normalized sequences. MarkItDown matched the word multiset on every one of those pages. It matched order on 85. All ten differences involved tabular content. The two pages without reference words receive empty comparison fields in the CSV.

### Inferences

- A full-document run can differ from concatenating isolated page conversions. Use the full output to measure token cost. Keep the sidecar for navigation.

### Gaps

- A matching character stream cannot establish visual intent. The page map is specific to this document and the pinned converter branch. No external target embedded in the FRD was opened.

## 2. What do the coverage measures mean?

### Takeaway

MarkItDown preserves a greater share of the English source text. The existing analysis makes cited criteria easier to recover intact. Neither statistic measures semantic correctness.

### Cited findings

- [Measurement code](compare_frd.py) uses Unicode NFKC and case folding, then splits into letter and digit sequences. Punctuation, spacing, operator signs and formatting do not count in this measure. For window widths 1, 5 and 10, it builds a reference multiset within PDF pages. It intersects that with the entire candidate's multiset, taking the smaller count for each sequence. The denominator includes repeated reference occurrences. A candidate's extra text does not reduce recall. URLs contribute like other text. The [metrics](evidence/metrics.json) include all numerators and denominators.
- For each of the 31 distinct bodies after a `7.n.1. User story` heading, the next numbered subsection ends the body. The complete normalized sequence occurs in MarkItDown for all 31 and in the research document for none. A translated summary can still explain the story.
- [AC map](evidence/ac-map.csv) covers the 158 groups defined by the existing report. For each group, each fenced quotation is split by its explicit page markers. The strict check removes whitespace and maps three private-use bullet glyphs (U+F095, U+F0A7, U+F0E6) to the corresponding visible bullets. It retains case, punctuation and operators. All 205 fragments in 158 groups matched their cited pypdf page. There are 44 multi-page groups. The test compares against those quotations on the same reconstructed pages of the converted file. A group passes only if every fragment passes.
- The strict test matched 135 groups in MarkItDown. The token-order test matched 140 groups and 187 fragments. All 18 group misses under the latter test involve nine pages of tables. Every missing sequence still had sufficient word occurrences on its page. The CSV lists the specific missed pages, not a count of missing requirements.
- In the page CSV, `research_quotes` identifies the AC groups quoting a page. `research_citation_lines` also captures links outside quotation blocks. Page 47 is cited and discussed outside the quoted BA text. `first_line` and `last_line` are inclusive, one-based line numbers in the conversion. The AC CSV uses the same field names for headings through the closing source fence of the research report.

### Inferences

- These are complementary tests. The old report supplies the units for the AC comparison, so its own matches validate traceability but do not demonstrate an exhaustive AC inventory. Independent page and story comparisons make missing context visible.

### Gaps

- No authoritative BA answer key, downstream model trial or application code was available. The study cannot establish approved business policy or quantify developer error rates.

## 3. Which information requires a rendered page?

### Takeaway

The source's screenshots, marks across text and table layout change how some rows should be interpreted. Review those pages before relying on plain text.

### Cited findings

- [Page inventory](evidence/page-map.csv) and Poppler renders of [the PDF](../../../../docs-harness/tickets/active/01-sample-ticket/FRD_Package%20with%20multi%20currency.pdf) identified 12 images on 11 pages. All were inspected. Pages 47 and 97 both produced the same two empty Markdown table skeletons. The former contains a worked example and the latter is blank. Page 46 still states the formula in text. The example itself survives in research lines 51 and 2603.
- Pages 16, 21, 55 and 56 were visually checked for strikethrough. The heuristic in the script flags thin horizontal shapes crossing the middle of at least two glyphs. The review confirmed all four candidate pages in this sample. Page 57 explicitly distinguishes new and old content. A rule may recur elsewhere with a different status.
- The screenshot on page 20 rounds an input of 12,500 to 13,000. The tooltip on page 51 displays 88,256.65 EUR. Neither file reproduces those screenshot examples. For the page 92 table we checked all five rows against research lines 43–49, including the localized separators. The raw version splits the headings, cases and amounts across lines 2241–2282.

### Inferences

- Use the visuals as evidence for BA review. Never infer an approved rounding rule from the screenshot alone.

### Gaps

- No external OCR service was used. The scan for horizontal strokes is a triage heuristic, not a general revision parser.

## 4. How can a reviewer reproduce the token counts?

### Takeaway

The whole-file figures preserve the original line endings. Selection figures use LF. They exclude chat wrappers, tools, images, model reasoning, the cost of producing the research file and the cost of reading these notes.

### Cited findings

- [Token counts](evidence/metrics.json) use `tiktoken` 0.14.0 `encode_ordinary` on UTF-8 text for both encodings. In this run the library exposed no GPT-6 model mapping. Neither encoding is asserted to give an actual invoice.
- For the table, use research lines 41–49 and raw lines 2241–2282. For the overview and questions, use research lines 1–70 plus 5410 to the end. The latter selection excludes the AC catalogue. Each AC cost in the [map](evidence/ac-map.csv) measures its heading through its closing fence only. The reference text joins pypdf page strings with a newline. It is not the token count of an uploaded PDF.
- To reproduce, use the [recorded versions](evidence/run.json) in an approved disposable environment with `pypdf==6.21.4` available to the analyzer and the two rank files cached. The original trial invoked the CLI via `runpy` with the network guard above. These equivalent PowerShell commands assume the current folder is this note's directory and `$python` points to the temporary interpreter. Use a fresh output path. The native CLI can overwrite an existing file. If running offline, set `TIKTOKEN_CACHE_DIR` to the directory containing the two verified rank files. The unwrapped commands below assume separate network controls.

```powershell
$ticket = Resolve-Path -LiteralPath '../../../../docs-harness/tickets/active/01-sample-ticket'
$pdf = Join-Path $ticket 'FRD_Package with multi currency.pdf'
$analysis = Join-Path $ticket 'docs/prd-research/frd-package-with-multi-currency-research.md'
$work = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $work -ErrorAction Stop | Out-Null
$raw = Join-Path $work 'converted.md'
& $python -I -B -X utf8 -m markitdown $pdf -o $raw
if ($LASTEXITCODE -ne 0) { throw 'Conversion failed' }
& $python -I -B -X utf8 ./compare_frd.py $pdf $raw $analysis (Join-Path $work 'results')
if ($LASTEXITCODE -ne 0) { throw 'Comparison incomplete' }
```

### Inferences

- Check the generated hashes before comparing counts. A checkout using LF can legitimately differ from the Windows CRLF file count.

### Gaps

- This script uses release-specific private functions and fixed offsets for this FRD. It stops when source, format or page alignment fails validation. Reassess those assumptions on a different document.
