#!/usr/bin/env python3
"""Prepare and run the before/after arms of an improve-harness step-3 replay.

Usage (from any directory):
    python -I .agents/skills/improve-harness/scripts/replay_arms.py prepare
        --out DIR [--a REV] [--b REV] [--overlay DIR] [--force]
    python -I .agents/skills/improve-harness/scripts/replay_arms.py run
        --out DIR --prompt FILE [--arms A,B] [--runs 2] [--model ID]
        [--max-turns 40] [--budget 0.10] [--tools LIST] [--allowed TOOL ...]
        [--seed DIR] [--grep REGEX] [--timeout 600] [--force]
    python -I .agents/skills/improve-harness/scripts/replay_arms.py export
        --out DIR --scenario ID

prepare  Arm A is revision --a (default HEAD). Arm B is revision --b, or without
         --b the working tree: HEAD plus every changed and untracked file, minus
         deleted ones. Both go to DIR/A and DIR/B. DIR sits outside this repository
         and outside <temp>/claude, where claude -p loads no AGENTS.md.
         --overlay copies a folder of scenario files (a planted fault) into both.
run      Starts --runs fresh `claude -p` sessions per arm in parallel, each in
         its own copy of its arm at DIR/run-<run> (DIR/A and DIR/B stay
         untouched), with the prompt on stdin, `--max-budget-usd` per run and
         no saved session. With --seed, each run gets its own copy of that folder
         at DIR/seed-<run>, added with --add-dir. In the prompt, {seed}, {run}
         and {arm} are filled in. Writes DIR/<run>.json and DIR/summary.json and
         prints one row per run: turns, cost, error flag and the last result line
         that --grep matches.
export   Reads an existing summary.json and its sibling run files, offline.
         Prints a portable run batch for replay_score.py. No sessions or file writes.

Exit code: 0 done, 1 a run failed or was cut off, 2 error.
Owner: .agents/skills/improve-harness/SKILL.md > 3. Exercise the changed behavior.
"""

import argparse
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                    os.pardir, os.pardir, os.pardir, os.pardir))


class ReplayError(Exception):
    pass


def git(*args):
    done = subprocess.run(["git", "-C", REPO] + list(args), capture_output=True)
    if done.returncode:
        raise ReplayError("git %s: %s" % (" ".join(args),
                                          done.stderr.decode("utf-8", "replace").strip()))
    return done.stdout


def paths(*args):
    return [p for p in git(*args).decode("utf-8").split("\0") if p]


def inside(path, folder):
    path, folder = os.path.normcase(path), os.path.normcase(folder)
    return path == folder or path.startswith(folder.rstrip(os.sep) + os.sep)


def extract(rev, dest):
    data = git("archive", "--format=tar", rev)
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        for member in archive:
            parts = [p for p in member.name.split("/") if p not in ("", ".")]
            if not parts or ".." in parts or os.path.isabs(member.name):
                continue
            target = os.path.join(dest, *parts)  # native separators keep \\?\ valid
            if member.isdir():
                os.makedirs(target, exist_ok=True)
            elif member.isfile():
                os.makedirs(os.path.dirname(target), exist_ok=True)
                with open(target, "wb") as handle:
                    shutil.copyfileobj(archive.extractfile(member), handle)


def fresh(folder, force):
    if os.path.exists(folder):
        if not force:
            raise ReplayError("%s exists; pass --force to replace it" % folder)
        shutil.rmtree(folder)
    os.makedirs(folder)


def out_dir(value):
    # Resolving a temp directory can create a probe file. Export needs neither.
    temp = tempfile.gettempdir()
    claude_temp = os.path.join(temp, "claude")
    suggested = os.path.join(temp, "harness-replay", "<name>")
    out = os.path.abspath(value)
    if inside(out, REPO):
        raise ReplayError("--out %s is inside this repository; use %s" % (out, suggested))
    if inside(out, claude_temp):
        # Claude Code loads no AGENTS.md or CLAUDE.md under its own temp folder (2026-12-13, #168).
        raise ReplayError("--out %s is inside %s, where a claude -p run loads no AGENTS.md; "
                          "use %s" % (out, claude_temp, suggested))
    return out


