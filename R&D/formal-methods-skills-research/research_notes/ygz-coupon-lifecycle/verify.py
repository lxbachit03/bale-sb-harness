"""Cross-check end states, real delivery evidence and the bounded coupon lifecycle model."""
import argparse
from decimal import Decimal
import json
from pathlib import Path
import runpy
import subprocess
import sys

HERE = Path(__file__).resolve().parent
EV = HERE/"evidence"
M = runpy.run_path(str(HERE/"models.py"))
require, pilot = M["require"], M["PILOT"]
NAMES = ("fixed percentage fraction capped blockchain redirect race1 race2 race3 "
         "payment-failed order-failed retry retry-after conflict duplicate concurrent-duplicate "
         "lost-ack lost-reservation expired-preview expired-event lookup-down claim-down").split()
VARIANTS = ["combined", "direct", "coordinated"]
REJECT = {"payment-failed", "order-failed", "expired-preview", "expired-event", "lookup-down", "claim-down"}
RETRIES = {"retry", "retry-after", "conflict", "duplicate", "concurrent-duplicate", "lost-ack", "lost-reservation"}


def read(path):
    return json.loads(path.read_bytes(), parse_float=Decimal)


def validate(data, variant, manifest):
    require(data["mode"] == variant.upper() and data["revision"] == manifest["ygz"]
            and data["inputs"] == manifest["builds"][variant], f"wrong capture {variant}")
    rows = data["rows"]
    require([r["name"] for r in rows] == NAMES, "missing, repeated or reordered case")
    for r in rows:
        name = r["name"]
        kind = "PERCENTAGE" if name in {"percentage", "fraction", "capped"} else "FIXED_AMOUNT"
        payment = {"redirect": "VNPAY", "payment-failed": "VNPAY", "blockchain": "SOLANA"}.get(name, "COD")
        require((r["kind"], r["units"], r["total"], r["cap"], r["initial"], r["split"], r["method"]) ==
                (kind, {"fraction": 10, "capped": 5000}.get(name, 100), 200,
                 20 if name == "capped" else None, 2 if name in RETRIES else 1, name != "percentage", payment), name)
        if name.startswith("race") or name == "concurrent-duplicate":
            require(r["waiting"] == 2 and len(r["replies"]) == 2, f"overlap not observed: {name}")
        if name.startswith("race"):
            require(r["customers"] == r["distinctIds"] == 2, "need two distinct customers and checkouts")
        if name in RETRIES:
            require(len(r["replies"]) == 2, f"missing second delivery {name}")
    return rows


def check_row(r, answer):
    name, sent, orders = r["name"], r["sent"], r["stored"]
    replies, requests = r["replies"], r["requests"]
    count = int(name not in REJECT)
    amount = Decimal(answer[1])/10000
    due = r["total"] - amount
    price = r["preview"] == due and all(x["amount"] == amount and x["due"] == due and
            x["coupon"] and x["kind"] == r["kind"] for x in sent+orders)
    lines = all(x["lineAmount"] == amount and x["lineDue"] == due and
                x["lines"] == (2 if r["split"] else 1) for x in orders)
    if r["method"] == "VNPAY":
        price &= r["providerAmount"] == due * 25000
    balance = r["remaining"] >= 0 and r["remaining"] + len(orders) == r["initial"]
    persisted = len(orders) == count and r["scheduled"] == count
    identity = r["distinctIds"] == (2 if name.startswith("race") else 1)
    flow = requests == ["accepted"] and replies == ["committed"] and len(sent) == 1
    if name.startswith("race"):
        flow = requests == ["accepted"]*2 and sorted(replies) == ["committed", "unavailable"]
    elif name in {"retry", "retry-after"}:
        flow = requests == ["accepted"]*2 and replies == ["committed", "replayed"]
    elif name in {"duplicate", "concurrent-duplicate"}:
        flow = sorted(replies) == ["committed", "replayed"]
    elif name == "conflict":
        flow = replies == ["committed", "conflict"]
    elif name in {"lost-ack", "lost-reservation"}:
        flow = replies == ["unknown", "recovered" if name == "lost-ack" else "committed"] and r["middle"] == 1
    elif name in {"payment-failed", "expired-preview", "lookup-down"}:
        expected = {"payment-failed": "rejected", "expired-preview": "FailedPrecondition",
                    "lookup-down": "DeadlineExceeded"}[name]
        flow = requests == [expected] and not replies and not sent and r["deletes"] == 0
        identity = r["distinctIds"] == 0
    elif name == "expired-event":
        flow = replies == ["unavailable"]
    elif name == "claim-down":
        flow = replies == ["timeout"] and r["useCalls"] == 1
    elif name == "order-failed":
        flow = replies == ["rejected"] and r["attempts"] == 1
    if name in RETRIES:
        flow &= r["useCalls"] == 1 and r["attempts"] == 1
    checks = {"readOnlyPreview": r["afterPreview"] == r["initial"], "money": price, "lines": lines,
              "balance": balance, "stored": persisted, "identity": identity, "delivery": flow}
    return [k for k,v in checks.items() if not v]


