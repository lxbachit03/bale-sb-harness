#!/usr/bin/env python3
"""Read-only Harness drift check.

Usage (from any directory):
    python -I .agents/skills/harness-check/scripts/harness_check.py
        [--quick] [--requirements] [--root PATH]
        [--formal [--full] [--baseline FILE]]
        [--session [--model ID] [--host claude|claude-other|agy|other] [--intent WORKFLOW]...]
    ... harness_check.py --findings < findings.txt
    ... harness_check.py --next-id KIND [--slug SLUG]
    ... harness_check.py --record harness-improvements/<record>.md
    ... harness_check.py --ticket PATH [--check-resolution] [--root PATH]
    ... harness_check.py --prd PATH [--root PATH]
    ... harness_check.py --domain [--since REV | --changed PATH ...] [--root PATH]

--findings      check review finding lines read from stdin instead of the
                repository: each "- " line must have the improve-harness shape
                and its quote must match the cited file line

--next-id KIND  run only the ids check, then print the next ID, the
                Asia/Bangkok CREATED date and, with --slug, a free file name
                for a new resource of that creation kind

--record PATH   check one improvement record: metadata and name, template
                sections, README entry, STATUS against its decision, and the
                hashes of each ~/.harness-backup/<stamp>/ folder it names

--ticket PATH   check one ticket folder or ticket.md and its Definition of Done
--prd PATH      compare PRD research reports and questions in one ticket folder
--domain        check domain records and select claims to review for local changes
--since REV     include committed changes from REV to HEAD
--changed PATH  use explicit repository-relative paths instead of Git
--check-resolution  apply resolution checks before changing the ticket status

--quick         run only INDEX's session-start alignment check
--formal        add evidence status and check personal data exposure to Git, without running provers
--full          with --formal, list all checks including current successes
--baseline FILE with --formal, also show impact since a registry --json report
--requirements  also print docs/raw-requirements/ as indented text for the
                agent's requirement comparison
--root PATH     check another checkout (default: the repository that holds
                this script)
--json          emit one versioned report on stdout, including on drift or error
--session       also print the files INDEX's Session retrieval selects for
                --model (exact model+effort identifier) and --host; it lists
                reads and does not change the result
--intent        include coding or prd-research dispatch guidance, repeat for both

The script only reads files and writes only to stdout. Every row line and the
RESULT line come first, then each row's items; redirect a full run to a file
when its items may be long.
Exit code: 0 clean, 1 drift found, 2 error or incomplete formal evidence.
Every check names its rule and owner. Formal status reads existing evidence.
No check establishes business facts or interprets requirements.
"""

import argparse
import datetime
import hashlib
import itertools
import json
import os
import re
import runpy
from pathlib import Path
import subprocess
import sys
import urllib.parse
from collections import Counter
from html.parser import HTMLParser

# Paths that exist only in the base Harness repository; a consumer repository receives
# docs-harness/, AGENTS.md and the skills, so links into these are expected to miss there.
BASE_ONLY_ROOTS = ("harness-improvements", "docs/raw-requirements", "docs/tools", "Lessons", "R&D")
BASE_ONLY_SHOWN = 3  # examples listed in a base-only info row

INDEX_RULE = "docs-harness/INDEX.md > Session retrieval"
IDENTITY_RULE = "docs-harness/templates/README.md > Immutable identity"
METADATA_RULE = "docs-harness/templates/README.md > Common metadata"
TICKET_RULE = "docs-harness/tickets/README.md > Work and lifecycle"
DOD_RULE = "docs-harness/tickets/README.md > Ticket DoD"
PRD_RULE = "docs-harness/tickets/README.md > PRD report consistency"
DOMAIN_RULE = "docs-harness/domain/README.md > Capture and layout"
FRESHNESS_RULE = "docs-harness/domain/README.md > Freshness after changes"
AGENTS_RULE = "AGENTS.md > Length of this file"
ENTRY_RULE = "docs-harness/templates/README.md > Routing and proof"
GUIDE_TREES = ("layers", "claude-instructions", "agy-instructions")
LINK_RULE = "docs-harness/templates/README.md > Routing and proof"
MIRROR_RULE = "docs/tools/claude/README.md > 7.1"
FORMAL_RULE = "docs-harness/formal-verification/README.md > Harness status"
README_RULE = "docs/raw-requirements/skills/init-harness-repo.json > Yêu cầu 1.6"
BASE_REVISION_RULE = ".agents/skills/harness-retro/LOOP.md > 5. Sync to the consumer"
FINDING_RULE = ".agents/skills/improve-harness/SKILL.md > 1. Preserve the baseline"
REQUIREMENTS_RULE = "docs/raw-requirements/README.md > JSON format"

PRIORITIES = ("[CRITIAL]", "[MEDIUM]", "[NORMAL]")
REQUIRED_FIELDS = ("ID", "PRIORITY", "TITLE", "CREATED", "STATUS", "REFERENCES")
# mock-sources/ holds git-ignored clones of other projects for replays.
PRIVATE_REGISTRY = "docs-harness/formal-verification/local"
PRIVATE_RUNTIME = "docs-harness/runtime-verification/local"
OLD_REGISTRY = "formal-verification"
SKIPPED_DIRS = (".claude/skills", "docs-harness/templates", "mock-sources", PRIVATE_REGISTRY, PRIVATE_RUNTIME)
VAULT_TEMPLATE_GLOB = "harness-vault/10 - Harnesses/*/docs-harness/templates"

FENCE_RE = re.compile(r"^\s*(```|~~~)")
INLINE_CODE_RE = re.compile(r"(`+)(.+?)\1")
LINK_RE = re.compile(r"\]\((<[^>\n]*>|[^)\s]+)(?:\s+\"[^\"\n]*\")?\)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$")
ANCHOR_ATTR_RE = re.compile(r"""\b(?:id|name)\s*=\s*["']([^"']+)["']""")
SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
FIELD_RE = re.compile(r"^([A-Z]+):\s*(.*)$")
FRONT_MATTER_RE = re.compile(r"\A\ufeff?---[ \t]*\n(.*?)^---[ \t]*$", re.M | re.S)
TICKET_STATES = {"active": ("intake", "ready", "in-progress", "blocked", "resolved"),
                 "completed": ("completed",)}
DOD_OUTCOMES = ("answered", "answered-from-evidence", "done", "waived", "defaulted")
ID_RE = re.compile(r"^#(\d{3,})_([A-Z][A-Z_]*)_(\d{4})$")
DATE_RE = re.compile(r"^\d{4}-(\d{2})-(\d{2})$")
INDEX_ENTRY_RE = re.compile(
    "^- \\[[^\\]]*\\]\\(([^)\\s]+)\\)\\s*—\\s*`(#\\d{3,}_[A-Z][A-Z_]*_\\d{4})`,"
    "\\s*`PRIORITY:\\s*(\\[[A-Z]+\\])`")
# A review finding: - `source` — "quote" — proposal (em dash, en dash or hyphen).
FINDING_RE = re.compile(
    r'^- `(?P<src>[^`]+)`\s+[—–-]+\s+"(?P<quote>.+?)"\s+[—–-]+\s+(?P<proposal>\S.*)$')
SOURCE_LINE_RE = re.compile(r"^(?P<path>.+?):(?P<start>\d+)(?:-(?P<end>\d+))?$")
ELLIPSIS_RE = re.compile(r"\s*(?:…|\.\.\.)\s*")
TREE_LINE_RE = re.compile(
    "^((?:│   |    )*)(?:├── |└── )(.+?)\\s*$")
