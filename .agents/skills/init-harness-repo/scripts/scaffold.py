"""Preview a minimal Harness. Use --write to create missing files or --check to verify them."""
import argparse
import json
import os
from pathlib import Path
import posixpath
import re
import stat
import subprocess
import sys
from urllib.parse import quote, unquote, urlsplit


SPEC = Path(__file__).resolve().parents[1] / "scaffold.md"
ROOTS = ("AGENTS.md", "CLAUDE.md")
FOLDERS = ("harness-improvements", "layers", "layers/layer-1", "layers/layer-1/agents",
           "harness-constraints", "templates")
TOKEN = re.compile(r"{{([A-Z_]+)}}")
LINK = re.compile(r"\]\((<[^>\n]+>|[^)\s]+)(?:\s+\"[^\"\n]*\")?\)")


def relative(value):
    """Use portable names and reject ambiguous aliases before touching the target."""
    value = value.replace("\\", "/")
    for part in value.split("/"):
        if (not part or part != part.strip() or part.endswith(".")
                or re.search(r'[<>:"|?*`\x00-\x1f]', part) or "{{" in part
                or part.casefold() in (".git", ".base-revision", "formal-verification", "runtime-verification")
                or re.fullmatch(r"(?i:con|prn|aux|nul|com[1-9]|lpt[1-9])", part.split(".")[0])):
            raise ValueError(f"unsafe or protected relative path: {value!r}")
    return value


def render(folder, routing, orchestrator, goal):
    if folder.split("/")[0].casefold() in {path.casefold() for path in ROOTS}:
        raise ValueError("the Harness folder collides with a root instruction file")
    if "/" in routing or not routing.endswith(".md") or routing == ".md":
        raise ValueError("routing must be one Markdown filename ending in .md")
    if not goal.strip() or not orchestrator.strip() or orchestrator.splitlines() != [orchestrator]:
        raise ValueError("supply a goal and a single-line orchestrator name")
    values = {
        "HARNESS_DIR": folder, "ROUTING_FILE": routing, "ORCHESTRATOR": orchestrator,
        "HARNESS_GOAL": goal, "TO_ROOT": "/".join(".." for _ in folder.split("/")),
        "HARNESS_URL": quote(folder), "ROUTING_URL": quote(routing),
    }
    files = {}
    parts = re.split(r"^## `([^`\n]+)`[ \t]*\n", SPEC.read_text(encoding="utf-8-sig"), flags=re.M)
    for heading, section in zip(parts[1::2], parts[2::2]):
        blocks = re.findall(r"^```markdown\n(.*?)^```[ \t]*$", section, re.M | re.S)
        if len(blocks) != 1:
            raise ValueError(f"expected one Markdown template for {heading}")
        name, body = (TOKEN.sub(lambda m: values.get(m[1], m[0]), part) for part in (heading, blocks[0]))
        if name in files or "{{" in name or "{{" in body:
            raise ValueError(f"duplicate path or unfilled placeholder: {name}")
        files[name] = body
    # Keep the write boundary independent of the text of the templates.
    route = f"{folder}/{routing}"
    readmes = {f"{folder}/{sub}/README.md" for sub in FOLDERS}
    if files.keys() != {*ROOTS, route, *readmes}:
        raise ValueError("scaffold.md does not match the expected roots, routing file and folder READMEs")
    return files, route, readmes


def redirected(info):
    return stat.S_ISLNK(info.st_mode) or (
        hasattr(info, "st_file_attributes") and info.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT)


def inspect_path(root, name, directory=False):
    """Check every existing ancestor, including junctions and case aliases."""
    path = root
    for part in name.split("/"):
        matches = [s for s in os.listdir(path) if s.casefold() == part.casefold()]
        if not matches:
            return False
        if matches != [part]:
            raise ValueError(f"case collision under {path}: {part} vs {matches}")
        path = path / part
        info = path.lstat()
        if redirected(info):
            raise ValueError(f"redirected scaffold path: {path}")
        if path != root / name or directory:
            if not stat.S_ISDIR(info.st_mode):
                raise ValueError(f"expected a directory: {path}")
        elif not stat.S_ISREG(info.st_mode):
            raise ValueError(f"expected a regular file: {path}")
    return True


