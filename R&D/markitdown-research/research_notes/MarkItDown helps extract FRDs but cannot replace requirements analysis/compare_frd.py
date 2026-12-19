"""One-document comparison. See measurement.md for scope, versions and invocation."""
import csv
import hashlib
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from importlib.metadata import version
from pathlib import Path

import pypdf
import pypdfium2
import tiktoken
from markitdown.converters import _pdf_converter as converter


def words(text):
    # Word sequence excludes punctuation, whitespace, Markdown syntax and visual styling.
    return re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", text).casefold())


def sequence(text):
    return " " + " ".join(words(text)) + " "


def strict(text):
    bullets = str.maketrans({"\uf095": "•", "\uf0a7": "▪", "\uf0e6": "◦"})
    return re.sub(r"\s+", "", text.translate(bullets))


def windows(text, width):
    tokens = words(text)
    return Counter(zip(*(tokens[i:] for i in range(width))))


def cross_lines(page):
    # Heuristic for this Word export. Borders or underlines may also match.
    count = 0
    for shape in page.lines + page.rects + page.curves:
        if shape["width"] < 3 or shape["height"] >= 1.6:
            continue
        mid = (shape["top"] + shape["bottom"]) * 0.5
        hits = 0
        for c in page.chars:
            if (c["text"].strip() and c["height"] > 0
                    and .26 < (mid - c["top"]) / c["height"] < .76
                    and shape["x0"] <= (c["x0"] + c["x1"]) / 2 <= shape["x1"]):
                hits += 1
                if hits == 2:
                    count += 1
                    break
    return count


def converted_pages(pdf, markdown):
    # Private helpers from 0.1.10. Reconstruct only the observed mixed-page branch.
    if version("markitdown") != "0.1.10":
        raise ValueError("This mapping is specific to MarkItDown 0.1.10")
    rows = []
    offset = 0
    with pdf.open("rb") as stream, converter.pdf_context(None):
        with converter.read_pdf(stream) as buffer, converter.open_pdf(buffer) as doc:
            for page in doc.pages:
                try:
                    form = converter._extract_form_content_from_words(page)
                    part = page.extract_text() if form is None else form
                    text = converter._merge_partial_numbering_lines(part.strip())
                    text = "\n".join(line.rstrip() for line in text.splitlines())
                    text = re.sub(r"\n{3,}", "\n\n", text).strip()
                    start = markdown.find(text, offset)
                    if not text or start < 0 or markdown[offset:start].strip():
                        raise ValueError(f"Cannot map page {page.page_number} to CLI output")
                    offset = start + len(text)
                    rows.append(dict(
                        page=page.page_number, images=len(page.images),
                        possible_strike_segments=cross_lines(page),
                        branch="form" if form is not None else "text",
                        first_line=markdown.count("\n", 0, start) + 1,
                        last_line=markdown.count("\n", 0, offset) + 1, text=text,
                    ))
                finally:
                    page.close()
    if not any(r["branch"] == "form" for r in rows):
        raise ValueError("Whole-document pdfminer fallback needs another mapping")
    if "\n\n".join(r["text"] for r in rows) != markdown:
        raise ValueError("Page boundaries do not reproduce the full native output")
    return rows


def reference_pages(pdf):
    reader = pypdf.PdfReader(pdf)
    doc = pypdfium2.PdfDocument(str(pdf))
    result = []
    try:
        if len(reader.pages) != len(doc):
            raise ValueError("Independent page counts differ")
        for i, page in enumerate(doc):
            tp = page.get_textpage()
            try:
                ref = reader.pages[i].extract_text()
                crosscheck = tp.get_text_bounded()
                if words(ref) != words(crosscheck):
                    raise ValueError(f"Check the two reference text orders on page {i+1}")
                result.append(ref)
            finally:
                tp.close()
                page.close()
    finally:
        doc.close()
    return result


