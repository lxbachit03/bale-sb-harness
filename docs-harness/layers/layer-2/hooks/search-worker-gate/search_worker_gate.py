"""PreToolUse gate for the Code Mode search-worker switch (#115_IMPROVE_HARNESS_1129).

While docs-harness/claude-instructions/research-subagents.md marks
"- [x] Code Mode worker on", a main-session repository search is denied with a reason
that sends the session to the worker steps. Allowed: the worker itself
(HARNESS_SEARCH_WORKER=1), subagents (agent_id in the input), searches of existing
files only, listings under docs-harness/ (session-start retrieval), and paths outside
the repository.
Any error allows the call (fail open).
"""
import json
import os
import re
import shlex
import sys

SWITCH_FILE = os.path.join("docs-harness", "claude-instructions", "research-subagents.md")
SWITCH_ON = "- [x] Code Mode worker on"
REASON = (
    "Search-worker switch is on ({sw}). This session must run this repository search "
    "through the Code Mode worker; a session another session started is no exception. "
    "Next step: read docs-harness/claude-instructions/search-worker/terminal-panel.md "
    "(or the marked host's step file), start the worker and use its answer. Still "
    "allowed here: Read; Grep, grep or rg on named existing files; Glob, ls or find "
    "under docs-harness/ (a Grep of that folder is a search and is denied); git "
    "ls-files; and paths outside this repository, written out in full (a $variable "
    "path counts as inside). If the worker fails, ask the User per the failure rule. "
    "Unmarking the switch turns this gate off."
)
SEARCH_CMD = re.compile(
    r"(?:^|[|;&(]\s*)(rg|git\s+grep|grep|egrep|find|findstr|Get-ChildItem|gci|ls|dir)\b",
    re.IGNORECASE,
)
# One shell command: text up to | ; & or a newline that stands outside quotes.
SEGMENT = re.compile(r"""(?:'[^'\n]*'|"(?:\\.|[^"\\\n])*"|[^|;&\n'"])+""")
REDIRECT = re.compile(r"\d*>>?(\S*)")


def allow():
    sys.exit(0)


def deny(root):
    out = {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": REASON.format(sw=SWITCH_FILE.replace("\\", "/")),
        }
    }
    print(json.dumps(out))
    sys.exit(0)


def resolve(path, cwd):
    if re.match(r"^/[a-zA-Z](/|$)", path):  # Git Bash /d/x -> D:/x
        path = path[1].upper() + ":/" + path[3:]
    return os.path.normpath(path if os.path.isabs(path) else os.path.join(cwd, path))


def under_docs_harness(path, root, cwd):
    p = resolve(path, cwd).lower()
    base = os.path.normpath(os.path.join(root, "docs-harness")).lower()
    return p == base or p.startswith(base + os.sep)


def outside_repo(path, root, cwd):
    p = resolve(path, cwd).lower()
    base = os.path.normpath(root).lower()
    return not (p == base or p.startswith(base + os.sep))


def exempt_path(path, root, cwd):
    return under_docs_harness(path, root, cwd) or outside_repo(path, root, cwd)


def drop_redirects(tokens):
    kept, skip = [], False
    for t in tokens:
        m = REDIRECT.fullmatch(t)
        if m:
            skip = not m.group(1)  # "> file": the next token is the file
        elif skip:
            skip = False
        else:
            kept.append(t)
    return kept


def searches_outside(tokens, args, root, cwd):
    """True when every path of a recursive search clearly lies outside the repository."""
    pattern_in_option = any(re.match(r"-[a-zA-Z]*[ef]$|--(regexp|file)", t) for t in tokens)
    paths = (args if pattern_in_option else args[1:]) or ["."]
    return all(not re.search(r"[$`]|^[a-zA-Z]:(?![\\/])", p) and outside_repo(p, root, cwd)
               for p in paths)


def shell_search_allowed(command, root, cwd):
    """True unless the command holds a repository-wide search."""
    segments = SEGMENT.findall(command)
    for seg in segments:
        seg = seg.strip().lstrip("(")
        cd = re.match(r"(?:cd|Set-Location|sl|pushd)\s+(?:-Path\s+)?(\S+)", seg, re.IGNORECASE)
        if cd:
            cwd = resolve(cd.group(1).strip("'\""), cwd)
            continue
        m = SEARCH_CMD.match(seg)
        if not m:
            continue
        tool = m.group(1).lower()
        try:
            tokens = shlex.split(seg, posix=True)
        except ValueError:
            tokens = seg.split()
        tokens = drop_redirects(tokens)
        args = [t for t in tokens[1:] if t and not t.startswith("-")
                and not (tool == "findstr" and re.fullmatch(r"/\w+(:\S*)?", t))]
        if tool.startswith("git"):
            args = args[1:]  # drop "grep"
        recursive = any(re.fullmatch(r"-[a-zA-Z]*[rR][a-zA-Z]*|--recursive|-Recurse|/s", t, re.I)
                        for t in tokens[1:])
        if tool in ("ls", "dir", "get-childitem", "gci", "find") or (tool == "findstr" and recursive):
            if tool in ("ls", "dir", "get-childitem", "gci") and not recursive:
                continue
            roots = [a for a in args if not a.startswith("*")][:1] or ["."]
            if tool == "find":
                roots = args[:1] or ["."]
            if all(exempt_path(r, root, cwd) for r in roots):
                continue
            return False
        if tool in ("grep", "egrep") and not recursive:
            continue  # plain grep reads named files or a pipe
        # rg, git grep, recursive grep: allowed on named files or outside the repository.
        paths = args[1:]
        if paths and all(os.path.isfile(resolve(p, cwd)) for p in paths):
            continue
        if searches_outside(tokens, args, root, cwd):
            continue
        return False
    return True


def main():
    data = json.load(sys.stdin)
    if os.environ.get("HARNESS_SEARCH_WORKER") == "1" or data.get("agent_id"):
        allow()
    cwd = data.get("cwd") or os.getcwd()
    root = os.environ.get("CLAUDE_PROJECT_DIR") or cwd
    try:
        with open(os.path.join(root, SWITCH_FILE), encoding="utf-8") as f:
            if SWITCH_ON not in f.read():
                allow()
    except OSError:
        allow()
    tool = data.get("tool_name", "")
    inp = data.get("tool_input") or {}
    if tool == "Grep":
        path = inp.get("path")
        if path and (os.path.isfile(resolve(path, cwd)) or outside_repo(path, root, cwd)):
            allow()
        deny(root)
    if tool == "Glob":
        path = inp.get("path") or ""
        prefix = inp.get("pattern", "").split("*")[0]  # fixed part before a wildcard
        target = os.path.join(path, prefix) if path else prefix
        if target and exempt_path(target, root, cwd):
            allow()
        deny(root)
    if tool in ("Bash", "PowerShell"):
        command = inp.get("command", "")
        if "code-search-worker.ps1" in command or shell_search_allowed(command, root, cwd):
            allow()
        deny(root)
    allow()


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        sys.exit(0)
