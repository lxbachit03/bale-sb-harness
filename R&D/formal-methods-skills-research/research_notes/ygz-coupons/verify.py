"""Compare captured YGZ C# observations against the coupon models."""
import argparse
from collections import Counter
from decimal import Decimal
from itertools import product
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[3]
SKILLS = BASE/".agents/skills"


def execute(args, cwd, allowed=(0,), payload=None, timeout=180):
    p = subprocess.run(args, cwd=cwd, input=payload, capture_output=True,
                       encoding="utf-8", errors="replace", timeout=timeout)
    if p.returncode not in allowed:
        raise RuntimeError(f"{args[0]} returned {p.returncode}\n{p.stdout[-2400:]}\n{p.stderr[-1200:]}")
    return p


def check_quantity(rows, out):
    modes = ["original", "snapshot", "atomic"]
    schedules = {"AaBb", "ABab", "ABba", "BbAa", "BAba", "BAab"}
    counters = {}
    for mode in modes:
        group = [r for r in rows["traces"] if r["mode"] == mode]
        keys = {(r["initial"], r["order"]) for r in group}
        if len(group) != 24 or keys != {(q, s) for q in range(4) for s in schedules}:
            raise ValueError("missing or duplicate schedule")
        tuples = []
        balance = over = 0
        for r in group:
            path = [1 + "ABab".index(ch) for ch in r["order"]]
            ledger = []
            for step in r["history"]:
                if step["write"] is not None and step["write"] != step["read"]:
                    raise ValueError("handler write changed, review the transition")
                ledger.append([1 + "ab".index(step["action"]), step["read"],
                               step["write"] is not None, step["before"], step["after"], step["accepted"]])
            tuples.append(tla([r["initial"], path, ledger]))
            count = sum(step["accepted"] for step in r["history"])
            balance += r["history"][-1]["after"] + count != r["initial"]
            over += count > r["initial"]
        folder = out / mode
        folder.mkdir()
        (folder / "Observations.tla").write_text(
            "---- MODULE Observations ----\nObserved == {\n" + ",\n".join(tuples) + "\n}\n====\n")
        counters[mode] = dict(schedules=len(group), balanceFailures=balance, capacityFailures=over)
        # First establish model/runtime agreement. Check each safety property separately.
        for prop in ["MatchesCSharp", "Conserved", "Capacity", "ProgressAtEnd"]:
            cfg = folder / (prop + ".cfg")
            cfg.write_text(f'SPECIFICATION Spec\nCONSTANT Mode = "{mode}"\n'
                           f'INVARIANT Bounded {prop}\nCHECK_DEADLOCK TRUE\n')
            output = folder / prop
            proc = execute([sys.executable, "-I", SKILLS/"tla-workflows/scripts/tlc.py",
                            "--spec", HERE/"Quantity.tla", "--module", folder/"Observations.tla",
                            "--cfg", cfg, "--java", os.getenv("JAVA_EXE", "java"), "--out", output],
                           folder, allowed=(0, 1))
            details = json.loads(proc.stdout)
            counters[mode][prop] = details["status"]
            if proc.returncode and prop not in details.get("property_failure", ""):
                raise ValueError(details)
        print(mode, counters[mode])
    return counters


def tla(v):
    if isinstance(v, list):
        return "<<" + ", ".join(map(tla, v)) + ">>"
    return str(v).upper()


def audit_quantity(out):
    targets = ["Quantity." + t for t in ("exactCounts", "conserved", "capacity", "nonvacuous")]
    log = execute([sys.executable, "-I", "-X", "utf8", SKILLS/"lean-proofs/scripts/audit.py",
                   HERE/"Quantity.lean", *targets], out)
    (out/"lean.txt").write_text(log.stdout, encoding="utf8")
    print(log.stdout.strip())


def solve(name, smt, out):
    path = out/(name + ".smt2")
    path.write_text(smt, encoding="utf8")
    replies = []
    for solver, args in [
        ("Z3", [os.getenv("Z3_EXE", "z3"), "-in", "-smt2"]),
        ("CVC5", [os.getenv("CVC5_EXE", "cvc5"), "--lang=smt2", "--incremental"])
    ]:
        proc = execute(args, out, payload=smt, timeout=30)
        reply = proc.stdout.splitlines()
        if not reply or set(reply) - {"sat", "unsat"}:
            raise ValueError("incomplete " + solver + " result: " + proc.stdout[:220])
        (out/(name + "." + solver)).write_text(proc.stdout)
        replies.append(reply)
    if replies[0] != replies[1]:
        raise ValueError("solver disagreement")
    return replies[0]


def ask(expr):
    return f"(push 1)\n(assert {expr})\n(check-sat)\n(pop 1)\n"