STEP_RE = re.compile(r"^(\d+)\.\s+(.*)$")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
RECORD_NAME_RE = re.compile(r"^\d{4}-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
SECTION_RE = re.compile(r"^## (.+?)\s*$", re.M)
BACKUP_RE = re.compile(r"~/\.harness-backup/(\d{8}-\d{4})")
RECORD_RULE_1 = ".agents/skills/improve-harness/SKILL.md > 1. Preserve the baseline"
RECORD_RULE_2 = ".agents/skills/improve-harness/SKILL.md > 2. Change the owning contract"
RECORD_RULE_4 = ".agents/skills/improve-harness/SKILL.md > 4. Decide and report"
# Asia/Bangkok has no daylight saving time; a fixed offset needs no zone data.
BANGKOK = datetime.timezone(datetime.timedelta(hours=7))
# Creation kinds (templates/README.md > Immutable identity) and where each is created.
NEXT_ID_FOLDERS = {
    "IMPROVE_HARNESS": ("harness-improvements",),
    "CONSTRAINTS": ("docs-harness/harness-constraints", "docs-harness/project-constraints",
                    "docs-harness/proposed-constraints"),
    "DOMAIN_UNCERTAIN": ("docs-harness/domain",),
    "DOMAIN_CONFIRMED": ("docs-harness/domain",),
    "PLAN": ("docs-harness/plans/active",),
}
CHECKBOX_RE = re.compile(r"^\s*- \[([ xX])\]\s+(.*)$")


def key(path):
    """Comparable form of a path (case-insensitive where the OS is)."""
    return os.path.normcase(os.path.abspath(path))


def read_bytes(path):
    with open(path, "rb") as handle:
        return handle.read()


def strip_code(text, inline=True):
    """Blank fenced blocks (and inline code spans) while keeping line count."""
    lines, fence = [], None
    for line in text.split("\n"):
        match = FENCE_RE.match(line)
        if match:
            if fence is None:
                fence = match.group(1)
            elif match.group(1) == fence:
                fence = None
            lines.append("")
        elif fence is not None:
            lines.append("")
        else:
            lines.append(INLINE_CODE_RE.sub(" ", line) if inline else line)
    return "\n".join(lines)


def heading_slugs(heading, seen):
    """GitHub-style anchor for a heading, plus an underscore-free variant."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[`*~]", "", text)
    base = re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")
    count = seen[base]
    seen[base] += 1
    slug = base if count == 0 else "%s-%d" % (base, count)
    return {slug, slug.replace("_", "")}


def metadata_header(text):
    return re.split(r"^## ", text, maxsplit=1, flags=re.M)[0]


def metadata(text):
    """Fields such as ID or STATUS written before the first level-two heading."""
    head = metadata_header(text)
    fields = {}
    for line in head.split("\n"):
        match = FIELD_RE.match(line.strip())
        if match:
            name, value = match[1], match[2].strip()
            if name == "TAG" and name in fields:
                fields[name] += " " + value
            else:
                fields.setdefault(name, value)
    return fields


def reference_block(head):
    """Keep the original block for Domain impact and ordered values for session reads."""
    refs = re.search(r"^REFERENCES:[ \t]*(.*(?:\n(?:[ \t]+|[-*] ).*)*)", head, re.M)
    block = refs[1].strip() if refs else ""
    return block, [re.sub(r"^[-*]\s+", "", line.strip()) for line in block.splitlines()]


def section(text, title, flags=0):
    """Body of the level-two section with this title, or an empty string."""
    match = re.search(r"^## %s\s*$(.*?)(?=^## |\Z)" % re.escape(title), text, re.M | re.S | flags)
    return match.group(1) if match else ""


def ticket_folders(base):
    """Discover workspaces, including batch children. Attachments are not tickets."""
    def unreadable(error):
        raise error

    if not os.path.isdir(base):
        return
    for folder, dirs, files in os.walk(base, onerror=unreadable):
        if folder != base and ("ticket.md" in files or "ticket-DoD.md" in files or "decision" in dirs):
            yield folder
        # Some older containers have their own ticket.md as well as child tickets.
        dirs[:] = sorted(d for d in dirs if d not in ("docs", "decision", ".git"))


def ticket_header(text, where="", problems=None):
    """Read only the ticket template's scalar fields from front matter."""
    front = FRONT_MATTER_RE.match(text)
    if not front:
        return {}
    fields = {}
    for field, value in re.findall(r"^(ticket_id|title|status|created|source|owner):[ \t]*(.*)$", front[1], re.M):
        if field in fields and problems is not None:
            problems.append(f"{where}: duplicate front matter field {field}")
        fields[field] = value.strip().strip("\"'")
    return fields


def valid_date(value):
    try:
        return bool(DATE_RE.fullmatch(value) and datetime.date.fromisoformat(value))
    except ValueError:
        return False


def filled(value):
    """Discard blank text, bare checkboxes and unfilled template prompts."""
    value = re.sub(r"^\s*[-*] +\[[ xX]\] *", "", value).strip()
    return bool(value and not (value.startswith("<") and value.endswith(">")))


DOMAIN_FOLDER = re.compile(r"(\d{4})-[a-z0-9]+(?:-[a-z0-9]+)*")
DOMAIN_KINDS = ("DOMAIN_UNCERTAIN", "DOMAIN_CONFIRMED")
DOMAIN_REFERENCE = re.compile(r"(?<!\w)#\d{3,}_[A-Z][A-Z_]*_\d{4}\b")
FRESHNESS_FIELDS = ("Last validated", "Validation scope", "Freshness", "Validation result", "Changed sources")


def domain_metadata(text, name, folder, problems):
    """The ID records creation. Current confirmation comes only from the two classifications."""
    head = metadata_header(text)
    fields = metadata(head)
    counts = Counter(m[1] for line in head.splitlines() if (m := FIELD_RE.match(line.strip())))
    for field in REQUIRED_FIELDS:
        if counts[field] != 1 or (field != "REFERENCES" and not filled(fields.get(field, ""))):
            problems.append(f"{name}: expected one populated {field} field")
    tags = fields.get("TAG", "")
    tokens = re.findall(r"\[([A-Z_]+)\]", tags)
    if (not re.fullmatch(r"\[[A-Z_]+\](?:[,\s]*\[[A-Z_]+\])*", tags)
            or tokens.count("DOMAIN") != 1 or len(tokens) != 2
            or tokens.count("CONFIRMED") + tokens.count("UNCERTAIN") != 1):
        problems.append(f"{name}: expected [DOMAIN] and exactly one [CONFIRMED] or [UNCERTAIN], got {tags!r}")
    ident = ID_RE.fullmatch(fields.get("ID", ""))
    created = fields.get("CREATED", "")
    match = DOMAIN_FOLDER.fullmatch(folder)
    if not match:
        problems.append(f"{name}: expected <MMDD>-<lowercase-kebab-case-name>/README.md")
    if not ident or ident[2] not in DOMAIN_KINDS:
        problems.append(f"{name}: expected a DOMAIN_UNCERTAIN or DOMAIN_CONFIRMED creation ID")
    if not valid_date(created):
        problems.append(f"{name}: invalid CREATED date {created!r}")
    elif any(day != created[5:7] + created[8:] for day in (match and match[1], ident and ident[3]) if day):
        problems.append(f"{name}: folder, ID and CREATED must agree on MMDD")
    if fields.get("PRIORITY") not in PRIORITIES:
        problems.append(f"{name}: invalid PRIORITY")

    references, values = reference_block(head)
    if not values or any(not filled(v) or v.lower() in ("none", "tbd", "n/a", "-") for v in values):
        problems.append(f"{name}: supply concrete REFERENCES")
    for heading in ("Domain Statement", "Evidence/Authority", "Confidence", "Open Questions"):
        if not filled(section(text, heading)):
            problems.append(f"{name}: missing or empty ## {heading}")
    return fields, references, section(text, "Evidence/Authority")


def domain_freshness(text, name, fields, problems):
    """Validate the recorded review separately from any newly detected source overlap."""
    if SECTION_RE.findall(text).count("Freshness") != 1:
        problems.append(f"{name}: expected one ## Freshness section")
        return
    body = section(text, "Freshness")
    review = {}
    for label in FRESHNESS_FIELDS:
        values = re.findall(rf"^{label}:[ \t]*(.*)$", body, re.M)
        if (len(values) != 1 or not filled(values[0]) or
                (label != "Changed sources" and values[0].strip().lower() in ("none", "tbd", "n/a"))):
            problems.append(f"{name}: expected one populated {label} field")
        else:
            review[label] = values[0].strip()
    date = review.get("Last validated")
    if date and (not valid_date(date) or date < fields.get("CREATED", "")):
        problems.append(f"{name}: invalid Last validated date or earlier than CREATED: {date}")
    state, status = review.get("Freshness"), fields.get("STATUS")
    if (state, status) not in (("CURRENT", "active"), ("STALE", "needs-review")):
        problems.append(f"{name}: got {status}/{state or 'unknown'}, expected active/CURRENT or needs-review/STALE")
    elif state == "STALE":
        result = review.get("Validation result", "see ## Freshness")
        problems.append(f"{name}: recorded STALE ({date or 'unknown date'}) — {result[:180]}")


def domain_git_paths(root, since):
    """Keep both sides of renames and changes that cancel between the index and worktree."""
    def git(*args):
        command = ["git", "--no-optional-locks", "-C", root, *args]
        proc = subprocess.run(command, capture_output=True, timeout=30)
        if proc.returncode:
            raise ValueError(proc.stderr.decode("utf-8", "replace").strip() or "Git failed")
        return proc.stdout

    if git("rev-parse", "--show-prefix").strip():
        raise ValueError("run the comparison at the Git root")
    diff = ("diff", "--no-ext-diff", "--no-textconv", "--no-renames", "--name-only", "-z")
    groups = []
    if since is not None:
        commit = git("rev-parse", "--verify", "--end-of-options", since + "^{commit}").decode().strip()
        groups.append(git(*diff, commit, "HEAD", "--"))
    groups.extend((git(*diff, "--cached", "--"), git(*diff, "--"),
                   git("ls-files", "--others", "--exclude-standard", "-z", "--")))
    return {os.fsdecode(p) for group in groups for p in group.split(b"\0") if p}


def check_ticket_evidence(text, name, problems, review):
    """Find actual headings outside code blocks, retaining command output as evidence."""
    raw = text.split("\n")
    sections = {"Acceptance Criteria": [], "Validation": []}
    heading = None
    unchecked = []
    for n, visible in enumerate(strip_code(text, inline=False).split("\n")):
        if visible.startswith("## "):
            heading = visible[3:].strip()
        elif heading in sections and not FENCE_RE.match(raw[n]):
            sections[heading].append(raw[n])
            if heading == "Acceptance Criteria" and re.match(r"^\s*[-*] +\[ \]", visible):
                unchecked.append(str(n + 1))
    for heading, lines in sections.items():
        value = "\n".join(lines).strip()
        if not filled(value) or value.lower().rstrip(".") in ("tbd", "todo", "none", "pending", "n/a"):
            problems.append(f"{name}: missing or empty ## {heading}")
    if unchecked:
        review.append(f"{name}:{', '.join(unchecked)}: unchecked criteria, review scope and acceptance evidence")


def bullet_fields(text, where, problems):
    """Read template bullets and continuations without treating prose as fields."""
    fields = {}
    field = None
    for line in text.splitlines():
        match = re.match(r"^[-*] +([A-Za-z][ A-Za-z-]*):[ \t]*(.*)$", line.replace("**", ""))
        if match:
            field = match[1].lower()
            if field in fields:
                problems.append(f"{where}: duplicate {match[1]}")
            fields[field] = match[2].strip().strip("`")
        elif field and line.startswith(("  ", "\t")):
            fields[field] += " " + line.strip()
        else:
            field = None
    return fields


def check_dod(text, name, final, resolving, problems, review, data):
    """Check one DoD. An open item is normal during work, a required one blocks resolution."""
    lines = strip_code(text, inline=False).splitlines()
    headings = [(n, s.strip()) for n, s in enumerate(lines) if re.match(r"^ {0,3}#{2,3} +", s)]
    sections, seen = set(), set()
    group = None
    empty = any(s.strip().strip("`") == "Nothing awaiting the User." for s in lines)
    pending = {"required": [], "optional": []}
    defaulted = []
    items = []
    locations = []
    open_items = 0
    for i, (start, heading) in enumerate(headings):
        where = f"{name}:{start + 1}"
        if heading.startswith("## "):
            group = heading[3:].strip().lower()
            if group in sections:
                problems.append(f"{where}: repeated {heading}")
            sections.add(group)
            continue
        item = re.fullmatch(r"### +(U[0-9]+)\b[ \t—–:-]+([^ \t—–:-].*)", heading)
        if not item or group not in ("open", "closed"):
            problems.append(f"{where}: expected ### U<number> and title under ## Open or ## Closed")
            continue
        uid = item[1]
        locations.append({"id": uid, "line": start + 1, "section": group})
        where += " " + uid
        if uid in seen:
            problems.append(f"{where}: duplicate DoD ID")
        seen.add(uid)
        end = headings[i + 1][0] if i + 1 < len(headings) else len(lines)
        fields = bullet_fields("\n".join(lines[start + 1:end]), where, problems)
        items.append((where, group, item[2], fields))
        if not filled(item[2]) or fields.get("kind") not in ("question", "action"):
            problems.append(f"{where}: supply a title and Kind question or action")
        priority = fields.get("priority")
        if group == "open":
            open_items += 1
            if fields.get("status") in DOD_OUTCOMES:
                problems.append(f"{where}: closed Status under Open")
            if priority not in pending:
                problems.append(f"{where}: expected Priority required or optional")
            else:
                pending[priority].append(uid)
            required = ["needed", "blocks", "options"]
            if priority == "optional":
                required.append("default")
            date = "asked"
        else:
            outcome = fields.get("status")
            if outcome not in DOD_OUTCOMES:
                problems.append(f"{where}: invalid or missing closed Status")
            if outcome == "defaulted" and priority == "required":
                problems.append(f"{where}: a required item cannot be defaulted")
            elif outcome == "defaulted":
                defaulted.append(uid)
            required = ["answer", "applied in"]
            date = "closed"
        missing = [k.title() for k in required if not filled(fields.get(k, ""))]
        if missing:
            problems.append(f"{where}: missing " + ", ".join(missing))
        if not valid_date(fields.get(date, "")):
            problems.append(f"{where}: expected {date.title()} date YYYY-MM-DD")

    if empty and open_items:
        problems.append(f"{name}: open items contradict 'Nothing awaiting the User.'")
    if not empty and not open_items:
        problems.append(f"{name}: list open items or state 'Nothing awaiting the User.'")
    if pending["required"]:
        row = f"{name}: open required (blocks resolution): " + ", ".join(pending["required"])
        (problems if final or resolving else review).append(row)
    if pending["optional"]:
        row = f"{name}: open optional (record defaults at resolution): " + ", ".join(pending["optional"])
        (problems if final else review).append(row)
    if defaulted:
        review.append(f"{name}: defaulted: " + ", ".join(defaulted))
    data.setdefault("dod", []).append({"path": name, "open": pending, "defaulted": defaulted,
                                       "locations": locations})
    return items


# PRD reports: an entry is defined by a heading, not by mentions in prose,
# code examples, filter controls, the BA's quoted text or reverse indexes.
PRD_ID = r"(?:AC|Q)(?:\d+|[-.][A-Za-z0-9]+)(?:[-.][A-Za-z0-9]+)*"
PRD_IDS = re.compile(rf"(?<![\w.-]){PRD_ID}(?![\w-])", re.I)
PRD_LINK = re.compile(r"\[([^\]\n]*)" + LINK_RE.pattern)
PRD_STATUS = {"pending": "pending", "answered": "answered",
              "chờ trả lời": "pending", "đã trả lời": "answered"}


def prd_entry(heading, where, problems, entries):
    match = PRD_IDS.match(heading.strip())
    if not match:
        return None
    ident = match[0].upper()
    if ident in entries:
        problems.append(f"{where}: duplicate {ident}, first at {entries[ident]['where']}")
    entry = {"where": f"{where} {ident}", "id": ident, "refs": set(), "quotes": [], "inline": {}, "targets": [],
             "status": "", "question": "", "answer": ""}
    entries[ident] = entry
    return entry


def prd_field(entry, line, problems):
    """Read visible question fields in the report language or with stable English labels."""
    if not entry["id"].startswith("Q"):
        return
    label, _, value = line.partition(":")
    field = {"status": "status", "trạng thái": "status", "question": "question",
             "câu hỏi": "question", "answer": "answer", "trả lời": "answer",
             "câu trả lời": "answer"}.get(label.strip().casefold())
    if not field:
        return
    value = " ".join(value.split())
    if field == "status":
        value = PRD_STATUS.get(value.casefold().rstrip("."), "")
    if entry[field]:
        problems.append(f"{entry['where']}: duplicate {field}")
    entry[field] = value


def prd_link(entry, label, href, problems):
    """An AC points to each question. A question can list example ACs only."""
    entry["targets"].append(href)
    label, fragment = label.strip().upper(), href.lstrip("#").upper()
    if not (PRD_IDS.fullmatch(label) or (href.startswith("#") and PRD_IDS.fullmatch(fragment))):
        return
    if not PRD_IDS.fullmatch(label) or href != "#" + label.lower():
        problems.append(f"{entry['where']}: inconsistent report link {label} -> {href}")
        return
    if entry["id"].startswith("AC") != label.startswith("AC"):
        if label in entry["refs"]:
            problems.append(f"{entry['where']}: repeated link to {label}")
        entry["refs"].add(label)


def prd_inline(entry, label, rest):
    """Capture a labeled copy of the question beside its AC."""
    state, _, question = rest.lstrip(" —–-·:").partition(":")
    state = PRD_STATUS.get(state.strip().casefold())
    if state and label.upper() in entry["refs"]:
        entry["inline"][label.upper()] = (state, " ".join(question.split()))


def prd_markdown(text, path, problems):
    """Keep one-based entry bounds and non-code links for scoped PDF evidence."""
    entries = {}
    entry = fence = anchor = None
    for n, line in enumerate(text.splitlines(), 1):
        if fence:
            if re.fullmatch(re.escape(fence[0]) + "{%d,}" % len(fence), line.strip()):
                if entry:
                    entry["end"] = n
                if entry and entry["id"].startswith("AC"):
                    entry["quotes"].append("\n".join(quote))
                fence = None
            else:
                quote.append(line)
            continue
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if marker:
            fence, quote = marker[1], []
            continue
        clean = INLINE_CODE_RE.sub("", line)
        for attr in ANCHOR_ATTR_RE.findall(clean):
            if PRD_IDS.fullmatch(attr):
                if anchor:
                    problems.append(f"{path}:{n}: unused anchor #{anchor}")
                anchor = attr
        heading = HEADING_RE.match(line)
        if heading:
            entry = prd_entry(heading[1].replace("**", "").strip("`"), f"{path}:{n}", problems, entries)
            if entry:
                entry.update(start=n, end=n)
            if entry and anchor != entry["id"].lower():
                problems.append(f"{entry['where']}: expected anchor #{entry['id'].lower()} before heading")
            anchor = None
        elif entry:
            if line.strip() and not anchor:
                entry["end"] = n
            prd_field(entry, line.replace("**", ""), problems)
            for link in PRD_LINK.finditer(clean):
                prd_link(entry, link[1], link[2].strip("<>"), problems)
                if entry["id"].startswith("AC"):
                    prd_inline(entry, link[1], clean[link.end():].replace("**", ""))
    if fence:
        problems.append(f"{path}: unclosed fence")
    if anchor:
        problems.append(f"{path}: unused anchor #{anchor}")
    return entries


class PrdHTML(HTMLParser):
    """Read static cards only. Never run the report or load linked assets."""
    def __init__(self, text, path, problems):
        super().__init__()
        self.entries, self.problems, self.path = {}, problems, path
        self.card = self.entry = self.field = self.label = None
        self.inline = []
        self.feed(text)
        self.close()
        if self.card is not None:
            problems.append(f"{self.where}: unclosed article")

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "article":
            if self.card is not None:
                self.problems.append(f"{self.where}: nested article")
            self.where = f"{self.path}:{self.getpos()[0]}"
            self.card, self.entry, self.field = attrs, None, None
        elif self.card is not None:
            if self.field == "pre":
                self.problems.append(f"{self.where}: escape markup inside the BA quote")
            elif tag == "a":
                self.finish_inline()
                self.href, self.label = attrs.get("href") or "", []
            elif self.field is None and (tag in ("pre", "p", "li") or re.fullmatch("h[1-6]", tag)
                                         or tag == "span" and {"tag", "status"}.intersection(
                                             (attrs.get("class") or "").split())):
                self.finish_inline()
                self.field, self.content = tag, []

    def handle_data(self, data):
        if self.card is not None:
            if self.field:
                self.content.append(data)
            if self.label is not None:
                self.label.append(data)
            if self.inline:
                self.inline.append(data)

    def finish_inline(self):
        if self.inline:
            prd_inline(self.entry, self.inline[0], "".join(self.inline[1:]))
            self.inline = []

    def handle_endtag(self, tag):
        if self.card is None:
            return
        if tag in ("article", "li", "p", "div"):
            self.finish_inline()
        if tag == "article":
            if not self.entry and ("data-ac" in self.card or PRD_IDS.fullmatch(self.card.get("id") or "")):
                self.problems.append(f"{self.where}: missing AC or question heading")
            self.card = self.entry = self.field = self.label = None
        elif tag == "a" and self.label is not None:
            if self.entry:
                label = "".join(self.label).strip()
                prd_link(self.entry, label, self.href, self.problems)
                if self.entry["id"].startswith("AC") and label.upper() in self.entry["refs"]:
                    self.inline = [label]
            self.label = None
        elif tag == self.field:
            value, self.field = "".join(self.content), None
            if tag.startswith("h") and self.entry is None:
                self.entry = prd_entry(value, self.where, self.problems, self.entries)
                if self.entry:
                    ident = self.entry["id"]
                    if (self.card.get("id") != ident.lower()
                            or self.card.get("data-ac", ident) != ident):
                        self.problems.append(f"{self.where}: article id or data-ac disagrees with {ident}")
            elif self.entry:
                if tag == "pre":
                    self.entry["quotes"].append(value)
                elif tag in ("p", "li"):
                    prd_field(self.entry, value, self.problems)
                elif tag == "span" and value.strip().casefold() in PRD_STATUS:
                    prd_field(self.entry, "Status: " + value, self.problems)


def compare_prd(md, page, path, problems):
    """Return the Markdown question inventory and its ACs, never the reverse-index count."""
    if not any(k.startswith("AC") for k in md):
        problems.append(f"{path}: no readable AC inventory, review the source and report format")
    questions = {k: set() for k in md if k.startswith("Q")}
    for ident in sorted(md.keys() | page.keys()):
        if ident not in md or ident not in page:
            missing = "Markdown" if ident not in md else "HTML"
            problems.append(f"{(md.get(ident) or page[ident])['where']}: missing in {missing}")
            continue
        left, right = md[ident], page[ident]
        where = f"{left['where']} vs {right['where']}"
        if ident.startswith("AC"):
            if not left["quotes"] or not all(q.strip() for q in left["quotes"]):
                problems.append(f"{left['where']}: missing BA text")
            if left["quotes"] != right["quotes"]:
                problems.append(f"{where}: different BA text")
            if left["refs"] != right["refs"]:
                problems.append(f"{where}: different question links {sorted(left['refs'] ^ right['refs'])}")
        else:
            for field in ("status", "question", "answer"):
                required = field != "answer" or left["status"] == "answered"
                if left[field] != right[field] or (required and not left[field]):
                    problems.append(f"{where}: missing or different {field}")
    for entries in (md, page):
        for ident, entry in entries.items():
            for ref in sorted(entry["refs"]):
                if ref not in entries:
                    problems.append(f"{entry['where']}: unknown {ref}")
                    continue
                if ref in entry["inline"] and entry["inline"][ref] != (
                        entries[ref]["status"], entries[ref]["question"]):
                    problems.append(f"{entry['where']}: inline status or wording differs from {ref}")
                if ident.startswith("Q") and ident not in entries[ref]["refs"]:
                    problems.append(f"{entry['where']}: {ref} does not link back")
                elif entries is md and ref in questions:
                    questions[ref].add(ident)
    result = {}
    for ident, acs in questions.items():
        if not acs:
            problems.append(f"{md[ident]['where']}: no AC links to this question")
        result[ident] = (md[ident]["status"], acs)
    return result


def folder_tree(index_text):
    """Folder paths drawn in INDEX's Folder Tree block, or None if absent."""
    lines = index_text.split("\n")
    start = next((i for i, line in enumerate(lines)
                  if line.strip() == "## Folder Tree"), None)
    if start is None:
        return None
    opened, tree, stack = False, set(), []
    for line in lines[start + 1:]:
        if FENCE_RE.match(line):
            if opened:
                break
            opened = True
            continue
        if not opened:
            if line.startswith("## "):
                return None
            continue
        match = TREE_LINE_RE.match(line)
        if not match or not match.group(2).endswith("/"):
            continue
        depth = len(match.group(1)) // 4
        stack = stack[:depth] + [match.group(2)[:-1]]
        tree.add("/".join(stack))
    return tree if opened else None


def tree_files(base):
    files = {}
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = sorted(
            d for d in dirnames if d not in ("__pycache__", "node_modules", ".tools"))
        for name in filenames:
            path = os.path.join(dirpath, name)
            files[os.path.relpath(path, base).replace(os.sep, "/")] = path
    return files


def requirement_lines(node, depth=0):
    title = str(node.get("title", "")).strip()
    text = str(node.get("text", "")).strip().replace("\n", " ¶ ")
    yield "  " * depth + "- " + title + (": " + text if text else "")
    for child in node.get("children") or []:
        for line in requirement_lines(child, depth + 1):
            yield line


NEXT_ACTION = {
    "folder-tree": "Compare the listed folders with INDEX before editing the tree.",
    "folder-readmes": "Check the folder owner and manifest exemption before adding a README.",
    "routing": "Locate the resource and its classification route in INDEX or the linked folder guide.",
    "agents-length": "Ask the User whether to move the AGENTS.md rules into project-constraints.",
    "guide-routes": "Check the guide's route from INDEX or its owner README and its return link.",
    "index-links": "Verify the target path and anchor from INDEX.",
    "index-entries": "Compare each entry with its canonical ID and priority.",
    "links": "Verify the target and branch from the cited source location.",
    "ids": "Resolve the collision or date discrepancy without renumbering existing resources.",
    "metadata": "Compare the record with its template and the applicable lifecycle.",
    "ticket-lifecycle": "Verify the ticket identity, location and lifecycle state.",
    "ticket-records": "Inspect the named ticket records, evidence and manifest.",
    "ticket-dod": "Reconcile required questions, answers and defaults before resolution.",
    "ticket-review": "Review open items, defaults and acceptance evidence with the ticket owner.",
    "ticket-prd": "Compare the named ACs and questions with the source and DoD.",
    "prd-review": "Check skipped coverage and open User items.",
    "domain-metadata": "Check the canonical README, tags, identity and cited evidence.",
    "domain-freshness": "Revalidate the unresolved claim before relying on it.",
    "domain-impact": "Inspect the affected sources and dependent claims before changing freshness.",
    "domain-review": "Resolve evidence gaps or supply explicit changed paths.",
    "skill-mirror": "Compare both installed copies before reconciling differences.",
    "formal": "Inspect the recorded claim and prerequisites. Keep the saved result intact.",
    "formal-impact": "Review the baseline and changed inputs before reusing evidence.",
    "formal-git": "Inspect Git visibility and preserve the private data.",
    "findings": "Verify the cited lines against the source and check the finding format.",
    "arguments": "Check the options with --help.",
    "execution": "Check the input paths and reported error before retrying.",
}


def evidence_item(check, message):
    """Keep the whole finding. Only expose locations from known evidence formats."""
    path = line = None
    located = re.match(r"^([^:\n]+):(\d+)(?=[: ,])", message)
    if check == "findings":
        match = re.match(r"line (\d+):", message)
        line = int(match[1]) if match else None
    elif check == "folder-tree":
        path = "docs-harness/" + message.split(": ", 1)[1]
    elif check == "index-links":
        path = "docs-harness/INDEX.md"
    elif check == "skill-mirror":
        prefix, _, value = message.partition(": ")
        if prefix in ("only in .agents/skills", "only in .claude/skills"):
            path = prefix[len("only in "):] + "/" + value
        else:
            path = ".agents/skills/" + (value or message)
    elif check == "links" and located:
        path, line = located[1], int(located[2])
    elif message.startswith(("docs-harness/", "docs/raw-requirements/", "harness-improvements/")):
        path = re.split(r":| \(?#\d+_", message, maxsplit=1)[0]
        line = int(located[2]) if located else None
    return {"message": message, "path": path, "line": line}


class Report:
    def __init__(self):
        self.rows = []
        self.data = {}

    def add(self, status, check, owner, summary, items=()):
        self.rows.append((status, check, owner, summary, list(items)))

    def drift(self):
        return sum(1 for row in self.rows if row[0] == "drift")

    def exit_code(self):
        if any(row[0] == "error" for row in self.rows):
            return 2
        return 1 if self.drift() else 0

    def document(self, mode, root, target=None):
        code = self.exit_code()
        rows = []
        counts = dict.fromkeys(("ok", "info", "drift", "error"), 0)
        for status, check, owner, summary, items in self.rows:
            counts[status] += 1
            suggestion = None
            if status in ("drift", "error") or (status == "info" and items):
                suggestion = NEXT_ACTION.get(check, "Review the cited rule and evidence.")
            rows.append({"check": check, "status": status, "owner": owner, "summary": summary,
                         "items": [evidence_item(check, s) for s in items], "suggestion": suggestion})
        return {"version": 1, "mode": mode, "root": root.replace(os.sep, "/") if root else None,
                "target": target, "status": ("clean", "drift", "incomplete")[code], "exit": code,
                "counts": counts, "rows": rows, "data": self.data}

    def emit(self):
        """Every row line and RESULT first, then the item lists, so a host that keeps
        only the start of a long output still shows the outcome."""
        for status, check, owner, summary, items in self.rows:
            print("[%s] %s: %s (rule: %s)" % (status, check, summary, owner))
        drift = self.drift()
        if self.exit_code() == 2:
            detail = ", drift in %d check(s)" % drift if drift else ""
            print("RESULT: incomplete%s (exit 2)" % detail)
        else:
            print("RESULT: %s" % ("clean (exit 0)" if not drift
                                  else "drift in %d check(s) (exit 1)" % drift))
        for status, check, owner, summary, items in self.rows:
            if items:
                print()
                print("[%s] %s items:" % (status, check))
                for item in items:
                    print("    - " + item)


class Checker:
    def __init__(self, root):
        self.root = root
        self.harness = os.path.join(root, "docs-harness")
        self.index = os.path.join(self.harness, "INDEX.md")
        # Improvement records live at the repository root, outside docs-harness/.
        self.records = os.path.join(root, "harness-improvements")
        self._text, self._anchors, self._names = {}, {}, {}
        self._consumer = None  # cached by consumer()

    def consumer(self):
        """True in a consumer repository: git runs here and does not track
        docs-harness/INDEX.md. False in the base repository or without git."""
        if self._consumer is None:
            self._consumer = False
            try:
                inside = subprocess.run(
                    ["git", "-C", self.root, "rev-parse", "--is-inside-work-tree"],
                    capture_output=True, timeout=20)
                tracked = subprocess.run(
                    ["git", "-C", self.root, "ls-files", "--error-unmatch", "--",
                     "docs-harness/INDEX.md"], capture_output=True, timeout=20)
                self._consumer = inside.returncode == 0 and tracked.returncode != 0
            except (OSError, subprocess.SubprocessError):
                pass
        return self._consumer

    def base_only_miss(self, source, target, problem):
        """A missing link target under a base-only path, in a consumer repository."""
        if problem != "missing target" or not self.consumer():
            return False
        rel = self.rel(self.resolve(source, target)[0])
        return any(rel == r or rel.startswith(r + "/") for r in BASE_ONLY_ROOTS)

    def outside_miss(self, source, target, problem):
        """In a consumer, a missing target outside docs-harness/ linked from inside it:
        git does not track docs-harness/ there, so the file may sit on another branch."""
        if problem != "missing target" or not self.consumer():
            return False
        inside = key(self.harness) + os.sep
        return (key(source).startswith(inside)
                and not key(self.resolve(source, target)[0]).startswith(inside))

    def check_base_revision(self, report):
        """In a consumer, the base Harness revision that the last sync recorded."""
        if not self.consumer():
            return
        path = os.path.join(self.harness, ".base-revision")
        line = self.text(path).strip().split("\n")[0].strip() if os.path.isfile(path) else ""
        report.data["base_revision"] = line or None
        report.add("info", "base-revision", BASE_REVISION_RULE,
                   "base Harness revision of the last sync: %s" % line if line
                   else "base revision unknown: no docs-harness/.base-revision")

    def report_base_only(self, report, check, owner, misses):
        if misses:
            shown = misses[:BASE_ONLY_SHOWN] + (
                ["... and %d more" % (len(misses) - BASE_ONLY_SHOWN)]
                if len(misses) > BASE_ONLY_SHOWN else [])
            report.add("info", check, owner,
                       "%d link(s) into base-Harness-only paths (%s), which a consumer "
                       "repository does not receive; not drift here"
                       % (len(misses), ", ".join(BASE_ONLY_ROOTS)), shown)

    # File access -------------------------------------------------------

    def text(self, path):
        k = key(path)
        if k not in self._text:
            with open(path, encoding="utf-8", errors="replace") as handle:
                self._text[k] = handle.read().replace("\r\n", "\n")
        return self._text[k]

    def rel(self, path):
        try:
            return os.path.relpath(path, self.root).replace(os.sep, "/")
        except ValueError:  # another drive (Windows): no relative path exists
            return path.replace(os.sep, "/")

    def hrel(self, path):
        return os.path.relpath(path, self.harness).replace(os.sep, "/")

    def names(self, folder):
        k = key(folder)
        if k not in self._names:
            self._names[k] = set(os.listdir(folder))
        return self._names[k]

    def exact_case(self, path):
        """False when the path exists only through a case-insensitive file system."""
        relative = os.path.relpath(path, self.root)
        if relative.startswith(os.pardir):
            return True
        current = self.root
        for part in relative.split(os.sep):
            if part in ("", "."):
                continue
            if part not in self.names(current):
                return False
            current = os.path.join(current, part)
        return True

    # Links ---------------------------------------------------------------

    def links(self, path):
        for _, target in self.link_lines(path):
            yield target

    def link_lines(self, path):
        """(line number, target) of each link; strip_code keeps the line count."""
        for number, line in enumerate(strip_code(self.text(path)).split("\n"), 1):
            for match in LINK_RE.finditer(line):
                target = match.group(1)
                if target.startswith("<") and target.endswith(">"):
                    target = target[1:-1]
                yield number, target

    def resolve(self, source, target):
        """(destination, fragment) of a local link; None for an external one."""
        if SCHEME_RE.match(target) or target.startswith("//"):
            return None
        path_part, _, fragment = target.partition("#")
        path_part = urllib.parse.unquote(path_part)
        if not path_part:
            dest = source
        elif path_part.startswith("/"):
            dest = os.path.join(self.root, path_part.lstrip("/"))
        else:
            dest = os.path.join(os.path.dirname(source), path_part)
        return os.path.normpath(dest), urllib.parse.unquote(fragment)

    def anchors(self, path):
        k = key(path)
        if k not in self._anchors:
            found, seen = set(), Counter()
            for line in strip_code(self.text(path), inline=False).split("\n"):
                heading = HEADING_RE.match(line)
                if heading:
                    found.update(heading_slugs(heading.group(1), seen))
                for attr in ANCHOR_ATTR_RE.finditer(line):
                    found.add(attr.group(1).lower())
            self._anchors[k] = found
        return self._anchors[k]

    def local_link(self, source, target):
        """(is_local, problem); problem is None when the link resolves."""
        resolved = self.resolve(source, target)
        if resolved is None:
            return False, None
        dest, fragment = resolved
        if not os.path.exists(dest):
            return True, "missing target"
        if not self.exact_case(dest):
            return True, "letter case differs from disk"
        if fragment and os.path.isfile(dest) and dest.lower().endswith(".md"):
            if fragment.lower() not in self.anchors(dest):
                return True, "missing anchor"
        return True, None

    # Resources -----------------------------------------------------------

    def shared_folders(self):
        """Personal models and records are data outside the shared INDEX."""
        for folder, dirs, files in os.walk(self.harness):
            if self.rel(folder).casefold() + "/local" in (PRIVATE_REGISTRY, PRIVATE_RUNTIME):
                dirs[:] = [d for d in dirs if d.casefold() != "local"]
            yield folder, dirs, files

    def resources(self):
        """(path, fields) for every Markdown file with an ID line in docs-harness/
        and harness-improvements/."""
        found = []
        walks = itertools.chain(self.shared_folders(), os.walk(self.records))
        for dirpath, dirnames, filenames in walks:
            dirnames.sort()
            if key(dirpath) == key(self.harness):
                dirnames[:] = [d for d in dirnames if d != "templates"]
            for name in sorted(filenames):
                if name.endswith(".md"):
                    path = os.path.join(dirpath, name)
                    fields = metadata(self.text(path))
                    if "ID" in fields:
                        found.append((path, fields))
        return found

    def index_readmes(self):
        """docs-harness README.md files that INDEX links: the lists it routes."""
        readmes, seen = [], set()
        inside = (key(self.harness) + os.sep, key(self.records) + os.sep)
        for target in self.links(self.index):
            resolved = self.resolve(self.index, target)
            if resolved is None:
                continue
            dest = resolved[0]
            if (os.path.basename(dest) == "README.md" and os.path.isfile(dest)
                    and key(dest).startswith(inside) and key(dest) not in seen):
                seen.add(key(dest))
                readmes.append(dest)
        return readmes

    def routes(self):
        """Files INDEX links directly, and files a folder README it links links."""
        direct, via_readme = set(), set()
        for target in self.links(self.index):
            resolved = self.resolve(self.index, target)
            if resolved is not None:
                direct.add(key(resolved[0]))
        for readme in self.index_readmes():
            for target in self.links(readme):
                resolved = self.resolve(readme, target)
                if resolved is not None:
                    via_readme.add(key(resolved[0]))
        return direct, via_readme

    # Quick checks (INDEX session-start alignment) ------------------------

    def check_routing(self, report, resources):
        direct, via_readme = self.routes()
        unrouted, readme_only = [], []
        for path, fields in resources:
            label = "%s (%s)" % (self.rel(path), fields["ID"])
            if key(path) in direct:
                continue
            (readme_only if key(path) in via_readme else unrouted).append(label)
        if unrouted:
            report.add("drift", "routing", INDEX_RULE,
                       "%d resource(s) with an ID that INDEX does not route"
                       % len(unrouted), unrouted)
        else:
            report.add("ok", "routing", INDEX_RULE,
                       "all %d resources with an ID are routed" % len(resources))
        if readme_only:
            report.add("info", "routing", INDEX_RULE,
                       "%d resource(s) routed through a folder README that INDEX links"
                       % len(readme_only))

    def guide_owner(self, path):
        """Navigation is scoped to shared guides, never inferred from arbitrary artifacts."""
        rel = self.hrel(path)
        if not rel.endswith(".md") or rel == "INDEX.md":
            return None
        folder, name = os.path.split(path)
        if folder == self.harness or (name == "README.md" and os.path.dirname(folder) == self.harness):
            return self.index
        if name == "README.md":
            if self.hrel(folder) in ("plans/active", "plans/completed", "tickets/active", "tickets/completed"):
                return os.path.join(os.path.dirname(folder), "README.md")
            folder = os.path.dirname(folder)
        if rel.split("/", 1)[0] in GUIDE_TREES:
            return os.path.join(folder, "README.md")
        return None

    def check_guide_routes(self, report, resources):
        """Compare both directions, including disabled guides and deleted owner targets."""
        numbered = {path for path, _ in resources}
        owners = {}
        for folder, dirs, files in self.shared_folders():
            # Outside the guide trees, stop at the list README, before any workspaces.
            rel = self.hrel(folder)
            if folder != self.harness and rel.split("/", 1)[0] not in GUIDE_TREES:
                dirs[:] = [d for d in dirs if rel in ("plans", "tickets") and d in ("active", "completed")]
                files = [name for name in files if name == "README.md"]
            for name in files:
                if name.endswith(".md"):
                    path = os.path.join(folder, name)
                    owner = self.guide_owner(path)
                    if owner and path not in numbered:
                        owners[path] = owner

        problems, links = [], {}
        for source in sorted({self.index, *owners}):
            links[source] = set()
            for line, target in self.link_lines(source):
                resolved = self.resolve(source, target)
                if not resolved:
                    continue
                dest = resolved[0]
                if dest not in owners and dest != self.index:
                    # INDEX links have their own check. A deleted child is no longer in owners.
                    if (source != self.index and dest.startswith(self.harness + os.sep)
                            and self.guide_owner(dest) == source and not os.path.isfile(dest)):
                        problems.append(f"{self.rel(source)}:{line}: missing guide {self.rel(dest)}")
                    continue
                _, problem = self.local_link(source, target)
                if not problem:
                    links[source].add(dest)
                elif source != self.index:
                    problems.append(f"{self.rel(source)}:{line}: {target} ({problem})")

        for path, owner in sorted(owners.items()):
            if path not in links[self.index] and path not in links.get(owner, ()):
                problems.append(f"{self.rel(path)}: missing route from {self.rel(owner)}")
            if owner not in links[path] and self.index not in links[path]:
                problems.append(f"{self.rel(path)}: missing backlink to {self.rel(owner)}")
        self.record_row(report, "guide-routes", ENTRY_RULE, problems,
                        f"{len(owners)} unnumbered guides have routes and backlinks")

    def check_index_links(self, report):
        checked, problems, base_only = 0, [], []
        for target in self.links(self.index):
            is_local, problem = self.local_link(self.index, target)
            checked += is_local
            if self.base_only_miss(self.index, target, problem):
                base_only.append(target)
            elif problem:
                problems.append("%s (%s)" % (target, problem))
        if problems:
            report.add("drift", "index-links", INDEX_RULE,
                       "%d of %d local INDEX links fail" % (len(problems), checked),
                       problems)
        else:
            report.add("ok", "index-links", INDEX_RULE,
                       "%d local INDEX links resolve" % (checked - len(base_only)))
        self.report_base_only(report, "index-links", INDEX_RULE, base_only)

    def check_folder_tree(self, report):
        tree = folder_tree(self.text(self.index))
        if tree is None:
            report.add("drift", "folder-tree", INDEX_RULE,
                       "INDEX has no Folder Tree code block")
            return
        disk = set()
        for dirpath, dirnames, _ in self.shared_folders():
            for name in dirnames:
                disk.add(self.hrel(os.path.join(dirpath, name)))
        items = (["on disk, missing from Folder Tree: " + p for p in sorted(disk - tree)]
                 + ["in Folder Tree, missing on disk: " + p for p in sorted(tree - disk)])
        if items:
            report.add("drift", "folder-tree", INDEX_RULE,
                       "%d folder mismatch(es)" % len(items), items)
        else:
            report.add("ok", "folder-tree", INDEX_RULE,
                       "%d folders match the Folder Tree" % len(disk))

    def check_agents_length(self, report):
        """Count for the agent, which misses a limit it has to measure itself."""
        path = os.path.join(self.root, "AGENTS.md")
        if not os.path.isfile(path):
            return
        text = self.text(path)
        limit = re.search(r"longer than (\d+) lines", text)
        if not limit:  # The rule owns the number; without it there is nothing to check.
            return
        count = len(text.splitlines())
        if count > int(limit[1]):
            report.add("info", "agents-length", AGENTS_RULE,
                       "AGENTS.md has %d lines, over its limit of %s: in your next reply, ask the User "
                       "whether to move its rules into docs-harness/project-constraints/" % (count, limit[1]))
        else:
            report.add("ok", "agents-length", AGENTS_RULE,
                       "AGENTS.md has %d of at most %s lines" % (count, limit[1]))

    # Next identity (--next-id) -------------------------------------------

    def next_identity(self, report, resources, kind, slug):
        """Next ID, Asia/Bangkok CREATED and a free file name for a new resource."""
        numbers = [int(m.group(1)) for m in (ID_RE.match(f["ID"]) for _, f in resources) if m]
        today = datetime.datetime.now(BANGKOK).date()
        mmdd = today.strftime("%m%d")
        identity = "#%03d_%s_%s" % (max(numbers, default=0) + 1, kind, mmdd)
        report.data["next_id"] = {"id": identity, "created": today.isoformat(), "paths": []}
        lines = ["## Next resource identity (%s)" % IDENTITY_RULE,
                 "ID: " + identity,
                 "CREATED: %s (Asia/Bangkok)" % today.isoformat()]
        if not slug:
            lines.append("file: pass --slug to name the file and check that it is free")
            return lines
        if not SLUG_RE.match(slug):
            report.add("drift", "next-id", IDENTITY_RULE,
                       "slug '%s' is not lowercase-kebab-case" % slug)
            return lines
        folders = NEXT_ID_FOLDERS[kind]

        def targets(name):
            return [os.path.join(self.root, folder, name if not kind.startswith("DOMAIN")
                                 else os.path.join(name[:-3], "README.md"))
                    for folder in folders]

        def taken(path):  # a domain takes its whole <MMDD>-<name>/ folder
            return os.path.exists(os.path.dirname(path) if kind.startswith("DOMAIN") else path)

        name, suffix = "%s-%s.md" % (mmdd, slug), 1
        while any(taken(p) for p in targets(name)):
            suffix += 1
            name = "%s-%s-%d.md" % (mmdd, slug, suffix)
        wanted = targets("%s-%s.md" % (mmdd, slug))
        shown = [self.rel(p) for p in targets(name)]
        report.data["next_id"]["paths"] = shown
        lines.append("file: %s" % " or ".join(shown))
        if suffix > 1:
            report.add("drift", "next-id", IDENTITY_RULE,
                       "%s is taken; use a distinct slug or the free name above"
                       % " / ".join(self.rel(p) for p in wanted))
        else:
            report.add("ok", "next-id", IDENTITY_RULE, "file name is free")
        return lines

    # One improvement record (--record) -----------------------------------

    def check_record(self, report, path):
        """Rows for one improvement record against improve-harness's measurable rules."""
        text, name = self.text(path), self.rel(path)
        fields = metadata(text)
        problems = []
        if key(os.path.dirname(path)) != key(self.records):
            problems.append("not directly in harness-improvements/")
        if not RECORD_NAME_RE.match(os.path.basename(path)):
            problems.append("file name is not MMDD-lowercase-kebab-case.md")
        missing = [f for f in REQUIRED_FIELDS if f not in fields]
        if missing:
            problems.append("missing field(s): " + ", ".join(missing))
        match = ID_RE.match(fields.get("ID", ""))
        if "ID" in fields and not (match and match.group(2) == "IMPROVE_HARNESS"):
            problems.append("ID %s is not #<sequence>_IMPROVE_HARNESS_<MMDD>" % fields["ID"])
        if fields.get("TAG") != "[IMPROVE_HARNESS]":
            problems.append("TAG is %s, not [IMPROVE_HARNESS]" % fields.get("TAG", "missing"))
        if "PRIORITY" in fields and fields["PRIORITY"] not in PRIORITIES:
            problems.append("PRIORITY %s is not one of %s" % (fields["PRIORITY"], ", ".join(PRIORITIES)))
        self.record_row(report, "record-metadata", RECORD_RULE_1, problems,
                        "%s: ID %s, metadata and file name follow the rules"
                        % (name, fields.get("ID")))

        template = self.text(os.path.join(self.harness, "templates", "harness-improvement.md"))
        want = SECTION_RE.findall(template)
        have = SECTION_RE.findall(strip_code(text, inline=False))
        problems = ["missing section: ## " + s for s in want if s not in have]
        if not problems and [s for s in have if s in want] != want:
            problems.append("sections out of template order: " + ", ".join(have))
        if "Objective" in have and "Purposes" in have and \
                have.index("Purposes") != have.index("Objective") + 1:
            problems.append("## Purposes is not directly after ## Objective")
        if "Purposes" in have and not any(
                CHECKBOX_RE.match(line) for line in section(text, "Purposes").split("\n")):
            problems.append("## Purposes has no - [ ] or - [x] item")
        self.record_row(report, "record-sections", RECORD_RULE_1, problems,
                        "%d template sections in order; Purposes follows Objective with a checklist"
                        % len(want))

        readme = os.path.join(self.records, "README.md")
        entries = []
        for line in self.text(readme).split("\n"):
            entry = INDEX_ENTRY_RE.match(line.strip())
            if entry and key(os.path.join(self.records, urllib.parse.unquote(entry.group(1)))) \
                    == key(path):
                entries.append(entry)
        if len(entries) != 1:
            problems = ["listed %d times in harness-improvements/README.md, expected once"
                        % len(entries)]
        else:
            problems = ["README entry has %s %s, file has %s" % (label, got, fields.get(field))
                        for label, field, got in (("ID", "ID", entries[0].group(2)),
                                                  ("PRIORITY", "PRIORITY", entries[0].group(3)))
                        if got != fields.get(field)]
        self.record_row(report, "record-listed", RECORD_RULE_1, problems,
                        "listed once in harness-improvements/README.md with its ID and PRIORITY")

        status, decision = fields.get("STATUS", ""), section(text, "Decision and Result").strip()
        pending = "pending" in decision.lower()
        if status == "completed":  # earlier pending lines may stay as history below
            problems = [] if decision and not re.match(r"(?i)\W*pending", decision) else \
                ["STATUS completed but Decision and Result is empty or opens with pending"]
        elif status == "active":
            problems = [] if pending else \
                ["STATUS active but Decision and Result names no pending proof or choice"]
        else:
            problems = ["STATUS %s is neither active nor completed" % (status or "missing")]
        self.record_row(report, "record-status", RECORD_RULE_4, problems,
                        "STATUS %s fits Decision and Result" % status)

        stamps = sorted(set(BACKUP_RE.findall(text)))
        if not stamps:
            report.add("info", "record-backup", RECORD_RULE_2,
                       "names no ~/.harness-backup/<stamp>/ folder (none needed when no file"
                       " outside git was edited)")
            return
        problems, hashed = [], 0
        for stamp in stamps:
            folder = os.path.join(os.path.expanduser("~"), ".harness-backup", stamp)
            restore = os.path.join(folder, "RESTORE.md")
            if not os.path.isfile(restore):
                problems.append("~/.harness-backup/%s/RESTORE.md not found" % stamp)
                continue
            restore_text = self.text(restore).lower()
            copies = [p for r, p in tree_files(folder).items() if r != "RESTORE.md"]
            if not copies:
                problems.append("~/.harness-backup/%s holds no backup copy" % stamp)
            for copy in copies:
                digest = hashlib.sha256(read_bytes(copy)).hexdigest()
                if digest in restore_text:
                    hashed += 1
                else:
                    problems.append("%s: SHA-256 %s not in RESTORE.md"
                                    % (os.path.relpath(copy, folder).replace(os.sep, "/"),
                                       digest[:12]))
        self.record_row(report, "record-backup", RECORD_RULE_2, problems,
                        "%d backup copy(ies) in %d folder(s) match RESTORE.md hashes"
                        % (hashed, len(stamps)))

    @staticmethod
    def record_row(report, check, rule, problems, ok_text):
        if problems:
            report.add("drift", check, rule, "%d problem(s)" % len(problems), problems)
        else:
            report.add("ok", check, rule, ok_text)

    # Full checks ---------------------------------------------------------

    def check_ids(self, report, resources):
        by_full, by_number, problems = {}, {}, []
        for path, fields in resources:
            match = ID_RE.match(fields["ID"])
            if not match:
                problems.append("%s: malformed ID '%s'" % (self.rel(path), fields["ID"]))
                continue
            by_full.setdefault(fields["ID"], []).append(self.rel(path))
            by_number.setdefault(int(match.group(1)), set()).add(fields["ID"])
            mmdd = match.group(3)
            named = os.path.basename(os.path.dirname(path)) \
                if os.path.basename(path) == "README.md" else os.path.basename(path)
            prefix = re.match(r"^(\d{4})-", named)
            if prefix and prefix.group(1) != mmdd:
                problems.append("%s: name prefix %s differs from ID date %s"
                                % (self.rel(path), prefix.group(1), mmdd))
            created = DATE_RE.match(fields.get("CREATED", ""))
            if created and created.group(1) + created.group(2) != mmdd:
                problems.append("%s: CREATED %s differs from ID date %s"
                                % (self.rel(path), fields["CREATED"], mmdd))
        for full, paths in sorted(by_full.items()):
            if len(paths) > 1:
                problems.append("duplicate ID %s: %s" % (full, ", ".join(paths)))
        for number, fulls in sorted(by_number.items()):
            if len(fulls) > 1:
                problems.append("sequence %03d reused: %s" % (number, ", ".join(sorted(fulls))))
        numbers = sorted(by_number)
        span = "#%03d-#%03d" % (numbers[0], numbers[-1]) if numbers else "none"
        if problems:
            report.add("drift", "ids", IDENTITY_RULE,
                       "%d problem(s) among %d IDs (%s)" % (len(problems), len(by_full), span),
                       problems)
        else:
            report.add("ok", "ids", IDENTITY_RULE,
                       "%d unique IDs, %s, dates consistent" % (len(by_full), span))
        if numbers:
            gaps = [n for n in range(numbers[0], numbers[-1] + 1) if n not in by_number]
            if gaps:
                report.add("info", "ids", IDENTITY_RULE,
                           "unused sequence numbers (a retired number stays consumed): "
                           + ", ".join("%03d" % n for n in gaps))

    def ticket_paths(self, target=None):
        base = os.path.join(self.harness, "tickets")
        if target is None:
            return [(area, folder) for area in TICKET_STATES
                    for folder in ticket_folders(os.path.join(base, area))]
        path = os.path.abspath(os.path.join(self.root, target))
        folder = os.path.dirname(path) if os.path.basename(path) == "ticket.md" else path
        parts = os.path.relpath(folder, base).split(os.sep)
        expected = os.path.join(os.path.realpath(self.root), os.path.relpath(folder, self.root))
        if (len(parts) < 2 or parts[0] not in TICKET_STATES or not os.path.isdir(folder)
                or any(part in ("docs", "decision", ".git") for part in parts[1:])
                or key(os.path.realpath(folder)) != key(expected)):
            raise ValueError("expected a ticket folder or ticket.md under tickets/active or tickets/completed")
        return [(parts[0], folder)]

    def check_metadata(self, report, resources, tickets):
        problems, statuses = [], Counter()
        for path, fields in resources or ():
            where = self.hrel(path)
            needed = REQUIRED_FIELDS if where.startswith("plans/") else REQUIRED_FIELDS + ("TAG",)
            missing = [name for name in needed if name not in fields]
            if missing:
                problems.append("%s: missing %s" % (self.rel(path), ", ".join(missing)))
            if "PRIORITY" in fields and fields["PRIORITY"] not in PRIORITIES:
                problems.append("%s: PRIORITY %s is not one of %s"
                                % (self.rel(path), fields["PRIORITY"], " ".join(PRIORITIES)))
            if "CREATED" in fields and not DATE_RE.match(fields["CREATED"]):
                problems.append("%s: CREATED %s is not YYYY-MM-DD"
                                % (self.rel(path), fields["CREATED"]))
            status = fields.get("STATUS", "")
            statuses[status or "(none)"] += 1
            if where.startswith("plans/completed/") and status.lower() != "completed":
                problems.append("%s: STATUS %s in plans/completed/ (plans/README.md > Lifecycle)"
                                % (self.rel(path), status or "(none)"))
            if where.startswith("plans/active/") and status.lower() == "completed":
                problems.append("%s: STATUS completed in plans/active/ (plans/README.md > Lifecycle)"
                                % self.rel(path))
        counts, identities, collisions = Counter(), {}, []
        report.data["tickets"] = []
        detail = "missing ticket.md"
        for area, folder in tickets:
            path = os.path.join(folder, "ticket.md")
            if not os.path.isfile(path):
                problems.append("%s: missing ticket.md" % self.rel(folder))
                continue
            counts[area] += 1
            fields = ticket_header(self.text(path), self.rel(path), problems)
            missing = [k for k in ("ticket_id", "title", "source") if not filled(fields.get(k, ""))]
            if missing:
                problems.append("%s: missing front matter: %s" % (self.rel(path), ", ".join(missing)))
            if not valid_date(fields.get("created", "")):
                problems.append("%s: expected created date YYYY-MM-DD" % self.rel(path))
            status = fields.get("status", "").lower()
            if status not in TICKET_STATES[area]:
                problems.append("%s: status %s in tickets/%s/ (expected %s)"
                                % (self.rel(path), status or "(none)", area, ", ".join(TICKET_STATES[area])))
            identity = fields.get("ticket_id")
            report.data["tickets"].append({"path": self.rel(path), "area": area,
                                           "id": identity, "status": status or None})
            detail = "%s, status %s in %s/" % (identity or "(no ID)", status or "(none)", area)
            if identity and identity != "TBD":
                if identity in identities:
                    collisions.append("%s: ticket_id %s also in %s"
                                      % (self.rel(path), identity, identities[identity]))
                identities[identity] = self.rel(path)
        if collisions:
            report.add("info", "ticket-review", TICKET_RULE, "check repeated IDs against their sources", collisions)
        if resources is None:
            report.add("drift" if problems else "ok", "ticket-lifecycle", TICKET_RULE, detail, problems)
            return
        summary = "%d ticket(s) in tickets/active/, %d ticket(s) in tickets/completed/" % (
            counts["active"], counts["completed"])
        summary = "%d resources; STATUS %s; %s" % (
            len(resources), ", ".join("%s %d" % item for item in sorted(statuses.items())) or "none", summary)
        if problems:
            report.add("drift", "metadata", METADATA_RULE, summary, problems)
        else:
            report.add("ok", "metadata", METADATA_RULE, summary)

    def domain_sources(self, path, text, resources, review):
        """Resolve citations without opening project code, following URLs or running report content."""
        root = key(self.root) + os.sep
        for ident in sorted(set(DOMAIN_REFERENCE.findall(text))):
            if ident in resources:
                yield key(resources[ident])
            else:
                review.add(f"{self.rel(path)}: unresolved resource {ident}")

        for line in text.splitlines():
            # Markdown targets are document-relative. Code citations and plain
            # REFERENCES entries are repository-relative, including deleted files.
            plain = INLINE_CODE_RE.sub(" ", line)
            for link in LINK_RE.finditer(plain):
                target = link[1].strip("<>")
                resolved = self.resolve(path, target)
                if resolved and not target.startswith("#") and key(resolved[0]).startswith(root):
                    yield key(resolved[0])
            cited = [m[2] for m in INLINE_CODE_RE.finditer(line)]
            bare = re.sub(r"^\s*(?:[-*]\s+)?(?:Sources?:\s*)?", "", plain)
            if bare.strip() and not LINK_RE.search(bare):
                cited.append(bare.split()[0].rstrip(",;."))
                # An unquoted line citation in prose is still a precise file reference.
                cited.extend(re.findall(r"(?<![\w./:])([\w./\\-]+\.\w+)(?::|#)L?\d+\b", bare))
            for name in cited:
                name = re.split(r"#|::|:(?=L?\d)|\s+@", name.replace("\\", "/"), maxsplit=1)[0]
                if (not name or name.startswith("/") or SCHEME_RE.match(name)
                        or ("/" not in name and not re.search(r"\.\w+$", name)
                            and not os.path.isfile(os.path.join(self.root, name)))):
                    continue
                start = os.path.dirname(path) if name.startswith("../") else self.root
                dest = key(os.path.join(start, name))
                if dest.startswith(root):
                    yield dest

    def check_domains(self, report, resources, *, focused=False, since=None, changed=None):
        base = os.path.join(self.harness, "domain")
        catalog, documents = {}, {}
        problems, stale = [], []
        review, unresolved = set(), set()
        states = Counter()
        for path, fields in resources:
            ident = fields["ID"]
            if ident in catalog and "_DOMAIN_" in ident:
                problems.append(f"{self.rel(path)}: duplicate domain ID {ident}")
            catalog[ident] = path
            if "[DOMAIN]" in fields.get("TAG", "") or "_DOMAIN_" in ident:
                if os.path.basename(path) != "README.md" or key(os.path.dirname(os.path.dirname(path))) != key(base):
                    problems.append(f"{self.rel(path)}: expected a canonical README under docs-harness/domain/")

        # An absent ID must not hide a canonical README from the inventory.
        for folder in sorted(self.names(base) if os.path.isdir(base) else ()):
            directory = os.path.join(base, folder)
            if not os.path.isdir(directory):
                continue
            path = os.path.join(directory, "README.md")
            name = self.rel(path)
            if "README.md" not in self.names(directory) or not os.path.isfile(path):
                problems.append(f"{name}: missing domain README")
                continue
            if key(os.path.realpath(path)) != key(os.path.join(os.path.realpath(self.root), name)):
                problems.append(f"{name}: redirected domain README")
                continue
            text = strip_code(self.text(path), inline=False)
            fields, refs, evidence = domain_metadata(text, name, folder, problems)
            states.update(re.findall(r"\[(CONFIRMED|UNCERTAIN)\]", fields.get("TAG", "")))
            previous = len(stale)
            domain_freshness(text, name, fields, stale)
            if len(stale) != previous:
                unresolved.add(path)
            docs = {path: refs + "\n" + evidence + "\n" + section(text, "Dependencies")}
            for support in ("schemas", "data-flows"):
                subtree = os.path.join(directory, support)
                if key(os.path.realpath(subtree)) != key(os.path.join(os.path.realpath(directory), support)):
                    review.add(f"{name}: redirected {support}/, inspect dependencies manually")
                    continue
                for here, dirs, files in os.walk(subtree):
                    for file in sorted(files):
                        child = os.path.join(here, file)
                        if file.endswith(".md") and not os.path.islink(child):
                            docs[child] = strip_code(self.text(child), inline=False)
            documents[path] = (fields, docs)
        count = len(documents)
        report.data["domain"] = {"records": count, "confirmed": states["CONFIRMED"],
                                 "uncertain": states["UNCERTAIN"], "impact": None}
        self.record_row(report, "domain-metadata", DOMAIN_RULE, problems,
                        f"{count} domain records, {states['CONFIRMED']} CONFIRMED, {states['UNCERTAIN']} UNCERTAIN")
        self.record_row(report, "domain-freshness", FRESHNESS_RULE, stale,
                        f"{count} recorded CURRENT, no revalidation" if count else "no recorded claims to assess")
        if not count and since is None and changed is None:
            return
        exported = not focused and not os.path.exists(os.path.join(self.root, ".git"))
        if exported:
            review.add("no Git checkout, supply paths with --domain --changed")
            changed = []
        try:
            paths = changed if changed is not None else domain_git_paths(self.root, since)
            changes = {}
            for path in sorted(paths):
                local = path.replace("\\", "/")
                if (not local or local.startswith("/") or SCHEME_RE.match(local)
                        or ".." in local.split("/") or os.path.normpath(local) == "."):
                    raise ValueError(f"expected a repository-relative changed path: {path!r}")
                changes[key(os.path.join(self.root, local))] = local
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            report.add("error", "domain-impact", FRESHNESS_RULE,
                       f"comparison unavailable: {exc}. Check the revision or use --domain --changed PATH")
            return

        reasons = self.domain_impact(documents, catalog, changes, review, unresolved)
        report.data["domain"]["impact"] = [
            {"path": self.rel(path), "id": documents[path][0].get("ID"), "reasons": sorted(reasons[path])}
            for path in sorted(reasons)]
        scope = "explicit paths" if changed is not None else "local changes"
        if exported:
            scope = "recorded state only"
        if since is not None:
            scope += f" and {since} to HEAD"
        items = []
        for path in sorted(reasons):
            fields = documents[path][0]
            causes = sorted(reasons[path])
            if len(causes) > 5:
                causes = causes[:5] + [f"and {len(causes) - 5} more"]
            items.append(f"{self.rel(path)} {fields.get('ID', '?')} {fields.get('TAG', '')}: "
                         + ", ".join(causes))
        report.add("info", "domain-impact", FRESHNESS_RULE,
                   f"{scope} | paths {len(changes)}, domains to review {len(items)}, no verdict changed", items)
        if review:
            report.add("info", "domain-review", FRESHNESS_RULE,
                       "check missing sources or non-file evidence manually", sorted(review))

    def domain_impact(self, documents, catalog, changes, review, unresolved):
        """Match declared paths, then walk the reverse dependency graph once, including cycles."""
        owners = {key(file): path for path, (_, docs) in documents.items() for file in docs}
        owners.update({key(os.path.dirname(path)): path for path in documents})
        dependents = {path: set() for path in documents}
        reasons = {path: {"unresolved recorded freshness"} for path in unresolved}
        # Keep directory boundaries even if the last file under a prefix was removed.
        by_source = {}
        root = key(self.root)
        for dest, display in changes.items():
            while dest != root and os.path.dirname(dest) != dest:
                by_source.setdefault(dest, set()).add(display)
                dest = os.path.dirname(dest)
        for path, (_, docs) in documents.items():
            sources = set()
            for file, text in docs.items():
                sources.update(self.domain_sources(file, text, catalog, review))
                if file != path:
                    sources.add(key(file))
            if not sources:
                review.add(f"{self.rel(path)}: no file dependency identified")
            for source in sorted(sources):
                parent = owners.get(source)
                if source == key(path):
                    continue
                if parent and parent != path:
                    dependents[parent].add(path)
                if source in by_source:
                    reasons.setdefault(path, set()).update(by_source[source])
                elif not os.path.exists(source):
                    review.add(f"{self.rel(path)}: source unavailable {self.rel(source)}")
        queue = sorted(reasons)
        for parent in queue:
            for child in sorted(dependents[parent]):
                if child not in reasons:
                    reasons[child] = {"depends on " + self.rel(parent)}
                    queue.append(child)
        return reasons

    def check_tickets(self, report, tickets, scoped=False, resolving=False):
        records, dod, review = [], [], []
        documents = set()
        for area, folder in tickets:
            path = os.path.join(folder, "ticket.md")
            if not os.path.isfile(path):
                continue
            text = self.text(path)
            status = ticket_header(text).get("status", "").lower()
            final = area == "completed" or status in ("resolved", "completed")
            if final or resolving:
                check_ticket_evidence(text, self.rel(path), records, review)

            inventory = self.ticket_records(folder, documents, records)
            items = os.path.join(folder, "ticket-DoD.md")
            parsed = []
            if os.path.isfile(items):
                documents.add(items)
                parsed = check_dod(self.text(items), self.rel(items), final, resolving, dod, review, report.data)
            else:
                dod.append("%s: missing ticket-DoD.md" % self.rel(folder))
            self.check_prd(report, folder, inventory, parsed)
        if not documents:
            return
        self.record_row(report, "ticket-records", TICKET_RULE, records,
                        "ticket files, indexes and applicable evidence sections present")
        self.record_row(report, "ticket-dod", DOD_RULE, dod, "DoD matches ticket state")
        if review:
            report.add("info", "ticket-review", DOD_RULE, "review items and defaults at handoff", review)
        if scoped:
            self.check_links(report, documents)

    def ticket_records(self, folder, documents, problems):
        """Verify ownership links, dated decisions and artifacts without inferring product intent."""
        def targets(path, shared_index=False):
            if not os.path.isfile(path):
                problems.append("%s: missing file" % self.rel(path))
                return set()
            if not shared_index:
                documents.add(path)
            return {key(dest[0]) for dest in (self.resolve(path, t) for t in self.links(path)) if dest}

        def require_link(source, links, dest):
            if key(dest) not in links:
                problems.append("%s: missing link to %s" % (self.rel(source), self.rel(dest)))

        ticket = os.path.join(folder, "ticket.md")
        links = targets(ticket)
        index = os.path.join(folder, "decision", "README.md")
        require_link(ticket, links, index)
        require_link(ticket, links, os.path.join(folder, "ticket-DoD.md"))
        decisions = targets(index)
        if os.path.isfile(index):
            names = sorted(n for n in self.names(os.path.dirname(index)) if n.endswith(".md") and n != "README.md")
            empty = "No decisions recorded yet" in self.text(index)
            if not names and not empty:
                problems.append("%s: expected 'No decisions recorded yet'" % self.rel(index))
            if names and empty:
                problems.append("%s: remove the empty-index note when listing decisions" % self.rel(index))
            for name in names:
                path = os.path.join(folder, "decision", name)
                require_link(index, decisions, path)
                documents.add(path)
                where = self.rel(path)
                fields = bullet_fields(strip_code(self.text(path), inline=False).split("\n## ", 1)[0],
                                       where, problems)
                date = fields.get("date", "")
                if (not re.fullmatch(r"\d\d-\d\d-[a-z0-9]+(?:-[a-z0-9]+)*\.md", name)
                        or not valid_date(date) or date[5:] != name[:5]):
                    problems.append("%s: expected MM-DD-slug.md matching Date" % where)
                if not re.fullmatch(r"(proposed|accepted|rejected|superseded)(?: \(.+\))?", fields.get("status", "")):
                    problems.append("%s: invalid or missing decision Status" % where)
                for field in ("decision-maker or authority", "source and evidence"):
                    if not filled(fields.get(field, "")):
                        problems.append(f"{where}: missing {field}")

        for inventory in ("apis.md", "entities.md"):
            path = os.path.join(folder, inventory)
            if os.path.isfile(path):
                documents.add(path)
        # The batch owns its shared manifest. Only inspect the selected child's link.
        artifacts = {}
        parent = os.path.dirname(folder)
        owners = [folder] if os.path.dirname(parent) == os.path.join(self.harness, "tickets") else [folder, parent]
        for owner in owners:
            readme = os.path.join(owner, "README.md")
            links = targets(readme, shared_index=owner != folder)
            if owner == folder or key(folder) not in links:
                require_link(readme, links, ticket)
            docs = os.path.join(owner, "docs")
            if os.path.isdir(docs):
                manifest = os.path.join(docs, "README.md")
                if not os.path.isfile(manifest):
                    problems.append("%s: missing artifact manifest" % self.rel(manifest))
                elif manifest not in documents:
                    documents.add(manifest)
                    listed = self.ticket_manifest(manifest, problems)
                    if owner == folder:
                        artifacts = listed
        return artifacts

    def ticket_manifest(self, manifest, problems):
        """Count artifact rows, not mentions in the ownership or 'Linked from' columns."""
        docs = os.path.dirname(manifest)
        inventory = section(strip_code(self.text(manifest), inline=False), "Artifact Inventory", re.I)
        listed = {}
        for row in inventory.splitlines():
            if "|" not in row:
                continue
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]
            link = LINK_RE.search(cells[0])
            if not link:
                continue
            target = self.resolve(manifest, link[1].strip("<>"))
            if not target or not key(target[0]).startswith(key(docs) + os.sep):
                problems.append(f"{self.rel(manifest)}: expected a local artifact under docs/")
                continue
            dest = key(target[0])
            where = "%s: %s" % (self.rel(manifest), self.rel(target[0]))
            if dest in listed:
                problems.append(where + " listed more than once")
            listed[dest] = cells[6].strip("`").lower() if len(cells) == 7 else ""
            if len(cells) != 7 or any(not filled(cells[i].strip("`")) for i in (1, 2, 3, 4, 6)):
                problems.append(where + " needs type, owner, purpose, source and status in the manifest table")
        # A listed folder can own an entire raw evidence tree.
        for name in sorted(self.names(docs) - {"README.md"}):
            if key(os.path.join(docs, name)) not in listed:
                problems.append(f"{self.rel(manifest)}: unlisted artifact {name}")
        return listed

    def check_prd(self, report, folder, inventory=None, items=None, *, pairs=None):
        """Optionally collect current pairs. Use them only after checking report.exit_code()."""
        docs = os.path.join(folder, "docs")
        research = os.path.join(docs, "prd-research")
        dod = os.path.join(folder, "ticket-DoD.md")
        ticket = os.path.join(folder, "ticket.md")
        problems, review = [], []
        scoped = inventory is None
        if scoped:
            manifest = os.path.join(docs, "README.md")
            has_manifest = os.path.isfile(manifest)
            inventory = self.ticket_manifest(manifest, problems) if has_manifest else {}
            if os.path.isfile(dod):
                status = ticket_header(self.text(ticket)).get("status") if os.path.isfile(ticket) else None
                items = check_dod(self.text(dod), self.rel(dod), status in ("resolved", "completed"),
                                  False, problems, review, report.data)
            elif os.path.isfile(ticket):
                problems.append(f"{self.rel(dod)}: missing ticket DoD")
                items = []

        # Include declared paths so deleting both reports cannot silently erase coverage.
        names = self.names(research) if os.path.isdir(research) else set()
        files = {os.path.basename(k) for k in inventory if os.path.dirname(k) == key(research)}
        stems = {}
        for filename in sorted(files) + sorted(names):
            if filename.endswith(("-research.md", "-research.html")):
                stem = os.path.splitext(filename)[0]
                stems[os.path.normcase(stem)] = stem
        # A batch report can cover several children. Its questions cannot be
        # assigned to this child from the parent folder or question ID alone.
        sources = {where: fields["source"] for where, group, _, fields in items or ()
                   if group == "open" and "prd-research/" in fields.get("source", "")}
        batch = os.path.dirname(folder)
        shared = set()
        if os.path.dirname(batch) != os.path.join(self.harness, "tickets"):
            parent_reports = key(os.path.join(batch, "docs", "prd-research"))
            for where, source in sources.items():
                for link in PRD_LINK.finditer(source):
                    dest = self.resolve(dod, link[2].strip("<>"))
                    if (dest and key(os.path.dirname(dest[0])) == parent_reports
                            and dest[0].endswith(("-research.md", "-research.html"))):
                        shared.add(where)
                        problems.append(f'{where}: shared PRD source, run --prd "{self.rel(batch)}" '
                                        'and verify which questions belong to this ticket')
                        break
        if not scoped and not stems and not os.path.isdir(research) and not sources:
            return
        shared_only = bool(shared) and shared == sources.keys() and not stems and not os.path.isdir(research)
        if scoped and not has_manifest and (not shared_only or os.path.isdir(docs)):
            problems.append(f"{self.rel(manifest)}: missing artifact manifest")
        if not stems and not shared_only:
            problems.append(f"{self.rel(research)}: no *-research.md and .html pair")
        reports, pending = {}, {}
        ac_count = question_count = links = 0
        for stem in sorted(stems.values()):
            paths = [os.path.join(research, stem + suffix) for suffix in (".md", ".html")]
            statuses = [inventory.get(key(p)) for p in paths]
            if statuses == ["superseded", "superseded"]:
                review.append(f"{stem}: superseded pair excluded from current questions")
                continue
            if "superseded" in statuses:
                problems.append(f"{stem}: only one report marked superseded")
            readable = True
            for path, status in zip(paths, statuses):
                if status is None:
                    problems.append(f"{self.rel(path)}: missing manifest row")
                if os.path.basename(path) not in names or not os.path.isfile(path):
                    problems.append(f"{self.rel(path)}: missing report")
                    readable = False
                elif key(os.path.realpath(path)) != key(os.path.join(os.path.realpath(folder),
                                                                   os.path.relpath(path, folder))):
                    problems.append(f"{self.rel(path)}: redirected report")
                    readable = False
            if not readable:
                continue
            md, page = paths
            entries = prd_markdown(self.text(md), self.rel(md), problems)
            cards = PrdHTML(self.text(page), self.rel(page), problems).entries
            questions = compare_prd(entries, cards, self.rel(md), problems)
            if pairs is not None:
                pairs[key(md)] = entries, cards
            ac_count += len(entries) - len(questions)
            question_count += len(questions)
            links += sum(len(acs) for _, acs in questions.values())
            for path in paths:
                reports[key(path)] = stem
            for ident, (status, acs) in questions.items():
                if status == "pending":
                    pending[stem, ident] = acs

        if items is None:
            review.append(f"{self.rel(folder)}: no ticket.md or DoD, report comparison only")
        else:
            self.prd_items(dod, items, reports, pending, problems, shared)
        summary = (f"{self.rel(folder)} | pairs {len(reports) // 2}, ACs {ac_count}, "
                   f"questions {question_count}, AC-question links {links}, pending {len(pending)}")
        report.data.setdefault("prd", []).append({
            "path": self.rel(folder), "pairs": len(reports) // 2, "criteria": ac_count,
            "questions": question_count, "links": links, "pending": len(pending),
            "dod_present": os.path.isfile(dod), "issues": len(problems)})
        report.add("drift" if problems else "ok", "ticket-prd", PRD_RULE, summary, problems)
        if review:
            report.add("info", "prd-review", PRD_RULE, "scope and User items", review)

    def prd_items(self, dod, items, reports, pending, problems, shared):
        """Question IDs are local to a report pair. Other User items and closed history stay separate."""
        matched = {}
        for where, group, title, fields in items:
            if group != "open":
                continue
            source = fields.get("source", "")
            ids = [i.upper() for i in PRD_IDS.findall(title)]
            questions = [i for i in ids if i.startswith("Q")]
            acs = {i for i in ids if i.startswith("AC")}
            refs = []
            for link in PRD_LINK.finditer(source):
                dest = self.resolve(dod, link[2].strip("<>"))
                if dest and key(dest[0]) in reports:
                    label = link[1].strip("` ")
                    if dest[1] != dest[1].lower() or (PRD_IDS.fullmatch(label) and label.lower() != dest[1]):
                        problems.append(f"{where}: Source label or fragment differs from #{dest[1].lower()}")
                    refs.append((reports[key(dest[0])], dest[1].upper()))
            if not refs and "prd-research/" not in source and not (questions and acs and reports):
                continue
            if len(questions) != 1 or fields.get("kind") != "question":
                problems.append(f"{where}: expected one PRD question ID in the title and Kind question")
                continue
            if where in shared and not refs:
                continue
            ident = questions[0]
            stems = {stem for stem, _ in refs}
            if len(stems) != 1:
                problems.append(f"{where} {ident}: Source must link to one current report pair")
                continue
            stem = stems.pop()
            pair = (stem, ident)
            if pair not in pending:
                problems.append(f"{where}: {stem} {ident} is not a pending question")
                continue
            if pair in matched:
                problems.append(f"{where}: duplicate {stem} {ident}, also open at {matched[pair]}")
            matched[pair] = where
            if acs != pending[pair]:
                problems.append(f"{where} {ident}: affected ACs differ {sorted(acs ^ pending[pair])}")
            anchors = {anchor for _, anchor in refs}
            if not anchors & pending[pair] or anchors - pending[pair] - {ident}:
                problems.append(f"{where} {ident}: Source must link to an affected AC in {stem}")
        for stem, ident in sorted(pending.keys() - matched.keys()):
            problems.append(f"{self.rel(dod)}: {stem} {ident} needs one open item")

    def check_index_entries(self, report, resources):
        by_key = dict((key(path), fields) for path, fields in resources)
        problems, seen, count = [], set(), 0
        for source in [self.index] + self.index_readmes():
            section = self.hrel(source)
            for line in strip_code(self.text(source), inline=False).split("\n"):
                if line.startswith("#"):
                    section = "%s > %s" % (self.hrel(source), line.lstrip("#").strip())
                    continue
                match = INDEX_ENTRY_RE.match(line)
                if not match:
                    continue
                count += 1
                target, entry_id, priority = match.groups()
                dest = os.path.normpath(os.path.join(os.path.dirname(source),
                                                     urllib.parse.unquote(target)))
                fields = by_key.get(key(dest))
                if fields is None:
                    problems.append("[%s] %s: target has no ID metadata" % (section, target))
                    continue
                if fields["ID"] != entry_id:
                    problems.append("[%s] %s: entry says %s, file says %s"
                                    % (section, target, entry_id, fields["ID"]))
                if fields.get("PRIORITY") != priority:
                    problems.append("[%s] %s: entry says %s, file says %s"
                                    % (section, target, priority, fields.get("PRIORITY")))
                if (section, key(dest)) in seen:
                    problems.append("[%s] %s: listed twice in one route" % (section, target))
                seen.add((section, key(dest)))
        where = "INDEX and its folder READMEs"
        if problems:
            report.add("drift", "index-entries", ENTRY_RULE,
                       "%d problem(s) in %d ID entries in %s" % (len(problems), count, where),
                       problems)
        else:
            report.add("ok", "index-entries", ENTRY_RULE,
                       "%d ID entries in %s match their files' ID and PRIORITY" % (count, where))

    def link_sources(self):
        skipped = set(key(os.path.join(self.root, p)) for p in SKIPPED_DIRS)
        skipped.update(key(path) for path in Path(self.root).glob(VAULT_TEMPLATE_GLOB))
        for dirpath, dirnames, filenames in os.walk(self.root):
            dirnames[:] = sorted(
                d for d in dirnames
                if d not in (".git", "node_modules")
                and key(os.path.join(dirpath, d)) not in skipped)
            for name in sorted(filenames):
                if name.endswith(".md"):
                    yield os.path.join(dirpath, name)

    def check_links(self, report, documents=None):
        files, checked, problems, base_only, outside = 0, 0, [], [], []
        for path in self.link_sources() if documents is None else sorted(documents):
            files += 1
            for number, target in self.link_lines(path):
                is_local, problem = self.local_link(path, target)
                checked += is_local
                where = "%s:%d" % (self.rel(path), number)
                if self.base_only_miss(path, target, problem):
                    base_only.append("%s: %s" % (where, target))
                elif self.outside_miss(path, target, problem):
                    outside.append("%s: %s" % (where, target))
                elif problem:
                    problems.append("%s: %s (%s)" % (where, target, problem))
        summary = "%d of %d local links in %d Markdown files fail" % (len(problems), checked, files) \
            if problems else "%d local links in %d Markdown files resolve" % (
                checked - len(base_only) - len(outside), files)
        if documents is None:
            summary += "; skipped %s" % ", ".join((*SKIPPED_DIRS, VAULT_TEMPLATE_GLOB))
        report.add("drift" if problems else "ok", "links", LINK_RULE, summary, problems)
        self.report_base_only(report, "links", LINK_RULE, base_only)
        if outside:
            report.add("info", "links", LINK_RULE,
                       "%d link(s) from docs-harness/ to files outside it miss on this branch;"
                       " git does not track docs-harness/ here, so each file may sit on another"
                       " branch or be gone: report each with a proposal" % len(outside), outside)

    def check_mirror(self, report):
        source = os.path.join(self.root, ".agents", "skills")
        mirror = os.path.join(self.root, ".claude", "skills")
        if not (os.path.isdir(source) and os.path.isdir(mirror)):
            report.add("info", "skill-mirror", MIRROR_RULE,
                       "no .agents/skills or .claude/skills folder; nothing compared")
            return
        left, right = tree_files(source), tree_files(mirror)
        items, line_endings = [], []
        items += ["only in .agents/skills: " + p for p in sorted(set(left) - set(right))]
        items += ["only in .claude/skills: " + p for p in sorted(set(right) - set(left))]
        for path in sorted(set(left) & set(right)):
            a, b = read_bytes(left[path]), read_bytes(right[path])
            if a == b:
                continue
            if a.replace(b"\r\n", b"\n") == b.replace(b"\r\n", b"\n"):
                line_endings.append(path)
            else:
                items.append("content differs: " + path)
        skills = sum(p.count("/") == 1 and p.endswith("/SKILL.md") for p in left)
        if items:
            report.add("drift", "skill-mirror", MIRROR_RULE,
                       "%d difference(s) across %d skills" % (len(items), skills), items)
        else:
            report.add("ok", "skill-mirror", MIRROR_RULE,
                       "%d skills, %d files identical" % (skills, len(left)))
        if line_endings:
            report.add("info", "skill-mirror", MIRROR_RULE,
                       "%d file(s) differ only in line endings" % len(line_endings),
                       line_endings)

    def manifest_listed(self, folder):
        """True when a ticket docs/README.md manifest above the folder links the folder
        or a folder between them (tickets/README.md > Ticket records)."""
        tickets = key(os.path.join(self.harness, "tickets")) + os.sep
        docs = os.path.dirname(folder)
        while key(docs).startswith(tickets):
            manifest = os.path.join(docs, "README.md")
            if os.path.basename(docs) == "docs" and os.path.isfile(manifest):
                listed = set(key(r[0]) for r in (self.resolve(manifest, t)
                                                  for t in self.links(manifest)) if r)
                current = folder
                while key(current) != key(docs):
                    if key(current) in listed:
                        return True
                    current = os.path.dirname(current)
            docs = os.path.dirname(docs)
        return False

    def check_readmes(self, report):
        missing, exempt, folders = [], [], 0
        for dirpath, dirnames, filenames in os.walk(self.harness):
            dirnames.sort()
            where = self.hrel(dirpath)
            if where.startswith("templates/"):
                continue
            folders += 1
            if "README.md" not in filenames:
                name = "docs-harness" if where == "." else "docs-harness/" + where
                (exempt if self.manifest_listed(dirpath) else missing).append(name)
        if missing:
            report.add("drift", "folder-readmes", README_RULE,
                       "%d of %d folders have no README.md (template scaffolds excluded)"
                       % (len(missing), folders), missing)
        else:
            report.add("ok", "folder-readmes", README_RULE,
                       "all %d folders have README.md (template scaffolds excluded)"
                       % (folders - len(exempt)))
        if exempt:
            report.add("info", "folder-readmes", README_RULE,
                       "%d folder(s) without README.md exempt: a ticket docs/README.md manifest"
                       " links them or a folder above them (tickets/README.md > Ticket records)"
                       % len(exempt), exempt)

    def formal_result(self, baseline):
        """Use the sibling registry CLI. An alternate root supplies data only."""
        here = os.path.dirname(os.path.abspath(__file__))
        skills = os.path.dirname(os.path.dirname(here))
        registry = os.path.join(skills, "formal-verification", "scripts", "registry.py")
        command = [sys.executable, "-I", "-B", registry, "--root", self.root, "--json"]
        if baseline:
            command.extend(["--baseline", baseline])
        proc = subprocess.run(command, capture_output=True, timeout=30)
        if not proc.stdout:
            raise ValueError(proc.stderr.decode("utf-8", "replace").strip() or "no registry output")
        result = json.loads(proc.stdout)
        if result.get("error"):
            raise ValueError(result["error"])
        expected = {"CURRENT": 0, "STALE": 1, "INCONCLUSIVE": 2}
        if not isinstance(result.get("checks"), list) or proc.returncode != expected.get(result.get("status")):
            raise ValueError("incomplete registry result")
        if baseline and "impact" not in result:
            raise ValueError("missing baseline comparison")
        return result

    def check_formal_git(self, report, rows):
        """Detect tracked or addable personal files, including unregistered work."""
        problems = []
        try:
            if not os.path.exists(os.path.join(self.root, ".git")):
                raise ValueError("consumer Git checkout required to check personal files")
            cmd = ["git", "--no-optional-locks", "-C", self.root, "ls-files", "-z"]
            for label, flags in (("tracked", ["--cached"]),
                                 ("visible to Git", ["--others", "--exclude-standard"])):
                proc = subprocess.run(cmd + flags + ["--", PRIVATE_REGISTRY, OLD_REGISTRY],
                                      capture_output=True, timeout=20)
                if proc.returncode:
                    raise ValueError(proc.stderr.decode("utf-8", "replace").strip() or "cannot read Git index")
                problems.extend(label + ": " + p.decode("utf-8", "replace")
                                for p in proc.stdout.split(b"\0") if p)
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            report.add("error", "formal-git", FORMAL_RULE, "INCONCLUSIVE: %s" % exc, problems)
            return

        for row in rows:
            if not row["record"].startswith(PRIVATE_REGISTRY + "/"):
                problems.append("record outside personal storage: " + row["record"])
        if problems:
            report.add("drift", "formal-git", FORMAL_RULE,
                       "review personal files and previous root copies before sharing", sorted(set(problems)))
        else:
            report.add("ok", "formal-git", FORMAL_RULE, "no tracked or addable files in consumer registry paths")

    def check_formal(self, report, full, baseline):
        # An unusable baseline should not hide the current registry.
        comparison_error = None
        for path in ([baseline, None] if baseline else [None]):
            try:
                result = self.formal_result(path)
                break
            except (OSError, ValueError, subprocess.SubprocessError) as exc:
                if not path:
                    report.add("error", "formal", FORMAL_RULE, "INCONCLUSIVE: %s" % exc)
                    if any(os.path.lexists(os.path.join(self.root, p)) for p in (PRIVATE_REGISTRY, OLD_REGISTRY)):
                        self.check_formal_git(report, [])
                    return
                comparison_error = str(exc)

        rows = result["checks"]
        counts = Counter(row["status"] for row in rows)
        current = Counter(row["verdict"] for row in rows if row["status"] == "CURRENT")
        items = []
        for row in rows:
            if not full and row["status"] == "CURRENT" and row["verdict"] == "PASS":
                continue
            item = "%s (%s): %s, recorded %s" % (
                row["id"], row["skill"], row["status"], row["verdict"] or "none")
            if row["revision"]:
                source = "working tree based on" if "run" in row else "at"
                item += " %s %s in %s" % (source, row["revision"][:12], row["record"])
            items.append(item)
            if full:
                items.append("  " + row["claim"])
            items.extend("  " + reason for reason in row["reasons"])
        summary = ("%d registered | freshness: %d CURRENT, %d STALE, %d INCONCLUSIVE | "
                   "verdicts for current inputs: %d PASS, %d FAIL, %d INCONCLUSIVE | no reruns" %
                   (len(rows), counts["CURRENT"], counts["STALE"], counts["INCONCLUSIVE"],
                    current["PASS"], current["FAIL"], current["INCONCLUSIVE"]))
        if not rows:
            summary = "INCONCLUSIVE: no project models registered, no verification coverage"
            status = "error"
        elif counts["INCONCLUSIVE"] or current["INCONCLUSIVE"]:
            status = "error"
        elif counts["STALE"] or current["FAIL"]:
            status = "drift"
        else:
            status = "ok"
        report.add(status, "formal", FORMAL_RULE, summary, items)
        report.data["formal"] = {
            "registry_dir": result["registry_dir"], "freshness": dict(counts), "current_verdicts": dict(current),
            "checks": [{k: row[k] for k in ("id", "skill", "status", "verdict", "record", "revision", "reasons")}
                       for row in rows if full or row["status"] != "CURRENT" or row["verdict"] != "PASS"],
            "impact": result.get("impact")}
        if result.get("registry_dir") in (PRIVATE_REGISTRY, OLD_REGISTRY):
            if result["registry_dir"] == OLD_REGISTRY:
                report.add("info", "formal", FORMAL_RULE,
                           "using previous root registry; review --init from-root for a private copy")
            self.check_formal_git(report, rows)
        if comparison_error is not None:
            report.add("error", "formal-impact", FORMAL_RULE, "INCONCLUSIVE: %s" % comparison_error)
        elif baseline:
            changes = ["%s: %s -> %s (%s)" %
                       (label, diff["before"] or "absent", diff["after"] or "absent",
                        ", ".join(diff["reasons"])) for label, diff in result["impact"].items()]
            report.add("info", "formal-impact", FORMAL_RULE,
                       "%d changed since baseline" % len(changes), changes)

    def requirements(self, report):
        """Parse docs/raw-requirements/ and return its text lines for the agent."""
        base = os.path.join(self.root, "docs", "raw-requirements")
        lines, problems, count = [], [], 0
        report.data["requirements"] = []
        if not os.path.isdir(base):
            report.add("info", "requirements", REQUIREMENTS_RULE, "docs/raw-requirements/ is absent")
            return lines
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames.sort()
            for name in sorted(filenames):
                if not name.endswith(".json"):
                    continue
                path = os.path.join(dirpath, name)
                try:
                    node = json.loads(self.text(path))
                except ValueError as exc:
                    problems.append("%s: not valid JSON (%s)" % (self.rel(path), exc))
                    continue
                count += 1
                report.data["requirements"].append({"path": self.rel(path), "content": node})
                lines.append("### " + self.rel(path))
                lines.extend(requirement_lines(node))
        if problems:
            report.add("drift", "requirements", REQUIREMENTS_RULE,
                       "%d requirement file(s) unreadable" % len(problems), problems)
        else:
            report.add("ok", "requirements", REQUIREMENTS_RULE,
                       "%d requirement files parsed; printed below for comparison" % count)
        return lines


