"""Project matched Rocq/SQLite transitions onto Z3 guards and Lean decisions."""
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys

HERE = Path(__file__).resolve().parent
CHECK = HERE.parents[3] / ".agents/skills/z3-constraints/scripts/check.py"


def project(before, command):
    task, phase, epoch, act, dst, *flat = before
    rows = [flat[n:n+6] for n in range(0, len(flat), 6)]
    state = ("inactive", "active", "revoked", "closed")[phase]
    auth = f'⟨"{task}", .{state}, {epoch}, "{act}", "{dst}"⟩'

    def order(row):
        k, who, stamp, op, target, value = row
        return f'⟨⟨"{task}", "{k}", "{who}", {stamp}, "{op}", "{target}"⟩, {str(bool(value)).lower()}⟩'

    facts = {"active": phase == 1}
    if command[0] == 4:
        _, _, worker = command
        pending = [o[2] for o in rows if o[1] == worker and not o[5]]
        facts.update(current_pending=epoch in pending, older_pending=any(e < epoch for e in pending))
        expr = f'canIssue {auth} [{", ".join(map(order, rows))}] "{worker}"'
        return "issue_order", facts, expr

    job, key, worker, version, op, target = command[1:7]
    row = next((o for o in rows if o[0] == key), None)
    facts["known_order"] = row is not None
    if row is None:
        return "submit_order", facts, None  # Lean starts after lookup.
    _, who, stamp, verb, site, value = row
    facts.update(fields_match=(job == task and worker == who and op == verb == act
                               and target == site == dst),
                 stored_current=stamp == epoch, claim_matches=version == stamp,
                 unanswered=not value)
    request = f'⟨"{job}", "{key}", "{worker}", {version}, "{op}", "{target}"⟩'
    return "submit_order", facts, f'canSubmit {auth} {order(row)} {request}'


def observations(log):
    # Require both regrant histories, even if an older log has a valid prefix.
    traces = runpy.run_path(str(HERE / "rocq-pilot/replay.py"))["histories"]()
    for i, events in enumerate(traces):
        before = [1, 0, 0, 0, 0]
        for j, event in enumerate(events, 1):
            line = next(log, None)
            if line is None:
                raise ValueError(f"missing history {i}, step {j}")
            history, step, command, after = json.loads(line)
            if (i, j, event) != (history, step, tuple(command)):
                raise ValueError(("unexpected event", i, j, command))
            if (len(after) < 6 or len(after) % 6 or after[0] not in (0, 1)
                    or not all(type(n) is int and n >= 0 for n in after)):
                raise ValueError(("invalid snapshot", i, j))
            if event[0] in (4, 5, 6):
                yield i, j, after[0], project(before, event)
            before = after[1:]
    if next(log, None) is not None:
        raise ValueError("extra observations")


def compare(log):
    inputs = []
    expressions = {}
    decisions = {}
    for history, step, accepted, (action, facts, expr) in observations(log):
        key = action, tuple(k if v else "!" + k for k, v in facts.items())
        inputs.append((history, step, accepted, key, expr))
        decisions[key] = None
        if expr:
            expressions[expr] = None

    # Emit only numeric labels into the reviewed standalone Lean source.
    source = (HERE / "PermissionEpoch.lean").read_text(encoding="utf-8")
    queries = "".join(f"#eval {expr}\n" for expr in expressions)
    run = subprocess.run([os.getenv("LEAN_EXE", "lean"), "-DwarningAsError=true", "--stdin"],
                         input=source + "\nopen PermissionEpoch\n" + queries, text=True,
                         encoding="utf-8", stdout=subprocess.PIPE, timeout=120)
    if run.returncode:
        raise ValueError(run.stdout[:2000])
    answers = [s == "true" for s in run.stdout.splitlines() if s in ("true", "false")]
    expressions.update(zip(expressions, answers, strict=True))

    for action, facts in decisions:
        proc = subprocess.run([sys.executable, "-I", str(CHECK), "--model", str(HERE / "epoch-guards.json"),
                               "--action", action, "--when", *facts], text=True, stdout=subprocess.PIPE,
                              timeout=90)
        report = json.loads(proc.stdout)
        if proc.returncode:
            raise ValueError(report)
        outcomes = report["results"][action]
        possible = {k for k, v in outcomes.items() if v["status"] == "sat"}
        if possible not in ({"allowed"}, {"denied"}):
            raise ValueError(report)
        decisions[action, facts] = possible == {"allowed"}

    missing = 0
    for history, step, expected, key, expr in inputs:
        if decisions[key] != expected or (expr and expressions[expr] != expected):
            raise ValueError((history, step, expected, key, decisions[key], expr, expressions.get(expr)))
        missing += expr is None
    print(f"{report['solvers']}: {len(inputs)} decisions ({len(decisions)} distinct inputs). "
          f"Lean: {len(inputs)-missing} decisions ({len(expressions)} distinct inputs), "
          f"{missing} missing rows excluded.")


if __name__ == "__main__":
    with Path(sys.argv[1]).open(encoding="utf-8") as stream:
        compare(stream)
