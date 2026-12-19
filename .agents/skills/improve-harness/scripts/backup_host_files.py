#!/usr/bin/env python3
"""Back up files outside this repository's git before a Harness change edits them.

Usage (from any directory):
    python -I .agents/skills/improve-harness/scripts/backup_host_files.py FILE [FILE ...]
        [--home DIR]

Each FILE is copied to ~/.harness-backup/<YYYYMMDD-HHMM>/files/<path under home>
(a file outside home goes under files/<drive>/...). The copy's SHA-256 must equal
the original's, and RESTORE.md in that folder gets one row per file: original
path, backup copy and SHA-256. An existing backup copy is never overwritten: the
same bytes are reported as already backed up, different bytes are refused.
A file inside this repository is refused: git already keeps its history.

--home DIR  stand-in for ~ (tests and replays)

The stamp uses Asia/Bangkok time. Exit code: 0 every file backed up, 1 a file
refused, 2 error. Owner: .agents/skills/improve-harness/SKILL.md > 2. Change the
owning contract.
"""

import argparse
import datetime
import hashlib
import os
import shutil
import sys

# Asia/Bangkok has no daylight saving time; a fixed offset needs no zone data.
BANGKOK = datetime.timezone(datetime.timedelta(hours=7))
RESTORE_HEAD = """# Restore

Copies made before a Harness change edited these files outside git.
To restore a file: copy its backup copy (relative to this folder) over the original
path, then check that the original's SHA-256 equals the hash in its row.

| Original | Backup copy | SHA-256 |
| :--- | :--- | :--- |
"""


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 16), b""):
            digest.update(block)
    return digest.hexdigest()


def inside(path, folder):
    path, folder = os.path.normcase(path), os.path.normcase(folder)
    return path == folder or path.startswith(folder.rstrip(os.sep) + os.sep)


def backup_name(path, home):
    """Path of the copy under files/, as forward-slash text."""
    if inside(path, home):
        rel = os.path.relpath(path, home)
    else:
        drive, rest = os.path.splitdrive(path)
        rel = os.path.join(drive.rstrip(":") or "root", rest.lstrip("\\/"))
    return "files/" + rel.replace(os.sep, "/")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Back up files outside git into ~/.harness-backup/<stamp>/ with RESTORE.md.")
    parser.add_argument("files", nargs="+", metavar="FILE")
    parser.add_argument("--home", help="stand-in for ~ (tests and replays)")
    args = parser.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    repo = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                        os.pardir, os.pardir, os.pardir, os.pardir))
    home = os.path.abspath(os.path.expanduser(args.home or "~"))
    stamp = datetime.datetime.now(BANGKOK).strftime("%Y%m%d-%H%M")
    folder = os.path.join(home, ".harness-backup", stamp)
    restore = os.path.join(folder, "RESTORE.md")
    shown = ("~/.harness-backup/%s/" % stamp if not args.home
             else folder.replace(os.sep, "/") + "/")

    rows, refused, kept = [], 0, 0
    for given in args.files:
        path = os.path.abspath(os.path.expanduser(given))
        if not os.path.isfile(path):
            print("[refused] %s: not an existing file" % given)
            refused += 1
            continue
        if inside(path, repo):
            print("[refused] %s: inside this repository; git keeps its history" % given)
            refused += 1
            continue
        name = backup_name(path, home)
        copy = os.path.join(folder, *name.split("/"))
        original = sha256(path)
        if os.path.exists(copy):
            if sha256(copy) == original:
                kept += 1
                print("[kept] %s: already backed up as %s (%s)" % (given, name, original))
            else:
                print("[refused] %s: %s already holds different bytes; it is never"
                      " overwritten" % (given, name))
                refused += 1
            continue
        os.makedirs(os.path.dirname(copy), exist_ok=True)
        shutil.copy2(path, copy)
        if sha256(copy) != original:
            os.remove(copy)
            print("[error] %s: the copy's SHA-256 differs from the original" % given)
            return 2
        rows.append("| %s | %s | %s |\n" % (path.replace(os.sep, "/"), name, original))
        print("[backed up] %s -> %s (%s)" % (given, name, original))

    if rows:
        new = not os.path.isfile(restore)
        with open(restore, "a", encoding="utf-8", newline="\n") as handle:
            if new:
                handle.write(RESTORE_HEAD)
            handle.writelines(rows)
    if rows or kept:
        print("backup folder: %s (name it in the improvement record)" % shown)
    return 1 if refused else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # an unexpected failure is reported, never hidden
        print("[error] %s: %s" % (type(exc).__name__, exc))
        sys.exit(2)