def squash(text):
    """Compare quotes without Markdown backticks, quote styles or spacing."""
    text = text.replace("`", "").replace("\\\"", '"')
    for a, b in (("“", '"'), ("”", '"'), ("‘", "'"), ("’", "'")):
        text = text.replace(a, b)
    return " ".join(text.split())


def check_findings(report, root, lines):
    """Check review finding lines against the improve-harness shape and the files they cite."""
    good, bad, commands = 0, [], []
    for number, raw in enumerate(lines, 1):
        line = raw.strip()
        if not line.startswith("- "):
            continue
        label = "line %d" % number
        match = FINDING_RE.match(line)
        if not match:
            bad.append('%s: not in the shape - `path:line` — "quote" — proposal: %s'
                       % (label, line[:120]))
            continue
        src, quote = match.group("src").strip(), match.group("quote")
        where = SOURCE_LINE_RE.match(src)
        if not where:
            if " " in src:  # a command: its output cannot be reread here
                commands.append("%s: %s" % (label, src[:80]))
                good += 1
            else:
                bad.append("%s: source has no line number: %s" % (label, src))
            continue
        path = os.path.expanduser(where.group("path"))
        if not os.path.isabs(path):
            path = os.path.join(root, path)
        if not os.path.isfile(path):
            bad.append("%s: cited file not found: %s" % (label, where.group("path")))
            continue
        with open(path, encoding="utf-8", errors="replace") as handle:
            text = handle.read().splitlines()
        start = int(where.group("start"))
        end = int(where.group("end") or start)
        if not 1 <= start <= len(text):
            bad.append("%s: %s has %d lines, cited line %d" % (label, src, len(text), start))
            continue
        window = squash(" ".join(text[max(0, start - 3):min(len(text), end + 2)]))
        parts = [squash(part) for part in ELLIPSIS_RE.split(quote) if squash(part)]
        missing = [part for part in parts if part not in window]
        if missing:
            bad.append('%s: quote not found within 2 lines of %s: "%s"'
                       % (label, src, missing[0][:80]))
        else:
            good += 1
    total = good + len(bad)
    if not total:
        report.add("drift", "findings", FINDING_RULE,
                   'no "- " finding lines on stdin; a review with 0 findings skips this check')
    elif bad:
        report.add("drift", "findings", FINDING_RULE,
                   "%d of %d finding lines fail; fix the source and quote or drop the finding"
                   % (len(bad), total), bad)
    else:
        report.add("ok", "findings", FINDING_RULE,
                   "%d finding lines match their shape and cited lines" % total)
    if commands:
        report.add("info", "findings", FINDING_RULE,
                   "%d command source(s): quote taken as given" % len(commands), commands)