def verify(root, files, route, readmes, kept, on_disk, report):
    """Check the proposed graph or reread the created files. Kept content belongs to the User."""
    problems = report["problems"]
    total = missing = 0
    folder = posixpath.dirname(route)
    layer = f"{folder}/layers/layer-1/README.md"
    agents = f"{folder}/layers/layer-1/agents/README.md"
    available = set(files)
    if on_disk:
        available = {name for name in files if inspect_path(root, name)}
        for name in sorted(files.keys() - available):
            problems.append(f"{name}: missing file")
    for name, expected in files.items():
        if name not in available or name in kept:
            continue
        text = (root / name).read_text(encoding="utf-8") if on_disk else expected
        if text != expected:
            problems.append(f"{name}: content differs from the interview and template")
        if "{{" in text:
            problems.append(f"{name}: unfilled placeholder")
        links = set()
        for match in LINK.finditer(text):
            target = match[1].strip("<>")
            url = urlsplit(target)
            if url.scheme or url.netloc:
                report["notes"].append(f"{name}: external link not checked: {target}")
                continue
            total += 1
            dest = name
            if url.path:
                dest = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(url.path)))
            if dest not in available:
                if (dest in files or dest == ".." or dest.startswith(("../", "/", "\\"))
                        or ":" in dest or "\\" in dest or not (root / dest).exists()):
                    problems.append(f"{name}: missing or out-of-scope link {target}")
                    missing += 1
                    continue
            links.add(dest)
        if name == "CLAUDE.md":
            if "@AGENTS.md" not in text.splitlines():
                problems.append("CLAUDE.md: missing @AGENTS.md import")
            continue
        required = readmes | {"AGENTS.md"} if name == route else {route}
        if name == layer:
            required.add(agents)
        elif name == agents:
            required.update((layer, f"{folder}/layers/README.md"))
        for dest in sorted(required - links):
            problems.append(f"{name}: missing route to {dest}")
        if name in (folder + "/layers/README.md", folder + "/harness-constraints/README.md"):
            if not all(s in text for s in ("## Toggle", "- [x] Enabled:", "`[x]`", "`[ ]`", "Only the User")):
                problems.append(f"{name}: incomplete toggle rule")
    report.update(links=total, missing_links=missing)


def ignored_paths(root, names, report):
    """Use Git's actual rules, including global excludes and explicit re-inclusions."""
    if not names:
        return
    try:
        proc = subprocess.run(["git", "--no-optional-locks", "-C", str(root),
                               "check-ignore", "-v", "-z", "--stdin"],
                              input=b"".join(os.fsencode(n) + b"\0" for n in names),
                              capture_output=True, timeout=20)
        if proc.returncode not in (0, 1):
            raise ValueError(proc.stderr.decode("utf-8", "replace").strip() or "Git failed")
        fields = proc.stdout.split(b"\0")[:-1]
        if len(fields) % 4:
            raise ValueError("unexpected git check-ignore output")
        for i in range(0, len(fields), 4):
            source, line, rule, path = (os.fsdecode(v) for v in fields[i:i + 4])
            if not rule.startswith("!"):
                report["ignored"].append({"path": path, "source": source, "line": line,
                                          "rule": rule, "kept": path in report["kept"]})
        report["git"] = "checked"
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        report["git"] = "unavailable"
        report["notes"].append(f"Git ignore rules could not be checked: {exc}")


