"""Plan a Harness sync or check protected consumer data. Never apply changes."""
import argparse
from collections import Counter
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

PREVIOUS = "formal-verification"
STORES = ("docs-harness/formal-verification", "docs-harness/runtime-verification")
PLAN_DIRS = ("docs-harness/plans/active", "docs-harness/plans/completed")
GUIDES = {path + "/README.md" for path in STORES}
MARKER = "docs-harness/.base-revision"
SKILLS = (".agents/skills/", ".claude/skills/")
PROJECT_FOLDERS = ("business-verification", "domain", "onboarding", "project-constraints", "proposed-constraints",
                   "tickets/active", "tickets/completed")


def local(root, name):
    parts = name.split("/")
    if (not name or "\\" in name or ":" in name or any(ord(c) < 32 for c in name)
            or any(p.casefold() in ("", ".", "..", ".git") or p.endswith((" ", ".")) for p in parts)):
        raise ValueError(f"expected a repository-relative file path: {name!r}")
    path = root / name
    if path.resolve() != path or path.is_symlink():
        raise ValueError(f"review redirected path before sync: {name}")
    return path


def protected(root):
    hashes = {}
    # Explicit enumeration propagates unreadable-directory errors.
    def collect(folder):
        for path in folder.iterdir():
            name = path.relative_to(root).as_posix()
            path = local(root, name)
            if path.is_dir():
                collect(path)
            elif not path.is_file():
                raise ValueError(f"review non-file before sync: {name}")
            elif name not in GUIDES:
                hashes[name] = hashlib.sha256(path.read_bytes()).hexdigest()

    for name in (PREVIOUS, *STORES, *PLAN_DIRS):
        folder = local(root, name)
        if folder.exists():
            collect(folder)
    return hashes


def shared(name):
    key = name.casefold()
    # Both lifecycle lists reference records that belong to this checkout.
    if any(key == path or key.startswith(path + "/") for path in PLAN_DIRS):
        return False
    # Only the canonical guide can travel. Preserve all personal, old and
    # as-yet unregistered files, including the local ignore rule.
    if any(key == path or key.startswith(path + "/") for path in STORES):
        return name in GUIDES
    if key == "agents.md":
        return True
    return key.startswith(("docs-harness/", ".agents/", ".claude/")) and "evals" not in key.split("/")


def candidate(root, name):
    path = local(root, name)
    return shared(name) and not path.is_dir()