def retrieval_steps(index_text):
    """Numbered steps of INDEX's Session retrieval as [number, joined text]."""
    steps, inside = [], False
    for line in index_text.split("\n"):
        if line.strip() == "## Session retrieval":
            inside = True
            continue
        if not inside:
            continue
        if line.startswith("## "):
            break
        match = STEP_RE.match(line)
        if match:
            steps.append([match.group(1), match.group(2)])
        elif steps and line.startswith(" ") and line.strip():
            steps[-1][1] += " " + line.strip()
        elif steps and line.strip():
            break
    return steps


def markdown_files(base, root):
    """Every Markdown file under base, as sorted repository-relative paths."""
    return sorted((os.path.relpath(path, root).replace(os.sep, "/")
                   for rel, path in tree_files(base).items() if rel.endswith(".md")),
                  key=lambda md: (not md.endswith("/README.md"), md))


def activation(text):
    """First Activation checkbox and optional scope. Older files may omit either."""
    inside = False
    checked, scopes = None, []
    for line in strip_code(text, inline=False).split("\n"):
        if line.startswith("## "):
            if inside:
                break
            inside = line[3:].strip().startswith("Activation")
            continue
        if not inside:
            continue
        if line.startswith("Scope:"):
            scopes.append(line.partition(":")[2].strip())
        match = CHECKBOX_RE.match(line)
        if match and checked is None:
            checked = match.group(1) != " "
    return checked, scopes[0] if len(scopes) == 1 else None