def writes(cases, out):
    if len(cases) != 3 or {c["outcome"] for c in cases} != {"one", "zero", "exception"}:
        raise ValueError("incomplete write observations")
    smt = "(set-logic QF_UF)\n"
    for c in cases:
        if not c["SaveCalled"]:
            raise ValueError("EF did not reach the simulated save")
        ok, value, accepted = (str(c[k]).lower() for k in ("repoSuccess", "repoValue", "accepted"))
        smt += ask(f"(and {accepted} (not (and {ok} {value})))")
    results = solve("write-ack", smt, out)
    if len(results) != len(cases):
        raise ValueError("incomplete write comparison")
    return [c["outcome"] for c, result in zip(cases, results) if result == "sat"]


def eligibility(cases, out):
    # The reference requires explicit ACTIVE. SmartEnum equality in the pinned
    # domain model treats both ACTIVE and INACTIVE as equal by numeric value.
    query = """(set-logic QF_LIA)
(declare-const n Int)
(declare-const active Bool)
(declare-const expired Bool)
(declare-const deleted Bool)
(assert (>= n 0))
(define-fun accept () Bool (> n 0))
(define-fun valid () Bool (and (not expired) (> n 0) (not deleted)))
(define-fun reference () Bool (and active (not expired) (not deleted) (> n 0)))
"""
    query += ask("(and accept (not reference))") + ask("(and valid (not reference))")
    query += ask("(and reference (not accept))")
    keys = set()
    for c in cases:
        v = [str(c[k]).lower() for k in ("n", "active", "expired", "deleted", "accepted", "valid")]
        keys.add(tuple(v[:4]))
        n, active, expired, deleted, got, valid = v
        query += ask(f"(and (= n {n}) (= active {active}) (= expired {expired}) (= deleted {deleted}) "
                     f"(or (distinct accept {got}) (distinct valid {valid})))")
        query += ask(f"(and (= n {n}) (= active {active}) (= expired {expired}) (= deleted {deleted}) "
                     f"(distinct reference {got}))")
        query += ask(f"(and (= n {n}) (= active {active}) (= expired {expired}) (= deleted {deleted}) "
                     f"(distinct reference {valid}))")
    replies = solve("eligibility", query, out)
    if len(keys) != 16 or len(replies) != 51 or "sat" in replies[3::3]:
        raise ValueError("eligibility coverage or translation mismatch")
    result = dict(translationMatches=16, handlerDifferences=replies[4::3].count("sat"),
                  domainDifferences=replies[5::3].count("sat"), globalQueries=replies[:3])
    print("eligibility", result)
    return result


IMAGE = "rocq/rocq-prover@sha256:33926fb3757b2b560c3844157bd64173a26b6d338a256be1ae5eec8df2019025"


def extract_discount(rows, stage):
    stage.mkdir()
    for path in (HERE/"Discount.v", HERE/"adapter.ml", SKILLS/"rocq-proofs/scripts/verify.py"):
        shutil.copyfile(path, stage/path.name)
    (stage/"vectors.txt").write_bytes("".join(
        f"{int(r['kind'] == 'PERCENTAGE')} {r['units']} {r['total']} {r['cap'] or 0}\n"
        for r in rows).encode())
    command = """ocamlc -version
opam list --installed --short --columns=name,version rocq-stdlib
python3 -I verify.py Discount.v --theorems Discount.correct Discount.bounded Discount.boundary --kernel --extract Discount.norm Discount.amount --out export
cd export
ocamlc -o reference receiver.mli receiver.ml ../adapter.ml
./reference < ../vectors.txt > ../answers.txt"""
    info = execute(["docker", "run", "--rm", "--pull=never", "--network", "none", "--cap-drop", "ALL",
                    "--mount", f"type=bind,src={stage},dst=/work", "-w", "/work", IMAGE,
                    "sh", "-ec", command], stage)
    (stage/"audit.txt").write_text(info.stdout + info.stderr, encoding="utf8")
    if "Axioms: <none>" not in info.stdout + info.stderr:
        raise ValueError("check kernel report")
    return [tuple(map(int, s.split())) for s in (stage/"answers.txt").read_text().splitlines()]


def scaled(value, scale):
    v = Decimal(str(value)) * scale
    if v != int(v):
        raise ValueError(f"unexpected precision: {v}")
    return int(v)