def smt(r, answer):
    # Independent, ground integer comparisons. No binary floating point.
    value, total, cap = r["units"], r["total"], r["cap"] or 0
    pct = str(r["kind"] == "PERCENTAGE").lower()
    points = f"(ite (and {pct} (<= {value} 100)) (* 100 {value}) {value})"
    raw = f"(ite {pct} (* {total} {points}) (* 100 {value}))"
    amount = f"(ite (and (> {cap} 0) (< {cap*10000} {raw})) {cap*10000} {raw})"
    q = pilot["ask"](f"(or (distinct {points} {answer[0]}) (distinct {amount} {answer[1]}))")
    left = r["remaining"] if r["remaining"] >= 0 else f"(- {-r['remaining']})"
    q += pilot["ask"](f"(or (< {left} 0) (distinct (+ {left} {len(r['stored'])}) {r['initial']}))")
    tests = []
    for item in r["sent"]+r["stored"]:
        for field, expected in [("amount", amount), ("due", f"(- {total*10000} {amount})")]:
            n = pilot["scaled"](item[field], 10000)
            tests.append(f"(distinct {n if n>=0 else f'(- {-n})'} {expected})")
    return q + pilot["ask"]("(or false " + " ".join(tests) + ")")


def compare(rows, answers, variant, out):
    script = "(set-logic QF_LIA)\n" + "".join(smt(r,a) for r,a in zip(rows, answers))
    replies = pilot["solve"](variant, script, out)
    require(len(replies) == 3*len(rows) and set(replies[::3]) == {"unsat"}, "reference disagreement")
    failures, queue_gaps = {}, []
    for i, (row, answer) in enumerate(zip(rows,answers)):
        failed = check_row(row,answer)
        require(("balance" in failed) == (replies[3*i+1] == "sat"), "balance disagreement")
        if replies[3*i+2] == "sat":
            require("money" in failed, "money disagreement")
        if variant == "coordinated":
            expected = [] if row["name"] in REJECT else ["confirmed"]
            if row["name"] == "order-failed":
                expected = ["released"]
            if row["receipts"] != expected:
                failed.append("unsettled receipts")
        if failed:
            failures[row["name"]] = failed
        if "accepted" in row["requests"] and row["distinctIds"] > len(row["stored"]):
            queue_gaps.append(row["name"])
    return {"matched": len(rows)-len(failures), "cases":len(rows), "failed":failures,
            "storedOrders":sum(len(r["stored"]) for r in rows),
            "netUses":sum(r["initial"]-r["remaining"] for r in rows),
            "balanceFailures":replies[1::3].count("sat"), "moneyFailures":replies[2::3].count("sat"),
            "acceptedWithoutAllOrders":queue_gaps, "agreedQueries":len(replies)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--captures", type=Path, default=EV)
    parser.add_argument("--out", type=Path, required=True)
    opts = parser.parse_args()
    out = opts.out.resolve()
    out.mkdir(parents=True)
    manifest = read(EV/"inputs.json")
    for k, expected in manifest["files"].items():
        require(M["WORKER"]["digest"](HERE/k) == expected, f"changed input {k}")
    rows = {k:validate(read(opts.captures/f"{k}.json"), k, manifest) for k in VARIANTS}
    answers = pilot["extract_discount"](rows["combined"],out/"rocq")
    require(len(answers)==len(NAMES), "incomplete extracted results")
    scores = {k:compare(v, answers, k, out) for k,v in rows.items()}
    results = {"outcomes":scores, "lean":M["lean"](out), "tlc":M["tlc"](out),
               "handoffs":M["handoffs"](read(EV/"agent.json"),read(EV/"registry.json"),manifest)}
    (out/"summary.json").write_text(json.dumps(results,indent=2)+"\n",encoding="utf8")
    print("Durable outcomes:", {k:v["matched"] for k,v in scores.items()})
    print("Basket accepted requests without all orders:", scores["coordinated"]["acceptedWithoutAllOrders"])
    require("race1" in scores["combined"]["failed"] and "order-failed" in scores["direct"]["failed"]
            and "duplicate" in scores["direct"]["failed"], "missing control failure")
    return int(bool(scores["coordinated"]["failed"]))


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyError, IndexError, ValueError, ArithmeticError, TypeError, OSError, RuntimeError,
            subprocess.SubprocessError) as error:
        print("INCONCLUSIVE", error, file=sys.stderr)
        raise SystemExit(2)