def selected_persona(text):
    """Extract a top-level style and its required rules. Leave unfamiliar layouts to the reader."""
    styles = {}
    checked = []
    current = None
    for line in strip_code(text, inline=False).splitlines():
        option = CHECKBOX_RE.match(line) if line.startswith("- ") else None
        if option:
            current = option[2].strip().strip("*")
            if not current or current in styles:
                return None, None
            styles[current] = []
            if option[1] != " ":
                checked.append(current)
        elif current and line[:1].isspace():
            styles[current].append(line.rstrip())
        elif line.strip():
            current = None

    if len(checked) == 1:
        label = chosen = checked[0]
    else:
        defaults = [s for s in styles if s == "Default" or s.startswith("Default (")]
        if len(defaults) != 1:
            return None, None
        chosen = defaults[0]
        label = "Default (%d personas checked; PERSONA.md fallback rule)" % len(checked)

    rules = "\n".join(styles[chosen]).rstrip()
    # The Send check option explicitly refers to its base description.
    parent = re.search(r"Every rule of (.+?) above,", rules)
    if parent:
        base = styles.get(parent[1], [])
        if parent[1] == chosen or not base or "Every rule of " in "\n".join(base):
            return label, None
        rules = "\n".join(base).rstrip() + "\n" + rules
    return label, rules if rules.strip() else None


