"""Check or install the Claude Code search-worker gate (README.md in this folder).

    python -I docs-harness/layers/layer-2/hooks/search-worker-gate/install_search_worker_gate.py --check
    python -I docs-harness/layers/layer-2/hooks/search-worker-gate/install_search_worker_gate.py --install

Run from the repository root. --check is read-only: it prints one line per part and
`STATUS: current` (exit 0) or `STATUS: needs-install` (exit 1). --install writes
.claude/hooks/search_worker_gate.py and merges the PreToolUse entry into
.claude/settings.json, keeping every other key and hook; run it only after the User's
yes.
"""
import filecmp
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "search_worker_gate.py")
DST = os.path.join(".claude", "hooks", "search_worker_gate.py")
SETTINGS = os.path.join(".claude", "settings.json")
MATCHER = "Grep|Glob|Bash|PowerShell"
COMMAND = 'python -I "$CLAUDE_PROJECT_DIR/.claude/hooks/search_worker_gate.py"'
ENTRY = {"matcher": MATCHER, "hooks": [{"type": "command", "command": COMMAND, "timeout": 10}]}


def load_settings():
    if not os.path.exists(SETTINGS):
        return None
    with open(SETTINGS, encoding="utf-8") as f:
        return json.load(f)


def find_entry(settings):
    for group in (settings or {}).get("hooks", {}).get("PreToolUse", []):
        for h in group.get("hooks", []):
            if "search_worker_gate.py" in h.get("command", ""):
                return group
    return None


def check():
    ok = True
    if not os.path.exists(DST):
        print("script: missing " + DST); ok = False
    elif not filecmp.cmp(SRC, DST, shallow=False):
        print("script: differs from the layer copy " + DST); ok = False
    else:
        print("script: current")
    try:
        settings = load_settings()
    except ValueError as e:
        print("settings: unreadable JSON in " + SETTINGS + ": " + str(e)); settings = {}; ok = False
    group = find_entry(settings)
    if settings is None:
        print("settings: missing " + SETTINGS); ok = False
    elif group is None:
        print("settings: no PreToolUse entry for search_worker_gate.py"); ok = False
    elif group.get("matcher") != MATCHER:
        print("settings: matcher is " + repr(group.get("matcher")) + ", expected " + MATCHER); ok = False
    else:
        print("settings: current")
    print("STATUS: " + ("current" if ok else "needs-install"))
    return 0 if ok else 1


def install():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote " + DST)
    settings = load_settings() or {}
    group = find_entry(settings)
    if group is None:
        settings.setdefault("hooks", {}).setdefault("PreToolUse", []).append(ENTRY)
    else:
        group["matcher"] = MATCHER
    with open(SETTINGS, "w", encoding="utf-8", newline="\n") as f:
        json.dump(settings, f, indent=2)
        f.write("\n")
    print("wrote " + SETTINGS)
    return check()


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        sys.exit(check())
    if sys.argv[1:] == ["--install"]:
        sys.exit(install())
    print(__doc__)
    sys.exit(2)
