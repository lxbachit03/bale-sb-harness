"""Local Windows migration for BaleSBH. Run via the adjacent PowerShell commands."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
VAULT = ROOT / "harness-vault"
CONFIG = json.loads((ROOT / "bootstrap/requirements.json").read_text("utf-8"))
SKILLS = ROOT / ".agents/skills"
CHECK = SKILLS / "harness-check/scripts/harness_check.py"
SOURCES = json.loads((ROOT / "docs-harness/harness-routing/registry.yaml").read_text("utf-8"))["sources"]
REPOS = {ROOT: CONFIG["root"], VAULT: CONFIG["vault"]}
for item in SOURCES:
    path = ROOT / item["path"]
    if path.parent != VAULT / "10 - Harnesses" or path.name != item["alias"]:
        raise ValueError("Unexpected Harness path in registry")
    REPOS[path] = item["origin"]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def safe(path):
    """Do not follow junctions, symlinks or other reparse points in the checkout."""
    part = ROOT
    for name in path.relative_to(ROOT).parts:
        require(name not in ("..", "."), "Unsafe path")
        part /= name
        try:
            info = part.lstat()
        except FileNotFoundError:
            continue
        require(not stat.S_ISLNK(info.st_mode) and not getattr(info, "st_file_attributes", 0)
                & stat.FILE_ATTRIBUTE_REPARSE_POINT, f"Linked path: {part}")
    return path


def git(repo, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    cmd = ["git", "--no-optional-locks", "-c", "submodule.recurse=false",
           "-c", "core.longpaths=true", *args]
    p = subprocess.run(cmd, cwd=repo, env=env, stdout=subprocess.PIPE, text=True,
                       encoding="utf-8", errors="replace", timeout=300)
    require(p.returncode == 0, f"{repo.name}: git {args[0]} failed")
    return p.stdout.strip()


def origin_ok(url, expected):
    return url.removesuffix(".git").casefold() in {
        prefix + expected.casefold() for prefix in
        ("https://github.com/", "git@github.com:", "ssh://git@github.com/")}


def identity(repo):
    require(safe(repo / ".git").exists(), f"{repo.name} missing. Run setup.ps1")
    require(Path(git(repo, "rev-parse", "--show-toplevel")).resolve() == repo,
            f"Unexpected checkout at {repo}")
    require(origin_ok(git(repo, "config", "--local", "--get", "remote.origin.url"), REPOS[repo]),
            f"{repo.name}: unexpected origin, expected {REPOS[repo]}")
    return git(repo, "rev-parse", "HEAD")


def parent(repo):
    return ROOT if repo == VAULT else VAULT


def pin(repo, revision="HEAD"):
    owner = parent(repo)
    rel = repo.relative_to(owner).as_posix()
    line = git(owner, "ls-tree", revision, "--", rel)
    require(line.startswith("160000 commit ") and line.endswith("\t" + rel), f"Missing gitlink: {rel}")
    return line.split()[2]


def clean(repo):
    require(not git(repo, "diff", "--cached", "--name-only", "--ignore-submodules=none"),
            f"{repo.name}: staged changes. Save or commit them first.")
    require(not git(repo, "status", "--porcelain", "-uall", "--ignore-submodules=all"),
            f"{repo.name}: local changes. Save or commit them first.")
    branch = git(repo, "branch", "--show-current")
    require(branch == "main" or (not branch and repo != ROOT),
            f"{repo.name}: expected main, found {branch or 'detached HEAD'}")
    for marker in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "rebase-merge", "rebase-apply", "REVERT_HEAD"):
        require(not (repo / git(repo, "rev-parse", "--git-path", marker)).exists(),
                f"{repo.name}: finish current Git operation first")
    return branch


def initialize(repo):
    owner = parent(repo)
    rel = repo.relative_to(owner).as_posix()
    key = "submodule." + repo.name
    pin(repo)
    require(not git(owner, "diff", "--cached", "--name-only", "--", rel, ".gitmodules")
            and not git(owner, "diff", "--name-only", "--", ".gitmodules"),
            f"{repo.name}: review local changes to gitlink or .gitmodules first")
    require(git(owner, "config", "-f", ".gitmodules", "--get", key + ".path") == rel,
            f"{repo.name}: invalid submodule path")
    url = git(owner, "config", "-f", ".gitmodules", "--get", key + ".url")
    require(origin_ok(url, REPOS[repo]), f"{repo.name}: unexpected submodule URL")
    git(owner, "submodule", "init", "--", rel)
    require(origin_ok(git(owner, "config", "--local", "--get", key + ".url"), REPOS[repo]),
            f"{repo.name}: unexpected local URL")
    git(owner, "submodule", "update", "--checkout", "--", rel)


def setup(preview):
    identity(ROOT)
    for repo in list(REPOS)[1:]:
        if not safe(repo / ".git").exists():
            require(not repo.exists() or not any(repo.iterdir()), f"Occupied directory: {repo}")
            print("Initialize pinned checkout:", repo)
            if preview:
                continue
            initialize(repo)
        current = identity(repo)
        require(current == pin(repo), f"{repo.name}: pin mismatch. Review local work, then run sync.ps1.")
        if not git(repo, "branch", "--show-current"):
            main = git(repo, "branch", "--list", "main")
            if main and git(repo, "rev-parse", "main") != current:
                print(f"[info] {repo.name}: main differs. Keeping detached pin.")
                continue
            clean(repo)
            print("Attach main at pin:", repo.name)
            if not preview:
                git(repo, "switch", *([] if main else ["-c"]), "main")


def sync(preview):
    # Only the root follows origin/main. Each child follows its parent's recorded SHA.
    states = {r: (identity(r), clean(r)) for r in REPOS}
    targets = {}
    for repo, (head, branch) in states.items():
        if not branch:
            require(head == pin(repo), f"{repo.name}: detached work differs from pin. Review first.")
        if not preview:
            git(repo, "fetch", "--no-recurse-submodules", "origin", "refs/heads/main:refs/remotes/origin/main")
        target = git(repo, "rev-parse", "origin/main") if repo == ROOT else pin(repo, targets[parent(repo)])
        require(git(repo, "merge-base", head, target) == head,
                f"{repo.name}: not a fast-forward. Review local commits or a pin rollback.")
        require(git(repo, "merge-base", target, "origin/main") == target,
                f"{repo.name}: target not reachable from origin/main")
        targets[repo] = target
        print(f"{repo.name}: {head[:10]} -> {target[:10]}")
    if preview:
        print("Preview uses cached origin/main only. No fetch or checkout.")
        return
    for repo, target in targets.items():
        head, branch = states[repo]
        require((identity(repo), clean(repo)) == states[repo], f"{repo.name}: checkout changed")
        if head != target:
            if branch:
                git(repo, "merge", "--ff-only", "--no-overwrite-ignore", target)
            else:
                git(repo, "switch", "--no-overwrite-ignore", "--detach", target)
        require(identity(repo) == target, f"{repo.name}: wrong revision")


def verify_tools():
    require(shutil.which("git"), "Git missing. Run setup.ps1 -InstallPrerequisites.")
    version = git(ROOT, "--version")
    minimum = CONFIG["required"]["git"]["minimum"]
    require(tuple(map(int, re.search(r"\d+\.\d+", version)[0].split("."))) >=
            tuple(map(int, minimum.split("."))), "Upgrade Git to " + minimum + " or later")
    print(version, "| Python", sys.version.split()[0])


def doctor(full=False, pph=False):
    errors = []
    for tool, purpose in CONFIG["optional"].items():
        available = shutil.which(tool)
        if tool in ("Obsidian", "brave") and not available:
            exe = "Obsidian/Obsidian.exe" if tool == "Obsidian" else "BraveSoftware/Brave-Browser/Application/brave.exe"
            available = any((Path(os.environ[k]) / d / exe).is_file() for k in
                            ("LOCALAPPDATA", "PROGRAMFILES", "PROGRAMFILES(X86)") if k in os.environ
                            for d in ("", "Programs"))
        print("[found]" if available else "[optional, not detected]", tool, "-", purpose)
    for repo in REPOS:
        try:
            head = identity(repo)
            branch = git(repo, "branch", "--show-current") or "detached"
            dirty = git(repo, "status", "--porcelain", "--ignore-submodules=all")
            print(repo.name, head[:10], branch, "local changes" if dirty else "clean")
            if repo != ROOT:
                require(head == pin(repo), f"{repo.name}: pin mismatch")
        except (ValueError, OSError, subprocess.SubprocessError) as e:
            errors.append(str(e))
    for host in (".agents", ".claude"):
        folder = ROOT / host / "skills/visual-explainer"
        deps = json.loads((folder / "package.json").read_text("utf-8"))["dependencies"]
        missing = [name for name in deps if not (folder / "node_modules" / name / "package.json").is_file()]
        if missing:
            print(f"[optional] {host}: missing {', '.join(missing)}. Run setup.ps1 -InstallVisualExplainer.")
    for script, args in [(CHECK, ["--no-save"] if full else ["--quick"]), (CHECK, ["--deep"])]:
        if subprocess.run([sys.executable, "-I", "-B", script, *args], cwd=ROOT).returncode:
            errors.append(f"Check failed: {args}")
    if pph and subprocess.run([sys.executable, "-I", "-B", SKILLS / "harness-router/scripts/route.py",
                               "PPH"], cwd=ROOT).returncode:
        errors.append("Check PPH_ROOT or workspace.local.yaml")
    require(not errors, "\n".join(errors))
    print("Vault:", VAULT)


def install_visual(preview):
    for host in (".agents", ".claude"):
        folder = safe(ROOT / host / "skills/visual-explainer")
        safe(folder / "node_modules")
        require((folder / "package-lock.json").is_file(), "Missing Visual Explainer lockfile")
        print("npm ci --ignore-scripts:", folder)
        if not preview:
            npm = shutil.which("npm.cmd")
            require(npm, "Install Node.js LTS with npm first")
            subprocess.run([npm, "ci", "--ignore-scripts", "--no-audit", "--no-fund"], cwd=folder, check=True)

SETTINGS = ("workspace.local.yaml", "harness-vault/.obsidian/hotkeys.json",
            "harness-vault/.obsidian/workspace.json")
N8N = "harness-vault/1 - R&D/n8n/data/"
MANIFEST = "manifest.json"


def allowed(name, include):
    require(isinstance(name, str) and name and (name in SETTINGS or
            (include and name.startswith(N8N))), "Unexpected archive entry")
    for part in name.split("/"):
        require(part and part == part.rstrip(" .") and not part.casefold().startswith(".git")
                and not re.search(r'[\\:*?"<>|\x00-\x1f~]', part)
                and not re.fullmatch(r"(?i)(con|prn|aux|nul|com[0-9¹²³]|lpt[0-9¹²³])(\..*)?", part),
                f"Unsafe name: {name!r}")
    return safe(ROOT / PurePosixPath(name))


def data_files(include):
    for name in SETTINGS:
        path = allowed(name, include)
        if path.exists():
            require(path.is_file(), f"Not a file: {path}")
            yield name
    if include:
        base = safe(ROOT / N8N)
        require(base.is_dir() and (base / "database.sqlite").is_file(), "Missing n8n SQLite volume")
        def fail(error):
            raise error
        for folder, dirs, files in os.walk(base, onerror=fail):
            for name in dirs + files:
                path = Path(folder) / name
                rel = path.relative_to(ROOT).as_posix()
                allowed(rel, include)
                if name in files:
                    require(path.is_file(), f"Not a regular file: {path}")
                    yield rel


def transfer(source, output=None):
    digest = hashlib.sha256()
    size = 0
    while block := source.read(1024 * 1024):
        digest.update(block)
        size += len(block)
        if output is not None:
            output.write(block)
    return {"size": size, "sha256": digest.hexdigest()}


def backup(archive, include, preview):
    require(archive.parent.is_dir(), "Create the destination directory first")
    require(not archive.exists(), "Archive already exists. Choose a new name.")
    names = sorted(data_files(include))
    require(names, "No local settings found. Git already carries shared settings.")
    print("Selected files:", len(names), "including n8n" if include else "settings only")
    if preview:
        return
    reference = {}
    # Exclusive creation avoids replacing an earlier backup.
    with archive.open("xb") as stream:
        try:
            with zipfile.ZipFile(stream, "w", zipfile.ZIP_DEFLATED) as z:
                for name in names:
                    path = allowed(name, include)
                    before = path.stat()
                    with path.open("rb") as source, z.open(name, "w", force_zip64=True) as target:
                        reference[name] = transfer(source, target)
                    after = path.stat()
                    require((before.st_size, before.st_mtime_ns) == (after.st_size, after.st_mtime_ns),
                            f"Changed during backup: {name}")
                z.writestr(MANIFEST, json.dumps({"version": 1, "files": reference}, sort_keys=True))
        except BaseException:
            stream.close()
            archive.unlink()
            raise
    print("Created ZIP (not encrypted):", archive)


def restore(archive, include, preview):
    with zipfile.ZipFile(archive) as z:
        names = z.namelist()
        require(len(names) == len({n.casefold() for n in names}) and MANIFEST in names,
                "Missing manifest or duplicate filenames")
        require(z.getinfo(MANIFEST).file_size <= 16 * 1024 * 1024, "Manifest too large")
        meta = json.loads(z.read(MANIFEST))
        require(isinstance(meta, dict) and meta.get("version") == 1 and isinstance(meta.get("files"), dict)
                and meta["files"] and set(meta["files"]) == set(names) - {MANIFEST}, "Invalid manifest")
        pending = []
        for name, record in meta["files"].items():
            path = allowed(name, include)
            info = z.getinfo(name)
            require(not info.is_dir() and not stat.S_ISLNK(info.external_attr >> 16)
                    and isinstance(record, dict) and info.file_size == record.get("size"),
                    f"Invalid file: {name}")
            if path.exists():
                require(path.is_file(), f"Occupied path: {name}")
                with path.open("rb") as old:
                    require(transfer(old) == record, f"Different local file, restore refused: {name}")
            else:
                pending.append(name)
        require(sum(meta["files"][n]["size"] for n in pending) <= shutil.disk_usage(ROOT).free,
                "Insufficient free space for restore")
        if any(n.startswith(N8N) for n in pending):
            volume = safe(ROOT / N8N)
            require(not volume.exists() or not any(volume.iterdir()), "Cannot merge into an existing n8n volume")
        # Verify every member before creating the first file. Never extract arbitrary ZIP paths.
        for name, record in meta["files"].items():
            with z.open(name) as source:
                require(transfer(source) == record, f"Checksum failed: {name}")
        print(f"Verified {len(names)-1} files. New: {len(pending)}. Existing identical: {len(names)-1-len(pending)}.")
        if preview:
            return
        created = []
        try:
            for name in pending:
                path = allowed(name, include)
                path.parent.mkdir(parents=True, exist_ok=True)
                with z.open(name) as source, allowed(name, include).open("xb") as target:
                    created.append(path)
                    require(transfer(source, target) == meta["files"][name], f"Restore failed: {name}")
        except BaseException:
            for path in reversed(created):
                path.unlink()
            raise


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="action", required=True)
    for action in ("setup", "doctor", "sync", "backup", "restore"):
        command = sub.add_parser(action, allow_abbrev=False)
        if action != "doctor":
            command.add_argument("--WhatIf", action="store_true")
        if action in ("backup", "restore"):
            command.add_argument("--Archive", type=Path, required=True)
            for flag in ("IncludeN8n", "N8nStopped", "ProtectedStorage"):
                command.add_argument("--" + flag, action="store_true")
        if action == "setup":
            command.add_argument("--InstallVisualExplainer", action="store_true")
        if action == "doctor":
            command.add_argument("--Full", action="store_true")
            command.add_argument("--CheckPPH", action="store_true")
    args = parser.parse_args()
    verify_tools()
    if args.action == "doctor":
        doctor(args.Full, args.CheckPPH)
    elif args.action in ("setup", "sync"):
        if args.action == "setup":
            setup(args.WhatIf)
            if args.InstallVisualExplainer:
                install_visual(args.WhatIf)
        else:
            sync(args.WhatIf)
        if not args.WhatIf:
            doctor()
    else:
        identity(ROOT)
        identity(VAULT)
        archive = args.Archive.resolve()
        require(archive.suffix.lower() == ".zip" and not archive.is_relative_to(ROOT),
                "Use a .zip outside this checkout")
        if args.IncludeN8n:
            require(args.N8nStopped and args.ProtectedStorage,
                    "Stop n8n and confirm -N8nStopped -ProtectedStorage. ZIP files are not encrypted.")
        (backup if args.action == "backup" else restore)(archive, args.IncludeN8n, args.WhatIf)
    print("OK:", args.action)


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True, errors="replace")
    try:
        main()
    except (ValueError, OSError, subprocess.SubprocessError, zipfile.BadZipFile, RuntimeError) as exc:
        sys.exit(f"ERROR: {exc}")