WORKFLOW_GUIDES = {
    "coding": ("coding-sub-session.md", "coding-subagent.md"),
    "prd-research": ("prd-research-sub-session.md", "prd-research-subagent.md"),
}


def session_manifest(root, model, host, data, intents=()):
    """Files INDEX's Session retrieval selects for this model and host."""
    docs = os.path.join(root, "docs-harness")
    claude_model = "claude" in (model or "").lower()
    if not host:
        host = "claude" if claude_model else "other" if model else "unknown"
    claude_guides = claude_model or host in ("claude", "claude-other")
    # When identity is incomplete, leave the gate guide visible for a manual check.
    possible_claude_code = host in ("claude", "unknown") and (claude_model or not model)

    def rel(path):
        return os.path.relpath(path, root).replace(os.sep, "/")

    def read(path):
        with open(path, encoding="utf-8", errors="replace") as handle:
            return handle.read()

    session = {"model": model, "host": host, "intents": list(dict.fromkeys(intents)),
               "persona": None, "steps": [], "plans": [], "tickets": []}
    data["session"] = session
    index_text = read(os.path.join(docs, "INDEX.md"))
    lines = ["## Session reads (docs-harness/INDEX.md > Session retrieval)",
             "model: %s | host: %s" % (model or "not given", host),
             "Read every file marked 'read' in step order; each extra line names the owner of its rule."]
    for number, text in retrieval_steps(index_text):
        entries = []
        session["steps"].append({"step": int(number), "entries": entries})

        def select(path, note="", announce=False):
            entries.append({"path": path, "note": note or None, "announce": announce})

        def note(message):
            entries.append({"note": message})

        lines.append("step %s:" % number)
        targets = []
        for target in LINK_RE.findall(strip_code(text)):
            target = urllib.parse.unquote(target.strip("<>").split("#")[0])
            if target and not SCHEME_RE.match(target):
                path = os.path.normpath(os.path.join(docs, target))
                if path not in targets:
                    targets.append(path)
        if not targets and "--quick" in text:
            note("this command")
        for path in targets:
            name = rel(path)
            if host == "unknown" and name in (
                    "docs-harness/claude-instructions/README.md",
                    "docs-harness/agy-instructions/README.md"):
                note("host unknown: rerun with --model or --host to select %s" % name)
                continue
            if name in ("docs-harness/claude-instructions/README.md",
                        "docs-harness/agy-instructions/README.md"):
                agy = name == "docs-harness/agy-instructions/README.md"
                if not agy and not claude_guides:
                    if model:
                        note("skip Claude instructions (host %s, non-Claude model)" % host)
                    else:
                        note("model unknown: rerun with --model to select %s" % name)
                    continue
                if agy and host != "agy":
                    note("skip Antigravity instructions (host %s)" % host)
                    continue
                # Only known dispatch guides are conditional. Preserve custom startup rules.
                deferred = {files[1 if agy else 0] for intent, files in WORKFLOW_GUIDES.items()
                            if intent not in intents or (host == "agy" and not agy)}
                # Some consumers require all host guides even without a workflow intent.
                owner_text = " ".join(read(path).split())
                if ("every Markdown file directly in this folder" in owner_text
                        or "every Markdown file under this folder" in owner_text):
                    deferred.clear()
                folder = name.rsplit("/", 1)[0] + "/"
                for md in markdown_files(os.path.dirname(path), root):
                    sub = md[len(folder):]
                    if sub in deferred or (not agy and "/" in sub and sub != "mods/README.md"):
                        continue
                    select(md, "owner: %s" % name if not agy and md != name else "")
                continue
            if name == "docs-harness/project-constraints/README.md":
                for md in markdown_files(os.path.dirname(path), root):
                    status = metadata(read(os.path.join(root, md))).get("STATUS")
                    select(md, "STATUS: %s" % status if status else "")
                continue
            if name == "docs-harness/PERSONA.md":
                choice, rules = selected_persona(read(path))
                session["persona"] = choice
                if rules:
                    note("persona: %s (chat only)\n%s" % (choice, rules))
                else:
                    select(name, "resolve the selected style and its dependencies manually")
                continue
            select(name)
            if name == "docs-harness/layers/README.md":
                select_layers(os.path.dirname(path), root, model, read, possible_claude_code, select, note)
        for entry in entries:
            if "path" in entry:
                suffix = " (%s)" % entry["note"] if entry["note"] else ""
                lines.append("  read " + entry["path"] + suffix)
            else:
                lines.append("  " + entry["note"])
        if "plans/active/" in text:
            lines.extend(work_lines(docs, root, read, session))
    return lines