def discount_compare(variants, answers, out):
    axes = product(("PERCENTAGE", "FIXED_AMOUNT"), (0, 1, 10, 99, 100, 101, 1000, 10000),
                   (200, 300), (None, 20))
    grid = list(axes)
    if len(answers) != len(grid):
        raise ValueError("incomplete Rocq output")
    summary = {}
    detail = []
    base_rows = variants["original"]["observed"]
    for variant, data in variants.items():
        rows = data["observed"]
        if [(r["kind"], r["units"], r["total"], r["cap"]) for r in rows] != grid:
            raise ValueError("discount inputs are missing or out of order")
        counts = {"PERCENTAGE": Counter(), "FIXED_AMOUNT": Counter()}
        for row, old, (norm, amount) in zip(rows, base_rows, answers):
            kind, total = row["kind"], row["total"]
            expected_wire = "DiscountTypePercentage" if kind == "PERCENTAGE" else "DiscountTypeFixed"
            same_type = row["decoded"] == kind and row["wire"] == expected_wire
            prices = [scaled(a, 10000) for a in row["discounts"]]
            due = [scaled(a, 10000) for a in row["totals"]]
            displays = [scaled(a, 100) for a in row["displayed"]]
            amounts_ok = prices == [amount] * 4 and due == [total * 10000 - amount] * 4
            scale_ok = displays == [norm] * 2 and scaled(row["normalized"], 100) == norm
            counts[kind].update({
                "cases": 1, "priceMatches": amounts_ok, "typeMatches": same_type,
                "allMatch": amounts_ok and scale_ok and same_type,
                "pricePathsAgree": len(set(prices)) == 1 and len(set(due)) == 1,
                "changedTotals": row["totals"] != old["totals"]
            })
            detail.append(dict(variant=variant, actual=row, referenceNorm100=norm,
                               referenceAmount10000=amount, typeMatch=same_type,
                               priceMatch=amounts_ok, scaleMatch=scale_ok))
        summary[variant] = {k: dict(v) for k, v in counts.items()}
        print(variant, summary[variant])
    (out/"comparison.json").write_text(json.dumps(detail, indent=2, default=str))
    return summary


def discount_guards(variants, out):
    # u in hundredths. All three existing numeric SmartEnum tags are equal.
    query = """(set-logic QF_LIA)
(declare-const u Int)
(declare-const pct Bool)
(assert (and (>= u 0) (<= u 10000)))
(define-fun original () Int (ite (< u 100) (* 100 u) u))
(define-fun wide () Int (ite (<= u 100) (* 100 u) u))
(define-fun named () Int (ite pct wide u))
(define-fun boundary () Int (ite (and pct (= u 100)) 10000 original))
(define-fun typed () Int named)
(define-fun contract () Int (ite pct wide original))
"""
    for name in variants:
        query += ask(f"(distinct {name} contract)")
    for name, data in variants.items():
        for r in data["observed"]:
            pct = str(r["kind"] == "PERCENTAGE").lower()
            shown = scaled(r["normalized"], 100)
            query += ask(f"(and (= u {r['units']}) (= pct {pct}) (distinct {name} {shown}))")
    replies = solve("normalization", query, out)
    size = len(variants)
    if len(replies) != size * 65 or "sat" in replies[size:]:
        raise ValueError("discount normalization translation mismatch")
    result = dict(zip(variants, replies[:size]))
    print("counterexample to percentage-only scope", result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--captures", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    out = args.out.resolve()
    if out.is_relative_to(BASE):
        parser.error("use a fresh directory outside the repository")
    out.mkdir(parents=True)

    def load(name):
        return json.loads((args.captures/(name + ".json")).read_bytes(), parse_float=Decimal)

    quantity = load("quantity")
    counts = check_quantity(quantity, out)
    if any(row["MatchesCSharp"] != "completed" for row in counts.values()):
        raise ValueError("TLC and C# disagree")
    audit_quantity(out)
    rules = eligibility(quantity["eligibility"], out)
    false_success = writes(quantity["writes"], out)
    print("success without a positive write receipt", false_success)

    versions = {v: load(v) for v in ("original", "wide", "named", "boundary", "typed")}
    guards = discount_guards(versions, out)
    answers = extract_discount(versions["original"]["observed"], out/"rocq")
    values = discount_compare(versions, answers, out)
    if (any(status != "completed" for key, status in counts["atomic"].items() if isinstance(status, str))
            or any(c["allMatch"] != c["cases"] for c in values["typed"].values())
            or guards["boundary"] != "unsat"):
        raise ValueError("reference control did not agree, inspect the inputs")
    failed = (any(counts["original"][p] != "completed" for p in ("Conserved", "Capacity", "ProgressAtEnd"))
              or rules["handlerDifferences"] or rules["domainDifferences"] or false_success
              or any(c["allMatch"] != c["cases"] for c in values["original"].values()))
    summary = {"verdictAgainstPilotContract": "FAIL" if failed else "PASS",
               "quantity": counts, "eligibility": rules, "falseSuccess": false_success,
               "normalizationCounterexample": guards,
               "discount": values}
    (out/"summary.json").write_text(json.dumps(summary, indent=2))
    print(summary["verdictAgainstPilotContract"])
    return 1 if failed else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, RuntimeError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print(f"INCONCLUSIVE: {exc}", file=sys.stderr)
        sys.exit(2)