def git(root, *args, data=None):
    """Read local Git data without optional index writes or fetching missing objects."""
    proc = subprocess.run(["git", "--no-optional-locks", "-C", str(root), *args],
                          input=data, capture_output=True, timeout=60,
                          env=dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0"))
    if proc.returncode:
        raise ValueError(proc.stderr.decode("utf-8", "replace").strip() or f"Git {args[0]} failed")
    return proc.stdout


def git_paths(root, *args):
    return set(git(root, *args).decode("utf-8").rstrip("\0").split("\0")) - {""}


def files(root):
    """Inventory a supplied directory snapshot without following redirected folders."""
    for path in root.iterdir():
        if path.name == ".git":
            continue
        path = local(root, path.name)
        if path.is_dir():
            for child in files(path):
                yield path.name + "/" + child
        elif path.is_file():
            yield path.name


def baseline(base, root, revision, snapshot):
    if revision is not None and not revision.strip():
        raise ValueError("empty --baseline, supply a verified revision")
    if not revision and snapshot:
        return None, "snapshot"
    source = "explicit"
    if not revision:
        marker = local(root, MARKER)
        if not marker.exists():
            return None, "no marker"
        line = marker.read_text(encoding="utf-8-sig").strip()
        match = re.fullmatch(r"([0-9a-fA-F]{40}|[0-9a-fA-F]{64})(\s+plus uncommitted .+)?", line)
        if not match:
            raise ValueError(f"invalid {MARKER}, supply --baseline or --baseline-dir")
        if match[2]:
            return None, "marker includes uncommitted changes"
        revision, source = match[1], MARKER
    if not (base / ".git").exists():
        raise ValueError("a Git baseline needs the base checkout root")
    try:
        commit = git(base, "rev-parse", "--verify", "--end-of-options", revision + "^{commit}")
    except ValueError as exc:
        raise ValueError(f"cannot resolve baseline {revision!r} in {base}: {exc}") from exc
    return commit.decode("ascii").strip(), source


def originals(base, revision, snapshot, names):
    """Saved phase-one files override Git. Read selected Git blobs in one batch."""
    result = {}
    if snapshot:
        for name in names:
            path = local(snapshot, name)
            if path.exists():
                if not path.is_file():
                    raise ValueError(f"expected an individual baseline file: {name}")
                result[name] = path.read_bytes()
    if not revision or len(result) == len(names):
        return result
    blobs = {}
    for row in git(base, "ls-tree", "-rz", revision).split(b"\0"):
        if not row:
            continue
        meta, raw = row.split(b"\t", 1)
        name = raw.decode("utf-8")
        if name in names and name not in result:
            mode, kind, oid = meta.split()
            if kind != b"blob" or mode == b"120000":
                raise ValueError(f"baseline is not a regular file: {name}")
            blobs[name] = oid
    if blobs:
        stream = io.BytesIO(git(base, "cat-file", "--batch", data=b"\n".join(blobs.values()) + b"\n"))
        for name, oid in blobs.items():
            header = stream.readline().split()
            if len(header) != 3 or header[:2] != [oid, b"blob"]:
                raise ValueError(f"unavailable baseline blob: {name}")
            result[name] = stream.read(int(header[2]))
            if stream.read(1) != b"\n":
                raise ValueError(f"incomplete baseline blob: {name}")
    return result


def discover(base, revision, snapshot):
    if revision:
        names = git_paths(base, "diff", "--no-ext-diff", "--no-textconv", "--no-renames",
                          "--name-only", "-z", revision, "--")
        names.update(git_paths(base, "ls-files", "-z", "--others", "--exclude-standard"))
    elif (base / ".git").exists():
        names = git_paths(base, "ls-files", "-z", "--cached", "--others", "--exclude-standard",
                          "--", "AGENTS.md", "docs-harness", ".agents", ".claude")
    else:
        names = set(files(base))
    if snapshot:
        names.update(files(snapshot))
    return names


def exclusion(root, name, installed):
    """The normal guard owns private stores, base-only paths and evals."""
    local(root, name)
    if not shared(name):
        return "protected or outside shared Harness scope"
    key = name.casefold()
    if key.startswith((".agents/", ".claude/")) and not key.startswith(SKILLS):
        return "host files use their own installation steps"
    if key in (MARKER, "docs-harness/harness-handoff.md") or "__pycache__" in key.split("/"):
        return "consumer metadata or local settings"
    for folder in PROJECT_FOLDERS:
        prefix = "docs-harness/" + folder + "/"
        if key.startswith(prefix) and key != prefix + "readme.md":
            return "project records"
    if installed and key.startswith(SKILLS) and not key.startswith(installed):
        return "skill tree not installed"
    return None


def normalized(data):
    """Compare UTF-8 text ignoring EOL style and one final newline. Keep binary bytes exact."""
    if b"\0" not in data:
        try:
            data.decode("utf-8")
        except UnicodeDecodeError:
            pass
        else:
            return data.replace(b"\r\n", b"\n").replace(b"\r", b"\n").removesuffix(b"\n") + b"\n"
    return data


def preview_merge(current, original, proposed):
    """Ask Git to merge disposable inputs. No conflict markers reach the consumer."""
    with tempfile.TemporaryDirectory(prefix="harness-merge-") as tmp:
        for label, content in zip(("local", "old", "new"), (current, original, proposed)):
            (Path(tmp) / label).write_bytes(content)
        result = subprocess.run(["git", "merge-file", "--stdout", "local", "old", "new"],
                                cwd=tmp, capture_output=True, timeout=60)
        if 1 <= result.returncode <= 127:
            return None
        if result.returncode:
            raise ValueError(result.stderr.decode("utf-8", "replace").strip() or "merge preview failed")
        return result.stdout


def classify(base, root, name, previous):
    """Return the action, its reason and the expected content of a proposed edit."""
    source, target = local(base, name), local(root, name)
    if not source.exists():
        if target.exists():
            return "conflict", "missing from base, preserve consumer file", None
        return "skip", "absent on both sides", None
    if not source.is_file() or (target.exists() and not target.is_file()):
        return "conflict", "expected individual regular files", None
    new = normalized(source.read_bytes())
    if not target.exists():
        for parent in target.parents:
            if parent == root:
                break
            if parent.exists() and not parent.is_dir():
                return "conflict", "consumer parent is not a directory", None
        return "copy", "missing in consumer", new
    current = normalized(target.read_bytes())
    if new == current:
        return "skip", "already current", None
    if previous is None:
        return "conflict", "different local file without a common baseline", None
    old = normalized(previous)
    if old == new:
        return "skip", "only the consumer changed", None
    if current == old:
        return "copy", "consumer matches baseline", new
    try:
        for content in (old, current, new):
            if b"\0" in content:
                return "conflict", "both sides changed binary data", None
            content.decode("utf-8")
    except UnicodeDecodeError:
        return "conflict", "both sides changed non-UTF-8 data", None
    merged = preview_merge(current, old, new)
    if merged is None:
        return "conflict", "overlapping changes", None
    if merged == current:
        return "skip", "consumer already includes the base change", None
    return "merge", "clean three-way preview, preserve local edits", merged


def check_mirrors(root, rows, projected, installed):
    """Do not widen an agreed list to repair the second installed skill tree."""
    for row in rows:
        name = row["path"]
        if name not in projected:
            continue
        other = SKILLS[1] if name.startswith(SKILLS[0]) else SKILLS[0]
        twin = other + name.split("/", 2)[2]
        if other not in installed and twin not in projected:
            continue
        expected = projected.get(twin)
        if expected is None:
            path = local(root, twin)
            if path.is_file():
                expected = hashlib.sha256(normalized(path.read_bytes())).digest()
        if expected != projected[name]:
            row.update(action="conflict", reason=f"would diverge from {twin}", backup=False)


def plan_entries(data):
    """Keep project-specific plan links in INDEX even on a clean text merge."""
    return re.findall(rb"\]\((?:\./)?plans/(?:active|completed)/(?!README\.md[)#])[^)\r\n]+\)",
                      data, re.IGNORECASE)


def plan_sync(args, root, hashes):
    base = args.plan.resolve(strict=True)
    if not base.is_dir() or base == root:
        raise ValueError("supply separate base and consumer directories")
    snapshot = args.baseline_dir.resolve(strict=True) if args.baseline_dir else None
    if snapshot and (not snapshot.is_dir() or snapshot in (base, root)):
        raise ValueError("supply a separate baseline directory")
    revision, source = baseline(base, root, args.baseline, snapshot)
    explicit = args.list is not None or bool(args.paths)
    names = set(args.paths) if explicit else discover(base, revision, snapshot)
    installed = tuple(p for p in SKILLS if (root / p).is_dir())
    excluded = {name: exclusion(root, name, installed) for name in sorted(names)}
    allowed = {name for name in names if not excluded[name]}
    old = originals(base, revision, snapshot, allowed)
    tracked = set()
    if (root / ".git").exists():
        tracked = git_paths(root, "ls-files", "-z", "--cached", "--",
                            "AGENTS.md", "docs-harness", ".agents", ".claude")
    rows, projected = [], {}
    for name, reason in excluded.items():
        if reason:
            action = "skip"
        else:
            action, reason, result = classify(base, root, name, old.get(name))
            if result is not None and name.casefold() == "docs-harness/index.md":
                path = local(root, name)
                current = path.read_bytes() if path.is_file() else b""
                if plan_entries(current) != plan_entries(result):
                    action, reason = "conflict", "preserve the consumer's plan links in INDEX"
            if result is not None and name.startswith(SKILLS):
                projected[name] = hashlib.sha256(result).digest()
        backup = action in ("copy", "merge") and name not in tracked and (root / name).is_file()
        rows.append(dict(path=name, action=action, reason=reason, backup=backup))
    check_mirrors(root, rows, projected, installed)
    counts = Counter(row["action"] for row in rows)
    return dict(root=root.as_posix(), base=base.as_posix(), protected=hashes,
                baseline=revision, baseline_source=source,
                baseline_dir=snapshot.as_posix() if snapshot else None,
                scope="explicit" if explicit else "changes" if revision else "inventory",
                counts={action: counts[action] for action in ("copy", "merge", "skip", "conflict")},
                backup_count=sum(row["backup"] for row in rows),
                items=rows)


def print_plan(report):
    print(f"Sync plan (read only) | {report['scope']} | {report['base']} -> {report['root']}")
    print("Baseline:", report["baseline"] or report["baseline_source"])
    if report["baseline_dir"]:
        print("Saved files:", report["baseline_dir"])
    counts = " | ".join(f"{name}: {count}" for name, count in report["counts"].items())
    print(f"{counts} | backups: {report['backup_count']}")
    for item in report["items"]:
        backup = " [backup first]" if item["backup"] else ""
        print(f"{item['action']:8} {item['path']}{backup} - {item['reason']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="consumer checkout")
    parser.add_argument("paths", nargs="*", help="proposed individual file paths, with forward slashes")
    parser.add_argument("--list", type=Path, help="UTF-8 file containing one proposed path per line")
    parser.add_argument("--before", type=Path, help="compare protected files to the pre-sync JSON report")
    parser.add_argument("--plan", type=Path, metavar="BASE", help="preview a sync from this base working tree")
    parser.add_argument("--baseline", metavar="REV", help="agreed Git revision in BASE, overrides .base-revision")
    parser.add_argument("--baseline-dir", type=Path, metavar="DIR",
                        help="baseline snapshot, or saved files overriding --baseline for individual paths")
    parser.add_argument("--json", action="store_true", help="emit the plan as JSON usable with --before")
    args = parser.parse_intermixed_args()
    if not args.plan and (args.baseline is not None or args.baseline_dir or args.json):
        parser.error("--baseline, --baseline-dir and --json require --plan BASE")
    if args.plan and args.before:
        parser.error("run --before separately after the sync")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        root = args.root.resolve(strict=True)
        if not root.is_dir():
            raise ValueError("expected a checkout directory")
        current = protected(root)
        if args.before:
            before = json.loads(args.before.read_bytes())
            prior = before["protected"]
            if before["root"] != root.as_posix() or not isinstance(prior, dict):
                raise ValueError("wrong consumer or invalid pre-sync report")
            changed = sorted(k for k in prior.keys() | current.keys() if prior.get(k) != current.get(k))
            if changed:
                print(json.dumps({"changed": changed}, indent=2))
                return 1
        report = {"root": root.as_posix(), "protected": current, "review": [], "skip": []}
        if args.list:
            args.paths.extend(args.list.read_text(encoding="utf-8-sig").splitlines())
        if args.plan:
            plan = plan_sync(args, root, current)
            if args.json:
                print(json.dumps(plan, sort_keys=True, indent=2))
            else:
                print_plan(plan)
            return 1 if plan["counts"]["conflict"] else 0
        for name in args.paths:
            report["review" if candidate(root, name) else "skip"].append(name)
        print(json.dumps(report, sort_keys=True, indent=2))
        return 0
    except (OSError, RuntimeError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print(f"Cannot check sync: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
