"""Offline structural checks for the public coordinator."""
import os
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[4]
REQUIRED = (
    "AGENTS.md", "README.md", ".agents/README.md",
    "R&D/README.md", "harness-improvements/README.md",
    "docs-harness/README.md", "docs-harness/INDEX.md", "docs-harness/PERSONA.md",
    "docs-harness/UBIQUITOUS-LANGUAGES.md", "docs-harness/templates/README.md",
    "docs-harness/harness-constraints/README.md",
    "docs-harness/harness-constraints/operations.md",
)
LINK = re.compile(r"\]\(([^)\n]+)\)")


def check(root):
    for name in REQUIRED:
        if not (root / name).is_file():
            yield f"Missing {name}"
    catalog = root / ".agents/README.md"
    content = catalog.read_text("utf8") if catalog.is_file() else ""
    skills = set(re.findall(r"\(skills/([a-z0-9-]+)/SKILL\.md\)", content))
    for host in (".agents", ".claude"):
        for entry in (root / host / "skills").glob("*/SKILL.md"):
            if entry.parent.name not in skills:
                yield f"Unlisted skill {entry.relative_to(root)}"
    for skill in sorted(skills):
        for host in (".agents", ".claude"):
            entry = root / host / "skills" / skill / "SKILL.md"
            body = entry.read_text("utf8") if entry.is_file() else ""
            header = body.split("\n---\n", 1)[0].splitlines()
            if not header or header[0] != "---" or f"name: {skill}" not in header:
                yield f"Invalid skill {entry.relative_to(root)}"
            elif host == ".claude" and f"../../../.agents/skills/{skill}/SKILL.md" not in LINK.findall(body):
                yield f"Wrong adapter {entry.relative_to(root)}"

    pages = list(root.glob("*.md"))
    for folder in ("docs-harness", ".agents", ".claude", "R&D", "harness-improvements"):
        pages.extend((root / folder).rglob("*.md"))
    for page in sorted(pages):
        text = re.sub(r"(?ms)^\x60{3}.*?^\x60{3}", "", page.read_text("utf8"))
        for link in LINK.findall(text):
            url = urlsplit(link)
            if url.scheme or url.netloc or not url.path:
                continue
            path = Path(unquote(url.path))
            target = page.parent / path
            # Normalize relative components without opening private submodules.
            target = Path(os.path.abspath(target))
            rel = page.relative_to(root)
            if not target.is_relative_to(root):
                yield f"{rel}: outside repository {link}"
            elif not target.is_relative_to(root / "harness-vault") and not target.exists():
                yield f"{rel}: broken link {link}"


if __name__ == "__main__":
    errors = list(check(ROOT))
    if errors:
        print(*errors, sep="\n", file=sys.stderr)
        sys.exit(1)
    print("Public harness structure and local links OK.")