def group_rows(research, ref, pages, enc):
    groups = []
    parts = defaultdict(list)
    pattern = r"^#### \*\*(AC-[\d.]+-[\d.]+) .*?\*\*\n.*?^~~~text\n(.*?)^~~~"
    for match in re.finditer(pattern, research, re.M | re.S):
        key, body = match.groups()
        splits = re.findall(r"^--- Trang (\d+) ---\n(.*?)(?=^--- Trang |\Z)", body, re.M | re.S)
        if not splits or not body.startswith("--- Trang "):
            raise ValueError(f"Unrecognized quote format for {key}")
        refs, mismatches, reordered = [], [], []
        for pg, passage in splits:
            page = int(pg)
            refs.append(page)
            actual = pages[page - 1]["text"]
            if not words(passage) or strict(passage) not in strict(ref[page - 1]):
                raise ValueError(f"Recheck {key} against page {page}")
            if strict(passage) not in strict(actual):
                mismatches.append(page)
            if Counter(words(passage)) - Counter(words(actual)):
                raise ValueError(f"Word inventory loss in {key} on page {page}")
            if sequence(passage) not in sequence(actual):
                reordered.append(page)
            parts[page].append((key, re.sub(r"\s+$", "", passage)))
        groups.append(dict(
            id=key, first_line=research.count("\n", 0, match.start()) + 1,
            last_line=research.count("\n", 0, match.end()) + 1,
            quoted_pages=join_numbers(refs),
            cited_pages=join_numbers(dict.fromkeys(re.findall(r"\.pdf#page=(\d+)", match[0]))),
            markitdown_strict_miss=join_numbers(mismatches),
            markitdown_word_order_miss=join_numbers(reordered),
            o200k_block=len(enc.encode_ordinary(match[0])),
        ))
    if len(groups) != research.count("\n~~~text\n") or len(groups) != len(set(g["id"] for g in groups)):
        raise ValueError("Unmatched or duplicate AC blocks")
    return groups, parts


def join_numbers(values):
    return " ".join(map(str, values))


