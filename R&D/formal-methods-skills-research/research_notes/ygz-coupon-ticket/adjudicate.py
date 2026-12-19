"""Compare recorded YGZ responses and database states with the ticket's acceptance rules."""
from collections import Counter
from pathlib import Path
import argparse
import json
import os
import re
import subprocess

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent/"ygz-coupons/Quantity.lean"


def call(cmd, text):
    return subprocess.run(cmd, input=text, encoding="utf8", capture_output=True,
                          check=True, timeout=90).stdout.splitlines()


def compare(data, out):
    rows = data["observations"]
    expected = {f"serial-{n}": (n, 4, 0, False) for n in range(4)}
    expected.update({f"eligibility-{f}": (1, 1, f, False) for f in range(1, 8)})
    expected.update({k: (int(k != "missing"), 1, 0, False) for k in ["ZERO", "FAULT", "missing"]})
    expected.update({f"race-{n}-{k}-{r}": (n, k, 0, True)
                     for n, k in [(1, 2), (1, 8), (3, 8), (8, 8)] for r in range(1, 4)})
    if len(rows) != len(expected) or set(expected) != {r["label"] for r in rows}:
        raise ValueError("incomplete observation grid")

    # The SMT decision relates successful calls, committed count, and eligible requests.
    smt = """(set-logic QF_LIA)
(define-fun meets ((n Int) (k Int) (canUse Bool) (successes Int) (remaining Int)) Bool
  (and (= successes (ite canUse (ite (< n k) n k) 0))
       (= n (+ remaining successes)) (>= remaining 0)))
"""
    queries, serial = [], []
    labels = {}
    for row in rows:
        key = row["label"]
        n, k, flags, concurrent = expected[key]
        before = row["before"]
        if (row["initial"], row["calls"], row["flags"], row["overlap"]) != expected[key]:
            raise ValueError(key)
        if any(before[x] != (None if key == "missing" else n) for x in ("Available", "Stock")):
            raise ValueError(f"invalid initial balance {key}")
        replies, states = row["results"], row["states"]
        if len(replies) != k or len(states) != (1 if concurrent else k):
            raise ValueError(f"incomplete observations {key}")
        if concurrent and row["waiting"] != k:
            raise ValueError(f"could not establish overlapping requests {key}")
        allowed = flags == 0 and key not in ("missing", "ZERO", "FAULT")
        ac = "AC2" if concurrent else "AC3" if flags else "AC4" if key in ("ZERO", "FAULT") else "AC1"
        labels[key] = ac
        for index, state in enumerate(states):
            calls = k if concurrent else index + 1
            accepted = sum(r["Accepted"] for r in replies[:calls])
            agree = all(r["Accepted"] == r["Reply"] and not (r["Diagnostic"] or "").endswith("Exception")
                        for r in replies[:calls])
            stable = state["Stock"] == before["Stock"] and (state["Available"] is None) == (key == "missing")
            remaining = state["Available"] or 0
            if allowed:
                serial.append((key, n, calls, remaining, accepted))
            predicate = f"(meets {n} {calls} {str(allowed).lower()} {accepted} {remaining})"
            smt += f"; {key} prefix {calls}\n(push 1)\n(assert (not (and {str(stable and agree).lower()} {predicate})))\n(check-sat)\n(pop 1)\n"
            queries.append(key)

    (out/"acceptance.smt2").write_text(smt, encoding="utf8")
    z3 = call([os.getenv("Z3_EXE", "z3"), "-in", "-smt2"], smt)
    cvc5 = call([os.getenv("CVC5_EXE", "cvc5"), "--lang=smt2", "--incremental"], smt)
    if z3 != cvc5 or len(z3) != len(queries) or set(z3) - {"sat", "unsat"}:
        raise ValueError("solver coverage or agreement")
    bad = {key for key, outcome in zip(queries, z3) if outcome == "sat"}

    lean = MODEL.read_text(encoding="utf8") + "\n"
    lean += "".join(f"#eval Quantity.run {n} {k}\n" for _, n, k, _, _ in serial)
    results = call([os.getenv("LEAN_EXE", "lean"), "-DwarningAsError=true", "--stdin"], lean)
    counts = [tuple(map(int, match.groups())) for s in results
              if (match := re.fullmatch(r"\((\d+), (\d+)\)", s))]
    if len(counts) != len(serial):
        raise ValueError("incomplete Lean replay")
    mismatches = [f"{key}@{k}" for (key, _, k, left, used), model in zip(serial, counts)
                  if model != (left, used)]
    bad.update(item.split("@")[0] for item in mismatches)
    totals = Counter(labels.values())
    return {"status": "FAIL" if bad else "PASS",
            "matchedScenarios": len(rows) - len(bad), "scenarios": len(rows),
            "agreedQueries": len(queries), "leanObservations": len(counts),
            "leanDifferences": mismatches,
            "byCriterion": {ac: {"matches": total - sum(labels[key] == ac for key in bad),
                                  "total": total} for ac, total in sorted(totals.items())},
            "failed": sorted(bad)}


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("observations", type=Path)
    args.add_argument("--out", type=Path, required=True)
    opts = args.parse_args()
    opts.out.mkdir(parents=True)
    result = compare(json.loads(opts.observations.read_bytes()), opts.out)
    text = json.dumps(result, indent=2)
    (opts.out/"decision.json").write_text(text+"\n", encoding="utf8")
    print(text)
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as error:
        print("INCONCLUSIVE", error)
        raise SystemExit(2)