def run(args, report):
    if redirected(args.root.lstat()):
        raise ValueError(f"redirected repository root: {args.root}")
    root = args.root.resolve(strict=True)
    if not root.is_dir() or any(p.casefold() in (".git", "formal-verification", "runtime-verification")
                                for p in root.parts):
        raise ValueError(f"expected a repository root outside Git internals and verification storage: {root}")
    folder, routing = relative(args.folder), relative(args.routing)
    goal = args.goal.replace("\r\n", "\n").replace("\r", "\n")
    files, route, readmes = render(folder, routing, args.orchestrator, goal)
    keep = {relative(n) for n in args.keep}
    report.update(root=str(root), folder=folder, routing=routing, orchestrator=args.orchestrator, goal=goal)
    existing = {name for name in files if inspect_path(root, name)}
    if inspect_path(root, folder, directory=True):
        existing.add(folder)
    if keep - existing:
        raise ValueError(f"--keep must name existing scaffold paths: {sorted(keep - existing)}")
    report["kept"] = sorted(keep)
    report["merge"] = {name: files[name] for name in ROOTS if name in keep}
    if report["merge"]:
        report["notes"].append("Merge the supplied root instructions by hand. Session routing is unverified until then.")
    if keep & files.keys():
        report["notes"].append("Kept files are preserved. Review their content and outgoing routes manually.")
    owned = [name for name in files if name not in keep]
    if not owned:
        report["notes"].append("All files kept. No generated content to verify.")
    if not args.check:
        report["conflicts"] = sorted(existing - keep)
        report["planned"] = [name for name in files if name not in existing]
        if report["conflicts"]:
            report["notes"].append("Resolve existing paths with the User before writing.")
            return 1
        verify(root, files, route, readmes, keep, False, report)
        if report["problems"]:
            return 1
        if args.write:
            for name in owned:
                path = root / name
                if inspect_path(root, name):
                    raise ValueError(f"path appeared after preview: {name}")
                path.parent.mkdir(parents=True, exist_ok=True)
                if path.parent.resolve(strict=True) != path.parent:
                    raise ValueError(f"redirected parent: {path.parent}")
                with path.open("xb") as stream:
                    report["created"].append(name)
                    stream.write(files[name].encode("utf-8"))
    if args.write or args.check:
        verify(root, files, route, readmes, keep, True, report)
    # A kept entry point can be ignored even when Git sees every new file.
    ignored_paths(root, [n for n in files if not args.check or n in existing], report)
    if report["ignored"]:
        report["notes"].append("Ask the User about ignored paths. No Git rules were changed.")
    return 1 if report["problems"] else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="existing target repository (default: cwd)")
    parser.add_argument("--folder", default="docs-harness", help="repository-relative Harness folder")
    parser.add_argument("--orchestrator", default="BALE")
    parser.add_argument("--goal", required=True, help="the User's wording")
    parser.add_argument("--routing", default="INDEX.md", help="single .md filename")
    parser.add_argument("--keep", nargs="+", action="extend", default=[], metavar="PATH",
                        help="exact existing path(s) the User explicitly chose to preserve")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--write", action="store_true", help="create missing files and verify on disk")
    modes.add_argument("--check", action="store_true", help="verify on disk without creating or fixing files")
    parser.add_argument("--json", action="store_true", help="emit one machine-readable report")
    args = parser.parse_args()
    report = {"mode": "write" if args.write else "check" if args.check else "preview",
              "planned": [], "created": [], "kept": [], "conflicts": [], "merge": {}, "links": 0,
              "missing_links": 0, "git": "not run", "ignored": [], "problems": [], "notes": []}
    try:
        code = run(args, report)
    except (OSError, ValueError, RuntimeError) as exc:
        report["problems"].append(str(exc))
        if report["created"]:
            report["notes"].append("Write interrupted. Inspect the listed files before resuming.")
        code = 2
    report["exit"] = code
    report["notes"] = list(dict.fromkeys(report["notes"]))
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"Scaffold {report['mode']} | {report.get('root', args.root)}")
        for field in ("planned", "created", "kept", "conflicts", "problems", "notes"):
            if field == "planned" and report["created"]:
                continue
            for message in report[field]:
                print(f"{field}: {message}")
        for item in report["ignored"]:
            label = "ignored (kept)" if item["kept"] else "ignored"
            print(label + ": {path} ({source}:{line}: {rule})".format(**item))
        for name, text in report["merge"].items():
            print(f"--- Merge manually into {name} ---\n{text}")
        print(f"Local links checked: {report['links']} | missing: {report['missing_links']} | "
              f"Git: {report['git']} | exit {code}")
    return code


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
