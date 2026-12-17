"""On-demand tools for a Markdown vault. No network calls or background jobs."""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
import tempfile
import unicodedata
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

DEFAULT = Path(__file__).resolve().parent / "harness-vault"
HARNESSES = "10 - Harnesses"
LOCAL = timezone(timedelta(hours=7))
INBOX, PROJECTS, AREAS, ARCHIVE = "00 - Inbox", "01 - Projects", "02 - Areas", "04 - Archives"
KNOWLEDGE, JOURNAL, TEMPLATES = "05 - Knowledge", "06 - Journal", "07 - Templates"
PERIODS = {"daily": "%Y-%m-%d", "weekly": "%G-W%V", "monthly": "%Y-%m", "yearly": "%Y"}
REPORTS = {
    "morning": ("daily", "Morning brief"),
    "evening": ("daily", "Daily review"),
    "learn": ("daily", "Review questions"),
    "week": ("weekly", "Weekly review"),
    "month": ("monthly", "Monthly review"),
}
LINK = re.compile(r"\[\[([^\[\]\n|]+)(?:\|[^\]\n]*)?\]\]")
CODE = re.compile(r"```.*?```|`[^`\n]+`|%%.*?%%", re.S)


def local(root: Path, rel: str) -> Path:
    path = root / rel
    if not path.resolve().is_relative_to(root) or path.is_symlink():
        raise ValueError(f"Đường dẫn ngoài phạm vi hoặc qua liên kết: {rel}")
    return path


def visible_files(root: Path):
    for folder, dirs, files in root.walk():
        dirs[:] = sorted(d for d in dirs if not d.startswith(".")
                         and not (folder == root and d == HARNESSES)
                         and not (folder / d).is_symlink() and not (folder / d).is_junction())
        for name in sorted(files):
            path = folder / name
            if not name.startswith(".") and not path.is_symlink():
                yield path.relative_to(root).as_posix()


def field(text: str, key: str) -> str:
    """Read the simple scalars and lists used by these templates without rewriting YAML."""
    if not text.startswith("---\n"):
        return ""
    header, end, _ = text[4:].partition("\n---")
    if not end:
        return ""
    match = re.search(rf"^{key}:[ \t]*(.*(?:\n[ \t]+- .*)*)", header, re.M)
    return match[1].strip().strip("\"'") if match else ""


def norm(text: str) -> str:
    text = unicodedata.normalize("NFD", text.casefold().replace("đ", "d"))
    return " ".join(re.findall(r"\w+", "".join(c for c in text if not unicodedata.combining(c))))


def notes(root: Path, archive=False):
    for rel in visible_files(root):
        path = Path(rel)
        if path.suffix.lower() != ".md" or path.parts[0] in {TEMPLATES, "08 - Attachments", "09 - System"}:
            continue
        if not archive and path.parts[0] == ARCHIVE:
            continue
        if rel in ("Home.md", "AGENTS.md", "Welcome.md"):
            continue
        yield rel, (root / rel).read_text(encoding="utf-8-sig")


