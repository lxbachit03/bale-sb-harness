#!/usr/bin/env python3
"""Score recorded agent replays offline. See ../references/replay-scoring.md."""

import argparse
from collections import Counter
import hashlib
import itertools
import json
import math
from pathlib import Path
import sys


VERDICTS = ("PASS", "FAIL", "INCONCLUSIVE")
IDENTITY = ("arm", "provider", "model", "run")
RUN_FIELDS = {*IDENTITY, "status", "result", "observations", "turns", "cost_usd", "reason"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    data = {}
    for key, value in pairs:
        require(key not in data, f"duplicate JSON key {key!r}")
        data[key] = value
    return data


def text(value):
    return isinstance(value, str) and bool(value.strip())


def digest(data):
    raw = json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def load(path, field):
    try:
        data = json.loads(path.read_bytes(), object_pairs_hook=unique)
        require(isinstance(data, dict) and set(data) == {"version", "scenario", field},
                f"expected version, scenario and {field}")
        require(type(data["version"]) is int and data["version"] == 1, "expected version 1")
        require(text(data["scenario"]), "missing scenario")
        require(isinstance(data[field], list) and data[field], f"expected a nonempty {field} list")
        return data
    except ValueError as exc:
        raise ValueError(f"{path}: {exc}") from exc


def scalar(value):
    # Counts, booleans and literal strings have unambiguous comparisons.
    return type(value) in (int, bool) or text(value)


def validate_criteria(criteria):
    seen = set()
    for i, rule in enumerate(criteria, 1):
        require(isinstance(rule, dict) and set(rule) == {"id", "field", "op", "value"},
                f"criterion {i}: expected id, field, op and value")
        name, field, op, expected = (rule[k] for k in ("id", "field", "op", "value"))
        require(text(name) and name not in seen, f"criterion {i}: missing or duplicate ID {name!r}")
        seen.add(name)
        require(text(field) and (field == "result" or field not in RUN_FIELDS),
                f"{name}: use result or a named observation, not run metadata")
        require(op in ("equals", "contains", "excludes"), f"{name}: unsupported operation {op!r}")
        require(text(expected) if field == "result" or op != "equals" else scalar(expected),
                f"{name}: invalid expected value")


def validate_run(run, where):
    require(isinstance(run, dict) and not run.keys() - RUN_FIELDS, f"{where}: invalid run fields")
    for key in IDENTITY:
        require(text(run.get(key)), f"{where}: missing {key}")
    require(run.get("status") in ("completed", "error", "timeout", "incomplete"),
            f"{where}: unsupported or missing execution status")
    for key in ("reason", "result"):
        require(run.get(key) is None or isinstance(run[key], str), f"{where}: invalid {key}")
    turns, cost = run.get("turns"), run.get("cost_usd")
    require(turns is None or (type(turns) is int and turns >= 0), f"{where}: invalid turns")
    require(cost is None or (type(cost) in (int, float) and math.isfinite(cost) and cost >= 0),
            f"{where}: invalid cost_usd")
    observations = run.get("observations", {})
    require(isinstance(observations, dict), f"{where}: expected observations object")
    for key, item in observations.items():
        require(text(key) and key not in RUN_FIELDS and isinstance(item, dict)
                and set(item) <= {"value", "evidence"}, f"{where}: invalid observation {key!r}")
        require(item.get("value") is None or scalar(item["value"]), f"{where}: invalid value for {key}")
        require(item.get("evidence") is None or isinstance(item["evidence"], str),
                f"{where}: invalid evidence for {key}")


def check(rule, run):
    """Return a verdict, reason and evidence locator without echoing an entire agent reply."""
    field, op, expected = rule["field"], rule["op"], rule["value"]
    if run["status"] != "completed":
        return "INCONCLUSIVE", "execution " + run["status"], None
    if field == "result":
        value = run.get("result")
        evidence = "result"
        if not text(value):
            return "INCONCLUSIVE", "missing final answer", None
    else:
        item = run.get("observations", {}).get(field, {})
        value, evidence = item.get("value"), item.get("evidence")
        if value is None or not text(evidence):
            return "INCONCLUSIVE", f"missing observation or evidence for {field}", None
    if type(value) is not type(expected):
        return "INCONCLUSIVE", f"incompatible value type for {field}", evidence
    if op == "equals":
        passed = value == expected
    elif op == "contains":
        passed = expected in value
    else:
        passed = expected not in value
    if field == "result" and op in ("contains", "excludes") and expected in value:
        evidence += " line %d" % (value.count("\n", 0, value.index(expected)) + 1)
    reason = "matched" if passed else "mismatch"
    if type(value) in (bool, int):
        reason = f"expected {json.dumps(expected)}, observed {json.dumps(value)}"
    return ("PASS" if passed else "FAIL"), reason, evidence


def counts(verdicts):
    tally = Counter(verdicts)
    return {key: tally[key] for key in VERDICTS}


def evaluate(rubric, files):
    criteria = rubric["criteria"]
    validate_criteria(criteria)
    runs = {}
    for path in files:
        batch = load(path, "runs")
        require(batch["scenario"] == rubric["scenario"], f"{path}: different scenario")
        for i, run in enumerate(batch["runs"], 1):
            validate_run(run, f"{path} run {i}")
            identity = tuple(run[k] for k in IDENTITY)
            require(identity not in runs, f"duplicate run {identity}")
            runs[identity] = run

    rows = []
    for identity, run in sorted(runs.items()):
        checks = {}
        for rule in criteria:
            verdict, reason, evidence = check(rule, run)
            checks[rule["id"]] = {"verdict": verdict, "reason": reason, "evidence": evidence}
        totals = counts(item["verdict"] for item in checks.values())
        # Missing evidence is never hidden by a passing or failing check.
        verdict = "INCONCLUSIVE" if totals["INCONCLUSIVE"] else "FAIL" if totals["FAIL"] else "PASS"
        rows.append({**dict(zip(IDENTITY, identity)), "status": run["status"], "reason": run.get("reason"),
                     "turns": run.get("turns"), "cost_usd": run.get("cost_usd"), "run_sha256": digest(run),
                     "verdict": verdict, "counts": totals, "checks": checks})

    groups = []
    for key, group in itertools.groupby(rows, lambda r: tuple(r[k] for k in IDENTITY[:-1])):
        members = list(group)
        by_check = {rule["id"]: counts(r["checks"][rule["id"]]["verdict"] for r in members)
                    for rule in criteria}
        groups.append({**dict(zip(IDENTITY[:-1], key)), "counts": counts(r["verdict"] for r in members),
                       "criteria": by_check})
    return {"version": 1, "scenario": rubric["scenario"], "rubric_sha256": digest(rubric),
            "counts": counts(row["verdict"] for row in rows), "groups": groups, "runs": rows}


def display(report):
    print(f"Scenario {report['scenario']} | rubric {report['rubric_sha256']}")
    for row in report["runs"]:
        print("{arm} {provider}/{model} {run} | {status} | {verdict}".format(**row))
        if row["reason"]:
            print("  " + row["reason"])
        for name, item in row["checks"].items():
            proof = item["evidence"] or "no evidence"
            print(f"  {name} {item['verdict']} | {item['reason']} | {proof}")
    for group in report["groups"]:
        tally = group["counts"]
        print("{arm} {provider}/{model} | ".format(**group) +
              " | ".join(f"{k} {tally[k]}" for k in VERDICTS))
    print("Total | " + " | ".join(f"{k} {report['counts'][k]}" for k in VERDICTS))


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--rubric", required=True, type=Path, help="versioned scenario and criteria JSON")
    parser.add_argument("--runs", required=True, nargs="+", type=Path, help="one or more run batches for the scenario")
    parser.add_argument("--json", action="store_true", help="emit deterministic per-run and group results")
    args = parser.parse_args()
    try:
        report = evaluate(load(args.rubric, "criteria"), args.runs)
    except (OSError, ValueError, OverflowError) as exc:
        print(json.dumps({"error": str(exc)}) if args.json else f"[error] {exc}")
        return 2
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        display(report)
    return 2 if report["counts"]["INCONCLUSIVE"] else 1 if report["counts"]["FAIL"] else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