def long_path(path):
    """Windows: allow paths past 260 characters (some repository paths are long)."""
    if os.name == "nt" and not path.startswith("\\\\?\\"):
        return "\\\\?\\" + path
    return path


def prepare(args):
    out = out_dir(args.out)
    a_rev = git("rev-parse", "--short", args.a).decode().strip()
    shown_a, shown_b = os.path.join(out, "A"), os.path.join(out, "B")
    arm_a, arm_b = long_path(shown_a), long_path(shown_b)
    fresh(arm_a, args.force)
    fresh(arm_b, args.force)
    extract(a_rev, arm_a)
    if args.b:
        b_desc = git("rev-parse", "--short", args.b).decode().strip()
        extract(b_desc, arm_b)
        copied = removed = []
    else:
        head = git("rev-parse", "--short", "HEAD").decode().strip()
        b_desc = "working tree on %s" % head
        extract(head, arm_b)
        copied, removed = [], []
        changed = paths("diff", "--name-only", "-z", "HEAD")
        changed += paths("ls-files", "--others", "--exclude-standard", "-z")
        for rel in sorted(set(changed)):
            src = os.path.join(REPO, *rel.split("/"))
            dst = os.path.join(arm_b, *rel.split("/"))
            if os.path.isfile(src):
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copy2(src, dst)
                copied.append(rel)
            elif os.path.exists(dst):
                os.remove(dst)
                removed.append(rel)
    planted = []
    if args.overlay:
        for base, _dirs, files in os.walk(args.overlay):
            for name in files:
                src = os.path.join(base, name)
                rel = os.path.relpath(src, args.overlay)
                for arm in (arm_a, arm_b):
                    dst = os.path.join(arm, rel)
                    os.makedirs(os.path.dirname(dst), exist_ok=True)
                    shutil.copy2(src, dst)
                planted.append(rel.replace(os.sep, "/"))
    with open(os.path.join(out, "arms.json"), "w", encoding="utf-8") as handle:
        json.dump({"A": a_rev, "B": b_desc, "copied": copied, "removed": removed,
                   "overlay": planted}, handle, indent=2)
    print("arm A: %s -> %s" % (a_rev, shown_a))
    print("arm B: %s -> %s" % (b_desc, shown_b))
    for rel in copied:
        print("  B changed: %s" % rel)
    for rel in removed:
        print("  B deleted: %s" % rel)
    for rel in planted:
        print("  A and B planted: %s" % rel)
    if not args.b and not copied and not removed:
        print("  note: the working tree has no change; arms A and B are the same")
    return 0