def select_layers(layers, root, model, read, possible_claude_code, select, note):
    """Enabled exact add-ons and applicable hooks (layers/README.md, hooks/README.md)."""
    found = sorted((d for d in os.listdir(layers) if re.match(r"^layer-\d+$", d)),
                   key=lambda d: int(d.split("-")[1]))
    for layer in found:
        agents = os.path.join(layers, layer, "agents")
        if os.path.isdir(agents):
            names = sorted(n[:-3] for n in os.listdir(agents)
                           if n.endswith(".md") and n not in ("README.md", "reasons-and-purposes.md")
                           and os.path.isfile(os.path.join(agents, n)))
            if not model:
                note("%s add-on: no --model given; compare your exact model+effort"
                     " identifier with: %s" % (layer, ", ".join(names) or "none"))
            elif model in names:
                path = os.path.join(agents, model + ".md")
                enabled, _ = activation(read(path))
                if enabled is False:
                    note("skip %s add-on %s (unchecked)" % (layer, model))
                else:
                    select(os.path.relpath(path, root).replace(os.sep, "/"),
                           "announce its path to the User first; owner: docs-harness/layers/README.md",
                           announce=True)
            else:
                note("%s add-on: none matches %s" % (layer, model))
        hooks = os.path.join(layers, layer, "hooks")
        if not os.path.isdir(hooks):
            continue
        files = []
        for name in sorted(os.listdir(hooks)):
            path = os.path.join(hooks, name)
            if name.endswith(".md") and name != "README.md":
                files.append((name[:-3], path))
            elif os.path.isfile(os.path.join(path, "README.md")):
                files.append((name, os.path.join(path, "README.md")))
        for name, path in files:
            state, scope = activation(read(path))
            where = os.path.relpath(path, root).replace(os.sep, "/")
            if state and scope == "claude-code" and not possible_claude_code:
                note("skip hook %s (requires a Claude model on Claude Code CLI or desktop)" % name)
            elif state:
                owner = os.path.relpath(os.path.join(hooks, "README.md"), root).replace(os.sep, "/")
                select(where, "hook %s checked; owner: %s" % (name, owner))
            elif state is None:
                select(where, "hook %s has no Activation checklist" % name)
            else:
                note("skip hook %s (unchecked)" % name)