def excerpt(line: str, terms: set[str], width=120) -> str:
    """Keep a hit visible even when it occurs at the end of a long line."""
    line = LINK.sub(lambda m: m[1] if terms.intersection(norm(m[1]).split())
                    else m[0][2:-2].rsplit("|", 1)[-1], line.strip())
    if len(line) <= width:
        return line
    # Prefer a whole sentence with the most distinct query terms.
    line = max(re.split(r"(?<=[.!?])\s+", line),
               key=lambda sentence: len(terms.intersection(norm(sentence).split())))
    if len(line) <= width:
        return line
    hit = next((m.start() for m in re.finditer(r"\w+", line) if norm(m[0]) in terms), 0)
    size = width - 2
    start = min(max(0, hit - size // 3), len(line) - size)
    end = start + size
    if start and not line[start-1].isspace() and " " in line[start:hit]:
        start = line.index(" ", start, hit) + 1
    if end < len(line) and not line[end].isspace() and " " in line[hit:end]:
        end = line.rindex(" ", hit, end)
    return ("…" if start else "") + line[start:end] + ("…" if end < len(line) else "")


def find(root: Path, query: str, archive=False, limit=None, *, brief=False):
    if limit is None:
        limit = 3 if brief else 5
    if limit < 1:
        raise ValueError("--limit phải lớn hơn 0.")
    phrase = norm(query)
    terms = set(phrase.split())
    # "khó" (hard) and "kho" (stock) fold to the same token. Prefer exact marks.
    originals = set(re.findall(r"\w+", query.casefold()))
    if not terms:
        raise ValueError("Hãy nhập từ khóa để tìm.")
    results = []
    for rel, text in notes(root, archive):
        title = norm(Path(rel).stem)
        aliases = norm(field(text, "aliases"))
        tags = norm(field(text, "tags"))
        body = norm(text)
        matched = len(terms.intersection((title + " " + body).split()))
        if not matched:
            continue
        score = sum(weight * len(terms.intersection(s.split()))
                    for weight, s in [(9, title), (6, aliases), (3, tags), (1, body)])
        score += 15 * (phrase in title or phrase in aliases) + 5 * (phrase in body) + matched ** 2
        score += 4 * len(originals.intersection(re.findall(r"\w+", (Path(rel).stem + " " + text).casefold())))
        # Return file and line so the caller can inspect the actual source.
        def relevance(pair):
            s = norm(pair[1])
            return (phrase in s, len(terms.intersection(s.split())), not pair[1].startswith(("aliases:", "tags:")))
        lines = text.splitlines() or [""]
        number, line = max(enumerate(lines, 1), key=relevance)
        score += 2 * relevance((number, line))[1]
        if brief:
            # Prefer matching prose over YAML when both match, without changing rank.
            if lines[0] == "---" and "---" in lines[1:]:
                first = lines.index("---", 1) + 1
                if number <= first and first < len(lines):
                    candidate = max(enumerate(lines[first:], first + 1), key=relevance)
                    if relevance(candidate)[:2] >= relevance((number, line))[:2]:
                        number, line = candidate
            results.append((-score, rel, number, excerpt(line, terms), []))
            continue
        related = list(dict.fromkeys(m[1] for m in LINK.finditer(CODE.sub("", text))))
        results.append((-score, rel, number, line.strip()[:220], related[:5]))
    return sorted(results)[:limit]


def gaps(root: Path):
    """Surface concrete candidates for manual review. Never edit or join notes."""
    sources = defaultdict(list)
    connections = {}
    for rel, text in notes(root):
        if Path(rel).parts[0] not in (KNOWLEDGE, "03 - Resources"):
            continue
        clean = CODE.sub("", text)
        links = {m[1].split("#")[0] for m in LINK.finditer(clean)} - {"", "Home", Path(rel).stem}
        connections[rel] = {Path(link).name for link in links}
        source = field(text, "source")
        if source.startswith(("https://", "http://")):
            sources[source.rstrip("/")].append(rel)
        if not source and not re.search(r"\]\(https?://", clean) and field(text, "type") != "decision":
            yield f"Kiểm tra nguồn · {rel}"
        if not links:
            yield f"Chưa có liên kết sang ghi chú khác · {rel}"
        if field(text, "type") in ("concept", "lesson", "pattern") and not field(text, "review"):
            yield f"Chưa có ngày ôn · {rel}"
    for group in sources.values():
        for pos, left in enumerate(group):
            for right in group[pos+1:]:
                if Path(left).stem not in connections[right] and Path(right).stem not in connections[left]:
                    yield f"Cùng nguồn, cân nhắc liên kết · {left} | {right}"


def journal_path(root: Path, period: str, day: date) -> Path:
    stem = day.strftime(PERIODS[period])
    return local(root, f"{JOURNAL}/{period.title()}/{stem}.md")


def draft(root: Path, period: str, day: date) -> str:
    path = local(root, f"{TEMPLATES}/{period.title()}.md")
    text = path.read_text(encoding="utf-8-sig")
    for tag, value in [("date:YYYY-MM-DD", day.isoformat()), ("date", day.isoformat()),
                       ("title", day.strftime(PERIODS[period])), ("time:HH:mm", datetime.now(LOCAL).strftime("%H:%M"))]:
        text = text.replace("{{" + tag + "}}", value)
    if "{{" in text or field(text, "type") != period:
        raise ValueError(f"Kiểm tra loại và biến mẫu trong {path.name}")
    return text


def create(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8", newline="\n") as f:
        f.write(text)


def journal(root: Path, period: str, day: date):
    path = journal_path(root, period, day)
    if not path.exists():
        create(path, draft(root, period, day))
    return path


def capture(root: Path, title: str, body: str, day: date):
    title = title.strip()
    if (not title or len(title) > 120 or re.search(r'[\\/:*?"<>|#\[\]^\x00-\x1f]', title)
            or title.endswith(".") or title.startswith(".")
            or re.match(r"^(con|prn|aux|nul|com\d|lpt\d)(\.|$)", title, re.I)):
        raise ValueError("Chọn một tiêu đề ngắn, hợp lệ trên Windows.")
    if not body.strip():
        raise ValueError("Ghi chú cần có nội dung.")
    path = local(root, f"{INBOX}/{title}.md")
    text = f"---\ntype: capture\ncreated: {day}\nstatus: inbox\n---\n\n{body.strip()}\n"
    for rel in visible_files(root):
        if Path(rel).name.casefold() == path.name.casefold():
            if root / rel == path and path.read_text(encoding="utf-8") == text:
                return path
            raise ValueError(f"Đã có ghi chú cùng tên tại {rel}. Mở để đối chiếu.")
    create(path, text)
    return path


def workflow_guide(root: Path, workflow: str) -> str:
    """Read only the requested procedure from the vault's manual."""
    ids = {"morning": "01", "inbox": "02", "evening": "03", "learn": "04", "week": "05", "month": "06"}
    manual = local(root, "09 - System/Workflows.md").read_text(encoding="utf-8-sig")
    sections = re.split(r"(?m)(?=^## )", manual)
    matches = [s.strip() for s in sections if s.startswith(f"## {ids[workflow]} · ")]
    if len(matches) != 1:
        raise ValueError(f"Kiểm tra mục {ids[workflow]} trong Workflows.md.")
    return matches[0]


def context(root: Path, workflow: str, day: date):
    """Return only paths in scope. The user invokes Codex separately to read the sources."""
    if workflow == "inbox":
        for rel, text in notes(root):
            if rel.startswith(INBOX + "/") or field(text, "status") == "inbox":
                yield rel
        return
    period, heading = REPORTS[workflow]
    yield f"Đích · {journal_path(root, period, day).relative_to(root).as_posix()} → {heading}"
    start = day
    if workflow == "week":
        start = day - timedelta(days=day.weekday())
    elif workflow == "month":
        start = day.replace(day=1)
    yield f"Kỳ · {start} – {day} (UTC+7)"
    dates = [start + timedelta(days=i) for i in range((day - start).days + 1)]
    daily = {d.isoformat() for d in dates}
    weeks = {d.strftime(PERIODS["weekly"]) for d in dates}
    due = []
    for rel, text in notes(root):
        folder, name = Path(rel).parts[0], Path(rel).stem
        if workflow == "learn":
            if folder == KNOWLEDGE and field(text, "type") in ("concept", "lesson", "pattern"):
                review = field(text, "review")
                if review and review <= day.isoformat():
                    due.append((review, rel))
            continue
        if folder == PROJECTS and field(text, "status") == "active":
            yield rel
        elif folder == JOURNAL and (name in daily or (workflow == "month" and name in weeks)):
            yield rel
        elif workflow == "month" and folder == AREAS:
            yield rel
        elif workflow in ("week", "month") and folder == KNOWLEDGE and field(text, "created") in daily:
            yield rel
    if workflow == "learn":
        for review, rel in sorted(due):
            yield f"{review} · {rel}"
        if len(due) < 3:
            yield "Có thể chọn thêm ghi chú liên quan từ 05 - Knowledge."


def digest(body: str) -> str:
    return hashlib.sha256(body.encode("utf-8")).hexdigest()[:16]


def record(root: Path, workflow: str, day: date, body: str) -> Path:
    """Refresh one marked subsection only if its previous text is intact."""
    period, heading = REPORTS[workflow]
    body = body.strip().replace("\r\n", "\n")
    if not body or "%%" in body or re.search(r"^#{1,2}(?:\s|$)", body, re.M):
        raise ValueError("Nhập văn bản, danh sách hoặc tiêu đề cấp 3 trở xuống. Không dùng dấu %% trong phần này.")
    path = journal_path(root, period, day)
    original = path.read_bytes() if path.exists() else None
    text = draft(root, period, day) if original is None else original.decode("utf-8")
    eol = "\r\n" if "\r\n" in text else "\n"
    text = text.replace("\r\n", "\n")
    matches = list(re.finditer(rf"^## {re.escape(heading)}[ \t]*$", text, re.M))
    if len(matches) != 1:
        raise ValueError(f"Cần đúng một mục '## {heading}' trong {path.name}.")
    start = matches[0].end()
    end = re.search(r"^#{1,2} ", text[start:], re.M)
    section = text[start:start + end.start()] if end else text[start:]
    begin, close = f"%% sb:{workflow} ", f"%% /sb:{workflow} %%"
    block = f"{begin}{digest(body)} %%\n{body}\n{close}"
    if begin in text or close in text:
        match = re.search(re.escape(begin) + r"([0-9a-f]{16}) %%\n(.*?)\n" + re.escape(close), section, re.S)
        if (text.count(begin) != 1 or text.count(close) != 1 or not match
                or match[1] != digest(match[2])):
            raise ValueError("Phần tổng hợp đã thay đổi. Giữ nguyên và đối chiếu trong chat.")
        left, right = start + match.start(), start + match.end()
        result = text[:left] + block + text[right:]
    else:
        result = text[:start] + "\n\n" + block + "\n" + text[start:]
    if original is None:
        create(path, result)
    elif text != result:
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".sb-", delete=False) as tmp:
            tmp.write(result.replace("\n", eol).encode("utf-8"))
        pending = Path(tmp.name)
        try:
            if path.read_bytes() != original:
                raise ValueError("Tệp vừa được cập nhật trong lúc ghi. Đọc lại trước khi thử tiếp.")
            pending.replace(path)
        finally:
            pending.unlink(missing_ok=True)
    return path


def check(root: Path):
    """Check local wikilinks, including heading and Base view anchors."""
    index = defaultdict(list)
    docs, anchors = {}, {}
    # Domain repos have their own indexes, repeated basenames and template rules.
    # Resolve qualified vault links without importing domain notes into personal search.
    domains = root / HARNESSES
    if domains.is_dir() and not domains.is_symlink() and not domains.is_junction():
        for rel in visible_files(domains):
            path = f"{HARNESSES}/{rel}"
            index[path.removesuffix(".md").casefold()].append(path)
    for rel in visible_files(root):
        path = Path(rel)
        for name in {rel, path.name}:
            key = name.removesuffix(".md").casefold()
            index[key].append(rel)
        if path.suffix not in (".md", ".base"):
            continue
        text = (root / rel).read_text(encoding="utf-8-sig")
        if not text.strip():
            yield f"Tệp trống · {rel}"
        if path.suffix == ".base":
            anchors[rel] = {v.strip("\"' ") for v in re.findall(r"^\s+name:\s+(.+)$", text, re.M)}
            continue
        docs[rel] = CODE.sub("", text)
        anchors[rel] = set(re.findall(r"^#{1,6}\s+(.+?)\s*$", docs[rel], re.M))
        if path.parts[0] != TEMPLATES and re.search(r"\{\{(?:title|date|time)\b", docs[rel]):
            yield f"Biến mẫu chưa điền · {rel}"
    for key, paths in index.items():
        if "/" not in key and len(paths) > 1 and any(p in docs for p in paths):
            yield "Trùng tên · " + " | ".join(paths)
    for rel, text in docs.items():
        for m in LINK.finditer(text):
            dest, _, anchor = m[1].rstrip("\\").partition("#")
            targets = index.get(dest.removesuffix(".md").casefold(), []) if dest else [rel]
            if len(targets) != 1:
                yield f"Liên kết thiếu hoặc trùng · {rel} → {m[1]}"
            elif (anchor and targets[0] in anchors and not anchor.startswith("^")
                  and anchor not in anchors[targets[0]]):
                yield f"Thiếu mục · {rel} → {m[1]}"


def print_items(items, brief):
    shown = items[:5] if brief else items
    for item in shown:
        print(item)
    if len(items) > len(shown):
        print(f"… còn {len(items) - len(shown)} mục. Bỏ --brief để xem hết.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path, default=DEFAULT,
                        help="Thư mục Vault. Mặc định là harness-vault cạnh brain.py.")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("capture", "journal", "context", "record"):
        cmd = sub.add_parser(name)
        cmd.add_argument("--date", type=date.fromisoformat, default=datetime.now(LOCAL).date())
        if name == "capture":
            cmd.add_argument("title")
            cmd.add_argument("body", nargs="?", help="Để trống để đọc từ stdin.")
        elif name == "journal":
            cmd.add_argument("period", choices=PERIODS)
        else:
            cmd.add_argument("workflow", choices=list(REPORTS) + (["inbox"] if name == "context" else []))
            if name == "context":
                cmd.add_argument("--guide", action="store_true", help="Kèm hướng dẫn riêng cho quy trình này.")
    search = sub.add_parser("find")
    search.add_argument("query")
    search.add_argument("--archive", action="store_true")
    search.add_argument("--limit", type=int, help="Số kết quả, mặc định 5 hoặc 3 với --brief.")
    search.add_argument("--brief", action="store_true", help="Trích ngắn có đường dẫn và dòng, bỏ danh sách liên kết.")
    for name in ("check", "gaps"):
        sub.add_parser(name).add_argument("--brief", action="store_true", help="In 5 mục đầu và số còn lại.")
    args = parser.parse_args()
    root = args.vault.expanduser().resolve()
    if not (root / TEMPLATES / "Daily.md").is_file():
        raise ValueError(f"Thiếu {TEMPLATES}/Daily.md tại {root}. Kiểm tra Vault hoặc dùng --vault.")
    if args.command == "capture":
        print(capture(root, args.title, args.body if args.body is not None else sys.stdin.read(), args.date))
    elif args.command == "journal":
        print(journal(root, args.period, args.date))
    elif args.command == "context":
        if args.guide:
            print(workflow_guide(root, args.workflow), end="\n\n")
        print(*context(root, args.workflow, args.date), sep="\n")
    elif args.command == "record":
        print(record(root, args.workflow, args.date, sys.stdin.read()))
    elif args.command == "gaps":
        print_items(list(gaps(root)) or ["Không có mục cần xem theo các tiêu chí hiện tại."], args.brief)
    elif args.command == "find":
        results = find(root, args.query, archive=args.archive, limit=args.limit, brief=args.brief)
        if not results:
            print("Chưa tìm thấy. Thử một từ đồng nghĩa hoặc thêm --archive.")
        for _, rel, n, line, links in results:
            print(f"{rel}:{n}\n  {line}")
            if links:
                print("  → " + " · ".join(links))
    elif args.command == "check":
        issues = list(check(root))
        count = sum(p.endswith(".md") for p in visible_files(root))
        print(f"{count} Markdown · {len(issues)} cảnh báo")
        print_items(issues, args.brief)
        return int(bool(issues))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