def run(args):
    out = out_dir(args.out)
    claude = shutil.which("claude")
    if not claude:
        raise ReplayError("claude is not on PATH")
    with open(args.prompt, encoding="utf-8") as handle:
        template = handle.read()
    arms = [a.strip() for a in args.arms.split(",") if a.strip()]
    for arm in arms:
        if not os.path.isdir(os.path.join(out, arm)):
            raise ReplayError("%s missing; run prepare first" % os.path.join(out, arm))
    ids = ["%s%d" % (arm, i) for arm in arms for i in range(1, args.runs + 1)]
    worst = len(ids) * args.budget
    print("runs: %s | model %s | budget $%.2f per run, at most $%.2f in all"
          % (", ".join(ids), args.model, args.budget, worst))

    procs = []
    for run_id in ids:
        arm = re.match(r"^(.*?)(\d+)$", run_id).group(1)
        result_path = os.path.join(out, run_id + ".json")
        if os.path.exists(result_path) and not args.force:
            raise ReplayError("%s exists; pass --force to run again" % result_path)
        workdir = os.path.join(out, "run-" + run_id)
        fresh(long_path(workdir), args.force)
        shutil.copytree(long_path(os.path.join(out, arm)), long_path(workdir),
                        dirs_exist_ok=True)
        seed = ""
        cmd = [claude, "-p", "--model", args.model, "--max-turns", str(args.max_turns),
               "--max-budget-usd", "%.2f" % args.budget, "--output-format", "json",
               "--no-session-persistence"]
        if args.seed:
            seed = os.path.join(out, "seed-" + run_id)
            fresh(seed, args.force)
            shutil.copytree(args.seed, seed, dirs_exist_ok=True)
            cmd += ["--add-dir", seed]
        cmd += ["--tools", args.tools, "--allowedTools"] + args.allowed
        prompt = (template.replace("{seed}", seed.replace(os.sep, "/"))
                  .replace("{run}", run_id).replace("{arm}", arm))
        with open(os.path.join(out, run_id + ".prompt.txt"), "w", encoding="utf-8") as h:
            h.write(prompt)
        sink = open(result_path, "wb")
        proc = subprocess.Popen(cmd, cwd=workdir, stdin=subprocess.PIPE,
                                stdout=sink, stderr=subprocess.STDOUT)
        proc.stdin.write(prompt.encode("utf-8"))
        proc.stdin.close()
        procs.append((run_id, arm, workdir, seed, proc, sink, result_path))

    pattern = re.compile(args.grep) if args.grep else None
    rows, failed, total = [], 0, 0.0
    for run_id, arm, workdir, seed, proc, sink, result_path in procs:
        try:
            proc.wait(timeout=args.timeout)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
        sink.close()
        row = {"run": run_id, "arm": arm, "dir": workdir, "seed": seed, "json": result_path,
               "exit": proc.returncode}
        try:
            with open(result_path, encoding="utf-8", errors="replace") as handle:
                data = json.loads(handle.read())
        except ValueError:
            data = {}
        row["turns"] = data.get("num_turns")
        row["cost"] = data.get("total_cost_usd") or 0.0
        row["subtype"] = data.get("subtype", "no JSON")
        row["is_error"] = bool(data.get("is_error")) or not data or proc.returncode != 0
        text = data.get("result") or ""
        lines = [l.strip() for l in text.splitlines() if pattern and pattern.search(l)]
        row["match"] = lines[-1] if lines else ""
        failed += row["is_error"]
        total += row["cost"]
        rows.append(row)

    with open(os.path.join(out, "summary.json"), "w", encoding="utf-8") as handle:
        json.dump({"model": args.model, "total_cost_usd": round(total, 4), "runs": rows},
                  handle, indent=2)
    print("| Run | Turns | Cost (USD) | End |%s" % (" Match |" if pattern else ""))
    print("| :--- | ---: | ---: | :--- |%s" % (" :--- |" if pattern else ""))
    for row in rows:
        end = row["subtype"] + (" (error)" if row["is_error"] else "")
        print("| %s | %s | %.4f | %s |%s" % (row["run"], row["turns"], row["cost"], end,
              (" %s |" % row["match"].replace("|", "\\|")) if pattern else ""))
    print("total cost: $%.4f; results in %s" % (total, out))
    return 1 if failed else 0


def read_result(folder, name):
    """Only read a sibling result, never a path supplied by a summary row."""
    path = os.path.join(folder, name + ".json")
    if os.path.normcase(os.path.realpath(path)) != os.path.normcase(path):
        raise ReplayError("redirected replay result: %s" % name)

    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ReplayError("duplicate key in %s.json: %s" % (name, key))
            result[key] = value
        return result

    with open(long_path(path), "rb") as handle:
        return json.loads(handle.read(), object_pairs_hook=unique)