def work_lines(docs, root, read, session):
    """Active plan and ticket metadata, never their bodies (INDEX step 7)."""
    lines = ["  metadata only; read a body when the task needs that record"]
    plans = [md for md in markdown_files(os.path.join(docs, "plans", "active"), root)
             if not md.endswith("/README.md")]
    for md in plans:
        head = metadata_header(read(os.path.join(root, md)))
        fields = metadata(head)
        # Allow blank lines in Markdown plan lists without relaxing Domain validation.
        _, references = reference_block("\n".join(line for line in head.splitlines() if line.strip()))
        session["plans"].append({"path": md, "id": fields.get("ID"), "title": fields.get("TITLE"),
                                 "status": fields.get("STATUS"), "priority": fields.get("PRIORITY"),
                                 "references": references})
        lines.append("  plan %s | %s | %s | %s | %s" % (
            md, fields.get("ID", "no ID"), fields.get("TITLE", "no TITLE"),
            fields.get("STATUS", "no STATUS"), fields.get("PRIORITY", "no PRIORITY")))
        lines.append("    REFERENCES:" if references else "    REFERENCES: (none listed)")
        lines.extend("    - " + ref for ref in references)
    if not plans:
        lines.append("  plans/active: none")
    tickets = [os.path.join(folder, "ticket.md")
               for folder in ticket_folders(os.path.join(docs, "tickets", "active"))
               if os.path.isfile(os.path.join(folder, "ticket.md"))]
    for path in tickets:
        md = os.path.relpath(path, root).replace(os.sep, "/")
        fields = ticket_header(read(path))
        session["tickets"].append({"path": md, "id": fields.get("ticket_id"),
                                   "title": fields.get("title"), "status": fields.get("status")})
        lines.append("  ticket %s | %s | %s | %s" % (
            md, fields.get("ticket_id", "no ticket_id"), fields.get("title", "no title"),
            fields.get("status", "no status")))
    if not tickets:
        lines.append("  tickets/active: no ticket.md")
    return lines


def default_root():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.abspath(os.path.join(here, os.pardir, os.pardir, os.pardir, os.pardir))


class JsonParser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError(message)


def options(argv):
    parser_type = JsonParser if "--json" in argv else argparse.ArgumentParser
    parser = parser_type(
        description="Read-only Harness drift check. Exit 0 clean, 1 drift, 2 error.")
    parser.add_argument("--json", action="store_true",
                        help="return a single versioned JSON document, including drift and errors")
    routing = parser.add_mutually_exclusive_group()
    routing.add_argument("--deep", action="store_true", help="inspect registered source catalogs")
    routing.add_argument("--target", help="inspect one ALIAS or ALIAS/skill")
    parser.add_argument("--quick", action="store_true",
                        help="only INDEX's session-start alignment check")
    parser.add_argument("--formal", action="store_true",
                        help="also report registered evidence and recorded verdicts, without rerunning proofs")
    parser.add_argument("--full", action="store_true",
                        help="with --formal, list every registered check")
    parser.add_argument("--baseline", metavar="FILE",
                        help="with --formal, compare against a pre-edit registry --json report")
    parser.add_argument("--requirements", action="store_true",
                        help="also print docs/raw-requirements/ for the agent's comparison")
    parser.add_argument("--root", help="repository root to check (default: this script's repository)")
    parser.add_argument("--findings", action="store_true",
                        help="check review finding lines read from stdin")
    parser.add_argument("--next-id", choices=sorted(NEXT_ID_FOLDERS), metavar="KIND",
                        help="print the next ID, CREATED and file name for a new resource"
                             " of this creation kind: %s" % ", ".join(sorted(NEXT_ID_FOLDERS)))
    parser.add_argument("--slug", help="lowercase-kebab-case meaning for --next-id's file name")
    parser.add_argument("--record", metavar="PATH",
                        help="check one improvement record against improve-harness's rules")
    parser.add_argument("--ticket", metavar="PATH",
                        help="check one ticket folder or ticket.md and its DoD")
    parser.add_argument("--prd", metavar="PATH",
                        help="compare PRD Markdown, HTML and DoD in one ticket folder")
    parser.add_argument("--domain", action="store_true",
                        help="inspect domain metadata, recorded freshness and change impact")
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--since", metavar="REV", help="with --domain, include changes from REV to HEAD")
    selection.add_argument("--changed", metavar="PATH", nargs="+", action="extend",
                           help="with --domain, compare these paths instead of asking Git")
    parser.add_argument("--check-resolution", action="store_true",
                        help="with --ticket, check resolution requirements before changing status")
    parser.add_argument("--session", action="store_true",
                        help="also print the files INDEX's Session retrieval selects")
    parser.add_argument("--model", help="exact model ID for --session, with effort when reported")
    parser.add_argument("--intent", action="append", choices=sorted(WORKFLOW_GUIDES), default=[],
                        help="include the applicable workflow guide in --session, repeat for both")
    parser.add_argument("--host", choices=("claude", "claude-other", "agy", "other"),
                        help="Claude Code CLI/desktop (claude), other Claude platforms (claude-other),"
                             " Antigravity (agy) or other. Defaults to claude for Claude models,"
                             " other for another model, unknown without --model.")
    args = parser.parse_args(argv)
    if args.intent and (not args.session or args.findings or args.record or args.next_id):
        parser.error("--intent requires a session read list")
    if (args.since is not None or args.changed) and not args.domain:
        parser.error("--since and --changed require --domain")
    if args.domain and (args.ticket is not None or args.prd is not None or args.quick or args.session
                        or args.record or args.findings or args.next_id or args.formal or args.requirements):
        parser.error("--domain runs separately from other checks")
    if args.since is not None and not args.since.strip():
        parser.error("--since needs a revision")
    if args.check_resolution and not args.ticket:
        parser.error("--check-resolution requires --ticket PATH")
    if args.prd is not None and args.ticket is not None:
        parser.error("choose --prd or --ticket")
    if args.ticket is not None or args.prd is not None:
        if (not (args.ticket or args.prd) or args.quick or args.session or args.record
                or args.findings or args.next_id or args.formal or args.requirements):
            parser.error("--ticket or --prd needs a path and runs separately from other checks")
    if (args.deep or args.target is not None) and (
            args.quick or args.session or args.record or args.next_id or args.domain or args.ticket
            or args.prd or args.formal or args.requirements or args.findings or args.target == ""):
        parser.error("use --deep or --target ALIAS[/skill] as a separate check")
    if (args.full or args.baseline) and not args.formal:
        parser.error("--full and --baseline require --formal")
    if args.formal and (args.quick or args.session or args.record or args.findings or args.next_id):
        parser.error("--formal cannot be combined with --quick, --session, --record, --findings or --next-id")
    return args


def check_mode(args):
    if args.deep or args.target:
        return "deep" if args.deep else "target"
    for mode in ("findings", "prd", "ticket", "record", "domain", "next_id", "quick"):
        if getattr(args, mode):
            if mode == "ticket" and args.check_resolution:
                return "resolution"
            return mode.replace("_", "-")
    return "full"


def check_sources(args, root, report):
    owner = "docs-harness/harness-routing/README.md"
    # Load only the installed checker sibling, never executable code from --root.
    script = Path(__file__).resolve().parents[2] / "harness-router/scripts/route.py"
    router = runpy.run_path(str(script))
    root = Path(root).resolve()
    try:
        names, sources = router["validate"](root, args.quick)
    except router["ERRORS"] as exc:
        report.add("drift", "registry", owner, str(exc))
        return
    report.add("ok", "registry", owner, "%d registered Harnesses" % len(sources))
    if args.deep or args.target:
        for target in ([args.target] if args.target else sources):
            try:
                info = router["inspect_source"](root, names, sources, target, args.deep)
                report.data.setdefault("sources", []).append(info)
                summary = "%s %s %s" % (target, info["revision"], info["path"])
                if args.deep:
                    summary += " (%d skills)" % len(info["skills"])
                if info["dirty"]:
                    summary += " (local changes, review before use)"
                report.add("ok", "source", owner, summary, info.get("local_references", []))
            except router["ERRORS"] as exc:
                report.add("error", "source-unavailable", owner, "%s: %s" % (target, exc))


def collect(args, root, report):
    """Collect once. The text renderer keeps its existing command-specific appendices."""
    if args.findings:
        if hasattr(sys.stdin, "reconfigure"):
            sys.stdin.reconfigure(encoding="utf-8", errors="replace")
        check_findings(report, root, sys.stdin.read().splitlines())
        return None, []
    checker = Checker(root)
    if args.deep or args.target:
        check_sources(args, root, report)
        return args.target, []
    if not os.path.isfile(checker.index):
        raise FileNotFoundError("no docs-harness/INDEX.md under %s" % root)

    if args.prd:
        _, folder = checker.ticket_paths(args.prd)[0]
        checker.check_prd(report, folder)
        return checker.rel(folder), []
    if args.ticket:
        tickets = checker.ticket_paths(args.ticket)
        checker.check_metadata(report, None, tickets)
        checker.check_tickets(report, tickets, scoped=True, resolving=args.check_resolution)
        return checker.rel(tickets[0][1]), []
    if args.record:
        path = args.record if os.path.isabs(args.record) else os.path.join(root, args.record)
        if not os.path.isfile(path):
            raise FileNotFoundError("record not found: %s" % args.record)
        checker.check_record(report, os.path.abspath(path))
        return checker.rel(path), []
    resources = checker.resources()
    if args.domain:
        checker.check_domains(report, resources, focused=True, since=args.since, changed=args.changed)
        return None, []
    if args.next_id:
        checker.check_ids(report, resources)
        return None, checker.next_identity(report, resources, args.next_id, args.slug)
    checker.check_routing(report, resources)
    checker.check_guide_routes(report, resources)
    checker.check_index_links(report)
    checker.check_folder_tree(report)
    checker.check_agents_length(report)
    checker.check_base_revision(report)
    if (Path(root).resolve() == Path(default_root()).resolve()
            or os.path.isdir(os.path.join(root, "docs-harness", "harness-routing"))):
        check_sources(args, root, report)
    requirement_text = []
    if not args.quick:
        checker.check_ids(report, resources)
        tickets = checker.ticket_paths()
        checker.check_metadata(report, resources, tickets)
        checker.check_domains(report, resources)
        checker.check_tickets(report, tickets)
        checker.check_index_entries(report, resources)
        checker.check_links(report)
        checker.check_mirror(report)
        checker.check_readmes(report)
        if args.formal:
            checker.check_formal(report, args.full, args.baseline)
        if args.requirements:
            requirement_text = checker.requirements(report)

    appendix = []
    if requirement_text:
        appendix.append("## docs/raw-requirements (User-owned: compare with the implementation, never edit)")
        appendix.extend(requirement_text)
    if args.session:
        if appendix:
            appendix.append("")
        appendix.extend(session_manifest(root, args.model, args.host, report.data, args.intent))
    return None, appendix


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    argv = sys.argv[1:] if argv is None else argv
    report = Report()
    mode, root, target = "arguments", None, None
    try:
        args = options(argv)
        mode = check_mode(args)
        root = os.path.abspath(args.root) if args.root else default_root()
        requested = args.ticket or args.prd or args.record
        if requested:
            target = requested.replace(os.sep, "/")
        target, appendix = collect(args, root, report)
    except Exception as exc:
        message = str(exc) if isinstance(exc, FileNotFoundError) else f"{type(exc).__name__}: {exc}"
        if "--json" not in argv:
            print("[error] " + message)
            return 2
        report.add("error", "arguments" if mode == "arguments" else "execution",
                   "harness-check --help", message)
    if "--json" in argv:
        print(json.dumps(report.document(mode, root, target), ensure_ascii=False, separators=(",", ":")))
    else:
        heading = "harness-check %s | root: %s" % ("PRD" if mode == "prd" else mode, root.replace(os.sep, "/"))
        if mode in ("ticket", "resolution", "prd"):
            heading += " | ticket: " + target
        print(heading)
        report.emit()
        if appendix:
            print()
            print("\n".join(appendix))
    return report.exit_code()


if __name__ == "__main__":
    sys.exit(main())
