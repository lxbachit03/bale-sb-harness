"""Score one or more complete C# observations against the phase 8 Rocq contract and Z3/cvc5."""
import argparse
from decimal import Decimal
from itertools import product
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys

HERE = Path(__file__).resolve().parent
PILOT = runpy.run_path(str(HERE.parent/"ygz-coupons/verify.py"))
PIN = "b144931bfda55938676845ccfbb282b18b298a9c"
TYPES = {"PERCENTAGE": "DiscountTypePercentage", "FIXED_AMOUNT": "DiscountTypeFixed"}
GRID = list(product(TYPES, (0, 1, 10, 99, 100, 101, 1000, 10000),
                    (None, 20), (200, 300), (False, True)))


def require(ok, what):
    if not ok:
        raise ValueError(what)


def load(path):
    data = json.loads(path.read_bytes(), parse_float=Decimal)
    require(data["revision"] == PIN and re.fullmatch("[a-f0-9]{64}", data["inputs"]), "wrong capture")
    rows = data["observations"]
    grid = [(r["kind"], r["units"], r["cap"], r["total"], r["split"]) for r in rows]
    require(grid == GRID, "incomplete or reordered grid")
    for row in rows:
        require(len(row["paths"]) == 4 and len(row["displayed"]) == 2, "missing path")
        for p in row["paths"]:
            require(len(p["lines"]) == (2 if row["split"] else 1) and
                    all(len(line) == 4 for line in p["lines"]), "missing basket line")
    return data


def smt(row, norm, amount):
    # Independent piecewise calculation in hundredths of input and ten-thousandths of money.
    u, t, cap = row["units"], row["total"], row["cap"] or 0
    pct = str(row["kind"] == "PERCENTAGE").lower()
    expr = f"(ite (and {pct} (<= {u} 100)) (* 100 {u}) {u})"
    raw = f"(ite {pct} (* {t} n) (* 100 {u}))"
    d = f"(ite (and (> {cap} 0) (< {cap*10000} raw)) {cap*10000} raw)"
    def mismatch(test):
        return PILOT["ask"](f"(let ((n {expr})) (let ((raw {raw})) (let ((off {d})) {test})))")
    reference = mismatch(f"(or (distinct n {norm}) (distinct off {amount}))")
    differs = []
    for path in row["paths"]:
        for name, scale, rule in [("value", 100, "n"), ("off", 10000, "off"),
                                  ("due", 10000, f"(- {t*10000} off)")]:
            value = PILOT["scaled"](path[name], scale)
            number = str(value) if value >= 0 else f"(- {-value})"
            differs.append(f"(distinct {rule} {number})")
    return reference + mismatch("(or " + " ".join(differs) + ")")


def lines_match(path, total, off):
    items = [((total-150)//2, 2), (150, 1)]
    lines = path["lines"]
    if [(l[0], l[1]) for l in lines] != items:
        return False
    for unit, count, discount, due in lines:
        value = unit * count
        if discount is None or discount * total != off * value or due != value - discount:
            return False
    return sum(l[2] for l in lines) == path["off"] and sum(l[3] for l in lines) == path["due"]


def score(data, answers, out):
    require(len(answers) == len(GRID), "incomplete extracted results")
    rows = data["observations"]
    query = "(set-logic QF_LIA)\n" + "".join(smt(r, *a) for r, a in zip(rows, answers))
    results = PILOT["solve"]("discount", query, out)
    require(len(results) == 2*len(rows) and set(results[::2]) == {"unsat"}, "Rocq/SMT disagreement")
    aliases = data["legacyServer"] == "DiscountTypeFixed" and data["legacyClient"] == "FIXED_AMOUNT"
    cases = []
    for i, (row, (norm, amount)) in enumerate(zip(rows, answers)):
        kind, u, cap, total, split = GRID[i]
        paths = row["paths"]
        raw = Decimal(u)/100
        value, off = Decimal(norm)/100, Decimal(amount)/10000
        lookup = {"type": kind, "value": raw, "cap": cap}
        wire = {"type": TYPES[kind], "value": raw, "cap": cap}
        typed = aliases and row["lookup"] == lookup and row["wire"] == wire and row["decoded"] == kind
        normalized = all(p["value"] == value for p in paths)
        display = (normalized and all(p["type"] == kind for p in paths) and
                   row["displayed"] == [dict(lookup, value=value)] * 2)
        prices = all(p["off"] == off and p["due"] == total-off for p in paths)
        require((results[2*i+1] == "unsat") == (normalized and prices), f"SMT comparison {i}")
        checks = {"AC1": typed, "AC2": display, "AC3": prices and all(p["subtotal"] == total for p in paths)}
        if split:
            checks["AC4"] = all(lines_match(p, total, off) for p in paths)
        cases.append({"index": i, "kind": kind, "split": split, "checks": checks,
                      "match": all(checks.values())})
    matches = sum(c["match"] for c in cases)
    (out/"cases.json").write_text(json.dumps(cases, indent=2)+"\n", encoding="utf8")
    return {"status": "PASS" if matches == len(rows) else "FAIL", "inputs": data["inputs"],
            "scenarios": len(rows), "matches": matches, "legacyAliases": aliases,
            "agreedQueries": len(results), "numericDifferences": results[1::2].count("sat"),
            "byCriterion": {ac: [sum(c["checks"].get(ac, False) for c in cases),
                                 sum(ac in c["checks"] for c in cases)] for ac in ("AC1", "AC2", "AC3", "AC4")},
            "byType": {k: sum(c["match"] for c in cases if c["kind"] == k) for k in TYPES},
            "single": sum(c["match"] for c in cases if not c["split"]),
            "split": sum(c["match"] for c in cases if c["split"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True)
    captures = [load(p) for p in args.files]
    answers = PILOT["extract_discount"](captures[0]["observations"], out/"rocq")
    summary = []
    for i, data in enumerate(captures):
        dest = out/f"case-{i}"
        dest.mkdir()
        summary.append(score(data, answers, dest))
    text = json.dumps(summary, indent=2)
    (out/"summary.json").write_text(text+"\n", encoding="utf8")
    print(text)
    return int(any(row["status"] != "PASS" for row in summary))


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, TypeError, KeyError, ArithmeticError, OSError, RuntimeError, subprocess.SubprocessError) as err:
        print("INCONCLUSIVE", err, file=sys.stderr)
        raise SystemExit(2)