def export_runs(args):
    folder = os.path.realpath(args.out)
    summary = read_result(folder, "summary")
    if (not args.scenario.strip() or not isinstance(summary, dict)
            or not isinstance(summary.get("model"), str) or not summary["model"].strip()
            or not isinstance(summary.get("runs"), list) or not summary["runs"]):
        raise ReplayError("expected a scenario and an existing replay summary with model and runs")
    runs, seen = [], set()
    for row in summary["runs"]:
        if not isinstance(row, dict):
            raise ReplayError("invalid summary row")
        arm, name = row.get("arm"), row.get("run")
        if (not isinstance(arm, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", arm)
                or not isinstance(name, str) or not re.fullmatch(re.escape(arm) + r"[1-9][0-9]*", name)
                or name.casefold() in seen):
            raise ReplayError("invalid or duplicate arm/run in summary: %r" % name)
        seen.add(name.casefold())
        try:
            data = read_result(folder, name)
        except (OSError, ValueError):
            data = None
        if not isinstance(data, dict):
            data = {}
        item = {"arm": arm, "run": name, "provider": "claude", "model": summary["model"]}
        if row.get("is_error") is True or data.get("is_error") is True or row.get("exit") not in (0, None):
            item.update(status="error", reason="runner reported an error or nonzero exit")
        elif (type(row.get("exit")) is not int or row.get("is_error") is not False
              or row.get("subtype") != "success" or data.get("subtype") != "success"
              or data.get("is_error") is not False or not isinstance(data.get("result"), str)
              or not data["result"].strip()):
            item.update(status="incomplete", reason="missing or incomplete successful result in %s.json" % name)
        else:
            item.update(status="completed", result=data["result"])
        # A legacy summary may substitute zero for missing cost. Preserve unknowns.
        item.update(turns=data.get("num_turns"), cost_usd=data.get("total_cost_usd"))
        runs.append(item)
    print(json.dumps({"version": 1, "scenario": args.scenario, "runs": runs},
                     ensure_ascii=False, indent=2, allow_nan=False))
    return 0


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Before/after replay arms for improve-harness.")
    sub = parser.add_subparsers(dest="command", required=True)
    prep = sub.add_parser("prepare", help="build arm copies A and B")
    prep.add_argument("--out", required=True)
    prep.add_argument("--a", default="HEAD", help="revision for arm A (default HEAD)")
    prep.add_argument("--b", help="revision for arm B (default: the working tree)")
    prep.add_argument("--overlay", help="folder of scenario files copied into both arms")
    prep.add_argument("--force", action="store_true", help="replace existing arm copies")
    go = sub.add_parser("run", help="run fresh claude -p sessions, each in its own "
                        "copy of its arm at OUT/run-<run>")
    go.add_argument("--out", required=True)
    go.add_argument("--prompt", required=True, help="UTF-8 file with the task prompt")
    go.add_argument("--arms", default="A,B")
    go.add_argument("--runs", type=int, default=2)
    go.add_argument("--model", default="claude-haiku-5-5")
    go.add_argument("--max-turns", type=int, default=40)
    go.add_argument("--budget", type=float, default=0.10, help="USD cap per run")
    go.add_argument("--tools", default="Read,Glob,Grep,Bash")
    go.add_argument("--allowed", nargs="+", default=["Read", "Glob", "Grep"],
                    help="tools allowed without a prompt, e.g. Bash(python:*)")
    go.add_argument("--seed", help="folder copied for each run (a stand-in home)")
    go.add_argument("--grep", help="regex picking the result line to show")
    go.add_argument("--timeout", type=int, default=600, help="seconds per run")
    go.add_argument("--force", action="store_true", help="replace earlier results")
    export = sub.add_parser("export", help="convert existing results to a portable JSON batch on stdout, offline")
    export.add_argument("--out", required=True, help="existing directory containing summary.json and run files")
    export.add_argument("--scenario", required=True, help="same scenario ID as the chosen scoring rubric")
    args = parser.parse_args(argv)
    if args.command == "export":
        return export_runs(args)
    if args.command == "run" and (args.runs < 1 or args.budget <= 0):
        parser.error("--runs and --budget must be positive")
    return prepare(args) if args.command == "prepare" else run(args)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ReplayError as exc:
        print("[error] %s" % exc)
        sys.exit(2)
    except Exception as exc:  # an unexpected failure is reported, never hidden
        print("[error] %s: %s" % (type(exc).__name__, exc))
        sys.exit(2)
