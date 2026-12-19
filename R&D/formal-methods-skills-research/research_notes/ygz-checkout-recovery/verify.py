"""Check the recovery evidence, activation boundaries and finite TLA+ model."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parents[3]/".agents/skills"
EV = HERE/"evidence"
SCENARIOS = set(("confirmed blockchain redirect rejected merge raceA raceB lost-before "
                 "lost-after lost-rejected expired provider-failed unknown no-coupon empty-after").split())


def require(test, msg):
    if not test:
        raise ValueError(msg)


def read(path):
    return json.loads(path.read_bytes())


def digest(path):
    return hashlib.sha256(path.read_text(encoding="utf-8-sig").encode()).hexdigest()


def models(out):
    results = {}
    for mode in ("strict", "early", "blindRefund", "duplicate", "noScan"):
        cfg = out/f"{mode}.cfg"
        cfg.write_text(f'SPECIFICATION Spec\nCONSTANT Mode = "{mode}"\nINVARIANT Safe\n'
                       "PROPERTY Terminates\nCHECK_DEADLOCK TRUE\n",encoding="utf8")
        proc = subprocess.run([sys.executable, "-I","-B","-X","utf8", SKILLS/"tla-workflows/scripts/tlc.py",
                               "--spec", HERE/"Recovery.tla", "--cfg", cfg, "--java", os.getenv("JAVA_EXE","java"),
                               "--out", out/mode], capture_output=True, encoding="utf8",timeout=90)
        report = json.loads(proc.stdout)
        results[mode] = {key:report[key] for key in ("status","distinct","remaining","property_failure","diagnostics") if key in report}
    return results

def check(data):
    rows = {r["label"]: r for r in data["cases"]}
    require(set(rows) == SCENARIOS and len(data["cases"]) == len(rows), "incomplete scenarios")
    require(data["Schedules"] == 8 and data["ProviderCalls"] == 2, "unexpected side effects")
    failed = {"rejected", "merge", "lost-rejected", "expired", "empty-after"}
    losers = [k for k in ("raceA", "raceB") if rows[k]["poll"]["State"] == "Failed"]
    require(len(losers) == 1, "expected a single winner")
    failed.update(losers)
    original = "a:2:1,b:1:0"
    pending = "b:1:0"
    for name,r in rows.items():
        first, last = r["pending"], r["poll"]
        require(r["cart"] == r["cachedState"], name+" cache")
        require(not first["HasDetails"] and not first["HasPayment"], name+" premature redirect")
        if name == "provider-failed":
            require(first["Http"] == 400 and last["Http"] == 404 and r["parked"] == r["cart"] == original
                    and r["remaining"] == 1 and r["receipt"] == "none" and r["due"] is None, name)
            continue
        require(first["Http"] == 202 and first["State"] == "Pending" and first["HasLocation"] and
                r["parked"] == pending and last["Http"] == 200, name+" pending protocol")
        if name in failed:
            expected = {"merge":"a:5:1,b:1:0,c:4:1", "empty-after":"a:2:1"}.get(name, original)
            receipt = "none" if name in losers or name == "expired" else "released"
            require(last["State"] == "Failed" and r["due"] is None and not last["HasDetails"] and
                    not last["HasPayment"] and r["cart"] == expected and r["receipt"] == receipt
                    and r["remaining"] == int(name not in losers), name+" compensation")
        else:
            regular = name == "no-coupon"
            require(last["State"] == "Confirmed" and r["cart"] == pending and
                    last["HasPayment"] == (name == "redirect") and last["HasDetails"] == (name != "redirect")
                    and r["due"] == (200 if regular else 199)
                    and r["receipt"] == ("none" if regular else "confirmed")
                    and r["remaining"] == int(regular), name+" confirmation")
    recovery = data["recovery"]
    for key, state, left, total in [("lost-before", "confirmed", 0, 199), ("lost-after", "confirmed", 0, 199),
                                    ("lost-rejected", "released", 1, None), ("unknown", "held", 0, None)]:
        r = recovery[key]
        require((r["status"], r["remaining"], r["due"], r["basket"], r["parked"]) ==
                (state, left, total, "Pending", pending), "autonomous recovery "+key)
    return {"cases":len(rows), "pending":14, "confirmed":8, "restored":len(failed), "providerRejected":1}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--captures", type=Path, default=EV,
                        help="a capture.py output directory or the saved evidence")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True)
    inputs = read(EV/"inputs.json")
    for path, fingerprint in inputs["files"].items():
        require(digest(HERE/path) == fingerprint, f"review changed input {path}")
    data = read(args.captures/"observed.json")
    require(data["revision"] == inputs["ygz"] and data["inputs"] == inputs["build"], "wrong build")
    summary = check(data)
    if (args.captures/"YGZ").is_dir():
        root = args.captures/"YGZ"
        for path, fingerprint in inputs["delivery"].items():
            require(digest(root/path) == fingerprint, f"patch mismatch: {path}")
        client = json.loads(subprocess.check_output(["node", "--experimental-strip-types", HERE/"client-replay.mjs",
                                                     root, args.captures/"observed.json"], timeout=30))
    else:
        client = read(EV/"controller-client.json")
    require(client == {"polled":14,"confirmed":8,"failed":6}, "client decisions")
    agent = read(EV/"handoffs.json")
    require(agent["authority"]["state"] == "closed" and not agent["reviewChanges"]
            and agent["orders"][0]["result"] == digest(EV/"review.md"), "review handoff")
    changes = agent["worker"]["changedText"]
    require(all(inputs["delivery"][k] == h for k,h in changes.items()) and set(changes) ==
            set(agent["worker"]["scope"]), "worker scope")
    proof = hashlib.sha256("".join(f"{changes[k]}  {k}\n" for k in sorted(changes)).encode()).hexdigest()
    require(agent["orders"][1]["result"] == proof and any(p["reason"]=="stale_epoch" for p in agent["probes"]),
            "worker receipt")
    report = read(EV/"registry.json")
    require(set(report["overall"]) == {"checkout.pending", "checkout.recovery"} and
            report["final"]["checkout.price"]["status"] == "CURRENT", "unexpected impact")
    tlc = models(out)
    require(tlc["strict"]["status"] == "completed" and tlc["strict"]["remaining"] == 0, "incomplete TLC")
    for mode in ("early","blindRefund","duplicate"):
        require(tlc[mode].get("property_failure","").startswith("Invariant Safe is violated"), mode)
    require(tlc["noScan"].get("property_failure") == "Temporal properties were violated.", "noScan")
    result = {"observations":summary, "client":client, "tlc":tlc, "deniedProbes":len(agent["probes"])}
    (out/"summary.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf8")
    print(summary, "TLC states", tlc["strict"]["distinct"])


if __name__ == "__main__":
    main()
