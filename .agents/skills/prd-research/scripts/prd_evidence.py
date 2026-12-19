"""Read a local PDF or check page-bound quotations in one current PRD pair."""

import argparse
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
import os
from pathlib import Path
import re
import runpy
import sys
import unicodedata

PAGE = re.compile(r"^--- (?:Page|Trang) ([1-9]\d*) ---[ \t]*$", re.M)
BULLETS = str.maketrans({"\uf095": "•", "\uf0a7": "▪", "\uf0e6": "◦"})
BACKLINKS = re.compile(r"(?:\*\*)?(?:Related ACs|AC liên quan):(?:\*\*)?\s*"
                       r"(?:\[(AC[\w.-]+)\]\(#\1\)[,.\s]*)+", re.I)


def compact(text):
    """Only whitespace and three private-use bullet glyphs vary in quote comparison."""
    return "".join(text.translate(BULLETS).split())


def words(text):
    return re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", text).casefold())


def page_numbers(spec, total):
    if spec in (None, "all"):
        return set(range(1, total + 1))
    pages = set()
    for part in spec.split(","):
        match = re.fullmatch(r"([1-9]\d*)(?:-([1-9]\d*))?", part)
        if not match:
            raise ValueError(f"expected one-based page numbers or ranges, got {part!r}")
        first, last = int(match[1]), int(match[2] or match[1])
        if not 1 <= first <= last <= total:
            raise ValueError(f"page range {part} outside 1-{total} or reversed")
        pages.update(range(first, last + 1))
    return pages


def crossing_lines(page):
    """Thin horizontal strokes through at least two glyphs warrant a visual check."""
    count = 0
    for shape in page.lines + page.rects + page.curves:
        if shape["width"] < 3 or shape["height"] >= 1.6:
            continue
        y = (shape["top"] + shape["bottom"]) / 2
        hits = 0
        for char in page.chars:
            if (char["text"].strip() and char["height"] > 0
                    and .26 < (y - char["top"]) / char["height"] < .76
                    and shape["x0"] <= (char["x0"] + char["x1"]) / 2 <= shape["x1"]):
                hits += 1
                if hits == 2:
                    count += 1
                    break
    return count


def has_grid(table):
    """Exclude stacks of highlighted lines that the table reader treats as cells."""
    widths = (sum(cell is not None for cell in row.cells) for row in table.rows)
    return sum(width >= 2 for width in widths) >= 2


def page_flags(text, page, annotations):
    tokens = words(text)
    strikes = sum(a.get_object().get("/Subtype") == "/StrikeOut" for a in annotations or [])
    flags = {"image": len(page.images),
             "table": sum(has_grid(table) for table in page.find_tables()),
             "possible-strike": crossing_lines(page) + strikes}
    if not text.strip():
        flags["no-text"] = 1
    elif len(tokens) < 20:
        flags["sparse"] = 1
    if "\ufffd" in text or "(cid:" in text:
        flags["glyph"] = 1
    if tokens != words(page.extract_text() or ""):
        flags["order-or-text"] = 1
    return {key: n for key, n in flags.items() if n}


def load_pair(path, digest, ids):
    """Share the ticket check's manifest, fences, questions, status and DoD rules."""
    here = Path(__file__).resolve()
    harness = runpy.run_path(str(here.parents[2] / "harness-check/scripts/harness_check.py"))
    checker = harness["Checker"](str(here.parents[4]))
    result, pairs = harness["Report"](), {}
    if path.parent.name != "prd-research" or path.parent.parent.name != "docs":
        raise ValueError("choose a report under the owning ticket's docs/prd-research/")
    _, folder = checker.ticket_paths(str(path.parents[2]))[0]
    checker.check_prd(result, folder, pairs=pairs)
    if result.exit_code():
        raise ValueError(f'PRD drift. Run harness_check.py --prd "{checker.rel(folder)}"')
    pair = pairs.get(harness["key"](path))
    if not pair:
        raise ValueError("choose one current, listed *-research.md pair")
    entries, cards = pair
    lines = checker.text(str(path)).splitlines()
    header = "\n".join(lines[:min(e["start"] for e in entries.values()) - 1])
    for label, text in (("Markdown header", harness["strip_code"](header, inline=False)),
                        ("HTML", checker.text(str(path.with_suffix(".html"))))):
        hashes = re.findall(r"\bSHA-256:?\s+([0-9a-f]{64})\b", text, re.I)
        if [h.lower() for h in hashes] != [digest]:
            raise ValueError(f"missing, ambiguous or stale PDF SHA-256 in {label}")
    wanted = {item.upper() for item in ids} if ids else entries.keys()
    criteria = {k: e for k, e in entries.items() if k.startswith("AC") and k in wanted}
    for ident, entry in criteria.items():
        entry["html_targets"] = cards[ident]["targets"]
    if ids and wanted - criteria.keys():
        raise ValueError("unknown AC in this report: " + ", ".join(sorted(wanted - criteria.keys())))
    linked = set().union(*(e["refs"] for e in criteria.values()))
    questions = {k: e for k, e in entries.items() if k in linked}
    reviews = [item for status, _, _, _, items in result.rows if status == "info" for item in items]
    return checker, lines, criteria, questions, reviews


def linked_pages(checker, path, source, targets, ident):
    pages = set()
    for target in targets:
        dest = checker.resolve(str(path), target)
        if not dest or not dest[0].lower().endswith(".pdf"):
            continue
        match = re.fullmatch(r"page=([1-9]\d*)", dest[1])
        if Path(dest[0]) != source or not match:
            raise ValueError(f"{ident}: check the PDF path and #page=N links")
        pages.add(int(match[1]))
    return pages


