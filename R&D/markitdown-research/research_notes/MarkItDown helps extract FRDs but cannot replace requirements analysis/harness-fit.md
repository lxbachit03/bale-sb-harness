# MarkItDown (microsoft/markitdown) — PDF alternatives and Harness fit

Read 2026-12-16. This review compares [MarkItDown v0.1.10 at 06dd724](https://raw.githubusercontent.com/microsoft/markitdown/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/__about__.py) with the [Harness](../../../../README.md) at `dee69db` and the versioned sources below.

## 1. What survives local PDF conversion?

### Takeaway

MarkItDown can make a functional requirements document (FRD) searchable. Keep the original pages for exact quotations and for deciding which condition belongs to which row.

### Cited Findings

- Microsoft publishes MarkItDown under the [MIT license](https://raw.githubusercontent.com/microsoft/markitdown/06dd724d5ea980f03a25de87a02f5d25c68addd3/LICENSE). The [PDF extra](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/pyproject.toml#L37-L59) sets minimum versions for pdfplumber and pdfminer.six. The [converter](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L519-L616) raises a dependency error if either import fails, despite its fallback description.
- The converter groups words by position. It [treats the first row of each inferred table as a header](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L342-L409). If any page qualifies as a form, it joins nonempty page results with [blank lines](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_pdf_limits.py#L195-L201). Other pages in that branch use pdfplumber text.
- With no detected forms, the converter runs pdfminer over the whole document. It also retries ordinary extraction failures that way. It propagates resource-limit errors. Neither branch performs optical character recognition (OCR) or returns a page map.

### Inferences

- **Inference.** A continuation row could become a heading, and a screenshot-only page could disappear. Check both sides of page breaks against the rendered pages before assigning an acceptance criterion (AC).

### Gaps

- Static review cannot establish which branch a particular FRD takes or how often rows move.

## 2. Which tool fits each evidence gap?

### Takeaway

Use page-level extraction to build the AC inventory. Choose a second reader or a rendered page according to the uncertainty.

### Cited Findings

- [pdfplumber](https://github.com/jsvine/pdfplumber/blob/v0.11.11/README.md) exposes one-based `page_number` values, word positions and lines. Its `find_tables()` returns tables with cells and bounding boxes. Its parser builds on pdfminer.six.
- Poppler’s [pdftotext](https://manpages.debian.org/bookworm/poppler-utils/pdftotext.1.en.html) supports page ranges, approximate physical layout (`-layout`) and word boxes (`-bbox-layout`). [pdftoppm](https://manpages.debian.org/bookworm/poppler-utils/pdftoppm.1.en.html) renders selected pages. A [2026-12-11 Harness trial](../../../usage-mods-research/live-tests/2026-12-11-frd-pdf/README.md) had the text command but lacked the renderer.
- [pypdf](https://github.com/py-pdf/pypdf/blob/6.21.4/docs/user/extract-text.md) offers per-page plain text and fixed-width layout. Complex transformations complicate coordinates. Image-only text requires OCR.
- [Docling](https://github.com/docling-project/docling/blob/v2.80.0/README.md) supports layout analysis, table structure and OCR. Its [document model](https://github.com/docling-project/docling/blob/v2.80.0/docs/concepts/docling_document.md) can retain bounding boxes. Its [offline guide](https://github.com/docling-project/docling/blob/v2.80.0/docs/usage/advanced_options.md) distinguishes automatic model downloads from opt-in remote processing.

### Inferences

- **Inference.** Use pdfplumber to trace disputed cells to the page. Its shared parser limits independent corroboration. Cross-check reading order with Poppler or use pypdf for a second text reading in Python.
- **Inference.** Inspect rendered pages for strikethroughs, arrows and screenshots. Consider Docling for recurring scans only with approved, prefetched models and remote services disabled. Verify OCR against the image.

### Gaps

- The historical trial cannot establish current Windows tool availability. This review measured neither recognition accuracy nor runtime.

## 3. Where would conversion fit in the Harness?

### Takeaway

Keep conversion optional during source review. A local command can produce a disposable search copy without changing session startup.

### Cited Findings

- On 2026-12-16, `git ls-files` at the [repository root](../../../../) counted 1,408 files, including 935 Markdown files, 89 Python files and 1 PDF. The [agent](../../../../.agents/skills/) and [Claude](../../../../.claude/skills/) trees each contained 39 skill definitions.
- [prd-research](../../../../.agents/skills/prd-research/SKILL.md) requires complete source coverage, exact AC wording, project evidence and paired Markdown and HTML reports. The [`--prd` checker](../../../../.agents/skills/harness-check/scripts/harness_check.py) compares quotations, question links, answers and [open ticket items](../../../../docs-harness/tickets/README.md#prd-report-consistency). It never reads the PDF.
- [Claude Code](../../../../.agents/skills/utilizing-tools-claude/SKILL.md) documents Bash or PowerShell and a [separate research session rule](../../../../docs-harness/claude-instructions/prd-research-sub-session.md). [Codex](../../../../.agents/skills/utilizing-tools-codex/SKILL.md) uses its exposed shell. [Antigravity](../../../../.agents/skills/utilizing-tools-agy/SKILL.md) documents sandboxed `run_command`. [OpenCode](../../../../.agents/skills/utilizing-tools-opencode/SKILL.md) gates `bash` by permission.
- The [command-line interface](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/__main__.py#L246-L336) accepts [local paths or URIs](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_markitdown.py#L351-L432). The local PDF path shows no upload. Azure conversion and plugins require options. Standard output can replace unsupported characters. On Windows, `-o` avoids that risk but overwrites its destination in UTF-8.
- The command registers no hooks and edits no host settings, MCP configuration, `AGENTS.md` or `CLAUDE.md` on its own. [Session retrieval](../../../../docs-harness/INDEX.md) loads no MarkItDown instructions.
- The separate [Model Context Protocol (MCP) package](https://raw.githubusercontent.com/microsoft/markitdown/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-mcp/pyproject.toml) requests `markitdown[all]`. Its [tool](https://raw.githubusercontent.com/microsoft/markitdown/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-mcp/src/markitdown_mcp/__main__.py) returns the full Markdown to the client. The [server](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-mcp/README.md) defaults to standard input/output. Its optional HTTP listener lacks authentication and inherits the process’s file and network access.

### Inferences

- **Inference.** Both reports can omit the same AC and still agree. Reconcile them against a page inventory before accepting a clean check.
- **Inference.** With [authorization](../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md), prefer a pinned PDF-only environment, local input, blocked network access and a fresh scratch path. Read selected excerpts only where permitted. Sending extracted text to a hosted model is a separate transfer.
- **Inference.** An unregistered command adds no startup prompt tokens and leaves Read and Grep unchanged. Only requested excerpts and command output consume context on demand. MCP needs host configuration and can add tool definitions. Leave it disabled for this workflow.

### Gaps

- No host integration ran. Actual token use depends on the client, tokenizer and excerpts returned.
