# MarkItDown (microsoft/markitdown) — Local PDF conversion and FRD completeness

All figures and findings reflect the 2026-12-16 source review of [v0.1.10](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/__about__.py#L4) at `06dd724d5ea980f03a25de87a02f5d25c68addd3`. Sources include the [PDF converter](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L519-L616), [regression tests](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/tests/test_pdf.py#L1271-L1316) and [usage guide](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/README.md#L75-L117).

## 1. How does a local file become Markdown?

### Takeaway

The built-in Python converter can read a local PDF without cloud services. It returns Markdown in memory. The command line can write that text to a file.

### Cited Findings

- The **PDF extra** (`markitdown[pdf]`) requires `pdfminer.six>=20251230` and `pdfplumber>=0.11.9`. Despite the class description, a missing import raises a dependency error before extraction starts. [Package metadata](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/pyproject.toml#L55-L60) · [Imports](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L71-L87) · [Dependency check](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L519-L569)
- **`convert_local()`** opens the file in binary read mode. The broader `convert()` also accepts remote URIs. MarkItDown combines extension and MIME hints with Magika’s content classification. The PDF converter accepts `.pdf` or a PDF MIME prefix and rejects ZIP signatures. [Routing](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_markitdown.py#L365-L432) · [Type guesses](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_markitdown.py#L805-L904) · [Acceptance](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L526-L542)
- **Built-in converters** run by default. Plugins require activation. Azure Document Intelligence and Content Understanding register when given endpoints. The command line requires explicit cloud flags to pass them. [Initialization](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_markitdown.py#L192-L201) · [Registration](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_markitdown.py#L266-L325) · [Cloud flags](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/__main__.py#L246-L307)
- The **dispatcher** tries converters in priority order. It takes the first result object, even with empty text, removes trailing whitespace and collapses excess blank lines. The CLI writes UTF-8 with `-o`, replacing the named file. Standard output can substitute unsupported characters. The local conversion path contains no Harness configuration or startup edits. [Dispatch](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_markitdown.py#L676-L686) · [Normalization](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_markitdown.py#L721-L763) · [CLI output](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/__main__.py#L309-L333)

### Inferences

- To preserve Unicode in a functional requirements document (FRD), prefer `MarkItDown(enable_plugins=False).convert_local(path).markdown` or a fresh `-o` path. Preserve the original PDF.

### Gaps

- Static inspection cannot establish process-wide network activity or dependency cache writes. Use network isolation for an offline trial.

## 2. What survives across pages and tables?

### Takeaway

A single page classified as a form changes extraction for the whole document. Native Markdown provides no reliable page map or cross-page table reconstruction.

### Cited Findings

- The **form detector** groups words by vertical position and sorts each row horizontally. Non-paragraph rows with at least three column groups establish candidate columns. A table row needs two aligned columns. At least 20% of rows must qualify. Each contiguous region gets a pipe table with its first row as header. [Grouping](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L144-L211) · [Classification](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L271-L311) · [Rendering](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L335-L419)
- With **any form page**, MarkItDown joins nonempty form output and ordinary pdfplumber page text with blank lines. Otherwise it rereads the entire PDF through pdfminer. Ordinary first-pass errors or empty output also trigger pdfminer. Standalone partial numbers merge into the next nonblank line. [Page loop](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L573-L616) · [Join](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_pdf_limits.py#L195-L216) · [Text pass](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converter_utils/_pdf.py#L91-L102) · [Numbering](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L40-L68)
- **Regression tests** distinguish mixed and plain documents. The expected multipage invoice places the separator under a customer field on a later page. The converter can promote data into a header. [Mixed fixture](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/tests/test_pdf.py#L1284-L1312) · [Expected invoice](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/tests/test_files/expected_outputs/REPAIR-2022-INV-001_multipage.md#L37-L49)
- On 2026-12-16, **default resource limits** were 128 MiB input, 100,000 glyph allocations per page, 2,000,000 across passes and 10,000,000 output characters. Limit failures stop conversion. CPU time, decompression and total memory remain unbounded by these settings. [PdfLimits](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_pdf_limits.py#L1-L71) · [Retry tests](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/tests/test_pdf.py#L1470-L1497)

### Inferences

- Compare the actual whole-document output against independently numbered PDF pages. Converting isolated pages can change the extraction path. Check continued rows, field ownership and exceptions visually. Apply separate process limits for untrusted files.

### Gaps

- Fixture assertions cannot establish FRD coverage. The result object carries no completeness score or page coordinates. [Result type](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_base_converter.py#L5-L39)

## 3. What happens to screenshots and scans?

### Takeaway

The native PDF path extracts text without transcribing embedded images. A successful conversion can leave an entire scan blank.

### Cited Findings

- The upstream **scan test** expects empty text and no tables. The native page loop never emits images, even when the CLI passes `--keep-data-uris`. [Scan test](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/tests/test_pdf.py#L836-L866) · [Native loop](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L573-L616) · [CLI arguments](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/__main__.py#L309-L319)
- The optional [markitdown-ocr plugin](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/src/markitdown_ocr/_plugin.py#L1-L16) registers ahead of built-ins for **optical character recognition (OCR)**. Its vision service requires a client and model. It sends encoded images to that client, which may be remote. The plugin’s example uses model flags absent from this release’s parser. [Registration](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/src/markitdown_ocr/_plugin.py#L36-L62) · [Request](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/src/markitdown_ocr/_ocr_service.py#L72-L110) · [Example](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/README.md#L29-L55) · [Parser](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/__main__.py#L63-L185)
- Even **without a service**, the plugin can emit page headings and ordinary text. With a service it interleaves recognized text by vertical position. The plugin uses [eligible JPEGs or rendered PNG regions](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/src/markitdown_ocr/_pdf_converter_with_ocr.py#L199-L235). Full-page OCR requires a blank document result. Headings alone can prevent that retry. On 2026-12-16, [per-image defaults](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/src/markitdown_ocr/_limits.py#L18-L24) were 40 million pixels and 20 MiB. [Headings](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/src/markitdown_ocr/_pdf_converter_with_ocr.py#L321-L340) · [Ordering and fallback](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/src/markitdown_ocr/_pdf_converter_with_ocr.py#L381-L474)

### Inferences

- Check screenshot labels, arrows and states against rendered pages. Keep external OCR disabled for confidential material unless separately authorized.

### Gaps

- The cited OCR tests substitute a mock service. They check image rendering and output structure. This source review ran no converter or tests and measured no recognition accuracy. [OCR fixtures](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/tests/test_pdf_converter.py#L296-L395)