def citations(checker, path, source, criteria):
    """A cited image can be outside the page markers in the BA quotation."""
    pages, quotes = set(), []
    for ident, entry in criteria.items():
        cited = linked_pages(checker, path, source, entry["targets"], ident)
        if not cited or cited != linked_pages(checker, path, source, entry["html_targets"], ident):
            raise ValueError(f"{ident}: missing or different PDF page links in Markdown and HTML")
        pages.update(cited)
        for quote in entry["quotes"]:
            parts = PAGE.split(quote)
            if len(parts) == 1 and len(cited) == 1:
                parts = ["", next(iter(cited)), quote]
            if parts[0].strip() or len(parts) == 1:
                raise ValueError(f"{ident}: expected a page marker before each fragment")
            for number, body in zip(parts[1::2], parts[2::2]):
                if int(number) not in cited or not body.strip():
                    raise ValueError(f"{ident}: missing citation or empty quote on page {number}")
                quotes.append((ident, int(number), body))
    return pages, quotes


def excerpts(lines, criteria, questions):
    for entry in [*criteria.values(), *questions.values()]:
        start, end = entry["start"], entry["end"]
        print(f"\nL{start}-{end}")
        for n in range(start, end + 1):
            line = lines[n - 1]
            if entry["id"].startswith("Q") and BACKLINKS.fullmatch(line):
                print(f"[Related AC links at L{n}]")
            else:
                print(line)


def inspect_pdf(data, pages, spec):
    from pypdf import PdfReader
    import pdfplumber

    reader = PdfReader(BytesIO(data))
    total = len(reader.pages)
    if not total:
        raise ValueError("no PDF pages")
    selected = page_numbers(spec, total) if pages is None else pages
    if any(n < 1 or n > total for n in selected):
        raise ValueError(f"citation outside PDF pages 1-{total}")
    texts, warnings = {}, defaultdict(dict)
    with pdfplumber.open(BytesIO(data)) as layout:
        if len(layout.pages) != total:
            raise ValueError("PDF readers disagree on page count")
        for n in sorted(selected):
            page = layout.pages[n - 1]
            try:
                original = reader.pages[n - 1]
                texts[n] = original.extract_text() or ""
                for name, count in page_flags(texts[n], page, original.annotations).items():
                    warnings[name][n] = count
            except Exception as error:
                raise ValueError(f"page {n} failed ({type(error).__name__}), inspect manually") from error
            finally:
                page.close()
    return total, texts, warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("pdf", type=Path, help="explicit local PDF, never read from report links")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--pages", help="also print text of these pages, e.g. 1-8,12 or all")
    mode.add_argument("--report", type=Path, help="check the current Markdown report against this PDF")
    parser.add_argument("--ac", nargs="+", help="limit --report to these IDs and show their evidence")
    args = parser.parse_args()
    if args.ac and not args.report:
        parser.error("--ac needs --report")
    source = Path(os.path.abspath(args.pdf))
    if source.suffix.lower() != ".pdf" or not source.is_file():
        raise ValueError("expected a local PDF file")
    data = source.read_bytes()
    digest = sha256(data).hexdigest()
    pages, quotes = None, []
    if args.report:
        path = Path(os.path.abspath(args.report))
        checker, lines, criteria, questions, reviews = load_pair(path, digest, args.ac)
        pages, quotes = citations(checker, path, source, criteria)
        print(f"{path.name} | ACs {len(criteria)} | questions {len(questions)} "
              f"({sum(q['status'] == 'pending' for q in questions.values())} pending)")
        for item in reviews:
            print(f"Review: {item}")

    try:
        total, texts, warnings = inspect_pdf(data, pages if args.ac else None, args.pages)
    except ImportError as error:
        print(f"INCOMPLETE: pypdf and pdfplumber required ({error}). Inspect the PDF manually.")
        if args.ac:
            print(f"Report only, quotations and layout unchecked. Cited pages: {sorted(pages)}")
            excerpts(lines, criteria, questions)
        return 2
    except (OSError, ValueError):
        raise
    except Exception as error:
        print(f"INCOMPLETE: PDF reader failed ({type(error).__name__}). Inspect manually.")
        return 2

    if args.report:
        if pages - texts.keys():
            raise ValueError(f"citation outside PDF pages 1-{total}")
        normalized = {n: compact(text) for n, text in texts.items()}
        misses = [f"{key} p{n}" for key, n, text in quotes if compact(text) not in normalized[n]]
        if misses:
            raise ValueError(f"{len(misses)} quote mismatches: " + ", ".join(misses))

    print(f"{source.name} | pages read {len(texts)}/{total} | SHA-256: {digest}")
    if args.report:
        print(f"Text fragments matched {len(quotes)} | AC citation pages {len(pages)}")
        outside = sorted(texts.keys() - pages)
        if outside:
            print("Check shared context outside AC links: " + ",".join(map(str, outside)))
    print("Inspect flagged pages visually. Text matches cannot establish active requirements.")
    for name, counts in sorted(warnings.items()):
        print(f"{name} ({sum(counts.values())}): " + ",".join(map(str, counts)))
    if args.pages:
        for n, text in texts.items():
            print(f"\n--- Page {n} ---\n{text.rstrip()}")
    if args.ac:
        excerpts(lines, criteria, questions)
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.exit(main())
    except (OSError, ValueError) as exc:
        sys.exit(f"REVIEW: {exc}")