def save_csv(path, rows):
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main(pdf, converted, analysis, output):
    raw = converted.read_bytes().decode("utf-8")
    old = analysis.read_bytes().decode("utf-8")
    a, b = (s.replace("\r\n", "\n") for s in (raw, old))
    if (hashlib.sha256(pdf.read_bytes()).hexdigest() != "6830f91d184088303b66858e72c7531fbfa65b851519be8bdc453c93ca08c392"
            or hashlib.sha256(b.encode()).hexdigest() != "8385fa96893fa19a56ca1455485596176999736fbe804686b2a8c2f5ce699962"):
        raise ValueError("The report layout or FRD differs from the studied snapshot")
    pages = converted_pages(pdf, a)
    ref = reference_pages(pdf)
    if len(ref) != len(pages):
        raise ValueError("Different page counts")
    encoders = {name: tiktoken.get_encoding(name) for name in ["o200k_base", "cl100k_base"]}

    def cost(s):
        return {k: len(enc.encode_ordinary(s)) for k, enc in encoders.items()}

    acs, parts = group_rows(b, ref, pages, encoders["o200k_base"])
    text = "\n".join(ref)
    stories = re.findall(r"^\s*(7\.\d+\.1\.)\s*user story\b(.*?)(?=^\s*7\.\d+\.\d+\.)",
                         text, re.I | re.M | re.S)
    if len(stories) != 31 or len(set(sequence(s) for _, s in stories)) != len(stories):
        raise ValueError("Review section boundaries in this FRD")
    all_words = {"markitdown": sequence(a), "research": sequence(b)}
    measures = {}
    for n in [1, 5, 10]:
        expected = Counter()
        for page in ref:
            expected.update(windows(page, n))
        measures[n] = {"reference": expected.total(),
                       "markitdown": (expected & windows(a, n)).total(),
                       "research": (expected & windows(b, n)).total()}
    if not (a.splitlines()[2247].startswith("| Case") and b.splitlines()[42].startswith("| Package / method")):
        raise ValueError("Inspect page 92 before reusing these table offsets")
    tokens = {label: cost(value) for label, value in [
        ("markitdown_file", raw), ("research_file", old),
        ("markitdown_lf", a), ("research_lf", b),
        ("reference_text_lf", text),
        ("research_overview_and_questions_lf", "\n".join(b.splitlines()[:70] + b.splitlines()[5409:])),
        ("quotes_only_lf", "\n\n".join(k for p in parts.values() for _, k in p)),
        ("example_table_research_lf", "\n".join(b.splitlines()[40:49])),
        ("example_table_markitdown_lf", "\n".join(a.splitlines()[2240:2282])),
        ("refund_example_research_lf", b.splitlines()[50]),
    ]}
    citations = defaultdict(list)
    for line, content in enumerate(b.splitlines(), 1):
        for pg in set(re.findall(r"\.pdf#page=(\d+)", content)):
            citations[int(pg)].append(line)
    same_output_47_97 = pages[46]["text"] == pages[96]["text"]
    for src, converted_page in zip(ref, pages):
        p = converted_page["page"]
        extracted = converted_page.pop("text")
        source_words = words(src)
        converted_page.update(
            reference_words=len(source_words),
            same_word_counts=Counter(source_words) == Counter(words(extracted)) if source_words else None,
            same_word_order=source_words == words(extracted) if source_words else None,
            markitdown_o200k_lf=cost(extracted)["o200k_base"],
            research_quotes=" ".join(ac for ac, _ in parts.get(p, [])),
            research_citation_lines=join_numbers(citations[p]),
        )
    summary = {
        "sha256": {name: hashlib.sha256(file.read_bytes()).hexdigest()
                   for name, file in [("pdf", pdf), ("markitdown", converted), ("research", analysis)]},
        "versions": {package: version(package) for package in (
            "markitdown", "tiktoken", "pypdf", "pypdfium2", "pdfminer.six", "pdfplumber")},
        "python": sys.version.split()[0],
        "tokens": tokens, "matched_windows": measures,
        "pages": len(pages),
        "pages_with_words": sum(bool(row["reference_words"]) for row in pages),
        "text_pages_in_reference_order": sum(row["same_word_order"] is True for row in pages),
        "same_output_47_97": same_output_47_97,
        "forms": [row["page"] for row in pages if row["branch"] == "form"],
        "word_count_mismatches": [row["page"] for row in pages if row["same_word_counts"] is False],
        "word_order_mismatches": [row["page"] for row in pages if row["same_word_order"] is False],
        "inspect_for_strike": [row["page"] for row in pages if row["possible_strike_segments"]],
        "image_pages": [row["page"] for row in pages if row["images"]],
        "image_occurrences": sum(row["images"] for row in pages),
        "no_reference_words": [row["page"] for row in pages if not row["reference_words"]],
        "stories": {"total": len(stories),
                    **{k: sum(bool(words(s)) and sequence(s) in stream for _, s in stories)
                       for k, stream in all_words.items()}},
        "ac": {"report_groups": len(acs), "fragments_verified_in_pypdf": sum(map(len, parts.values())),
               "pages_with_quotes": len(parts),
               "multi_page_groups": sum(" " in row["quoted_pages"] for row in acs),
               "markitdown_groups_strict": sum(not r["markitdown_strict_miss"] for r in acs),
               "markitdown_groups_word_order": sum(not r["markitdown_word_order_miss"] for r in acs),
               "markitdown_fragment_order": sum(len(row["quoted_pages"].split()) -
                                               len(row["markitdown_word_order_miss"].split()) for row in acs),
               "linked_pdf_pages_in_report": len(set(re.findall(r"\.pdf#page=(\d+)", b)))},
    }
    output.mkdir(exist_ok=False)
    save_csv(output / "page-map.csv", pages)
    save_csv(output / "ac-map.csv", acs)
    with (output / "metrics.json").open("x", encoding="utf-8", newline="\n") as out:
        json.dump(summary, out, ensure_ascii=False, indent=2)
        out.write("\n")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit("Usage: compare_frd.py PDF MARKITDOWN_MD RESEARCH_MD NEW_OUTPUT_DIR")
    main(*map(Path, sys.argv[1:]))
