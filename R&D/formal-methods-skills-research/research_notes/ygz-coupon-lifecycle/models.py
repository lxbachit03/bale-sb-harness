"""Proof and policy procedures used by the lifecycle replay."""
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SKILLS = ROOT/".agents/skills"
PILOT = runpy.run_path(str(HERE.parent/"ygz-coupons/verify.py"))
WORKER = runpy.run_path(str(HERE.parent/"ygz-coupon-ticket/workflow.py"))
require = WORKER["require"]


def lean(out):
    names = ["balance", "reserveOnce", "resolveOnce", "closedKey", "neverFreshAgain", "noSecondHold", "examples"]
    result = PILOT["execute"]([sys.executable, "-I", "-B", "-X", "utf8", SKILLS/"lean-proofs/scripts/audit.py",
                               HERE/"Lifecycle.lean", *["Lifecycle."+n for n in names]], out)
    require(all(f"checked Lifecycle.{n} [" in result.stdout for n in names), "Lean coverage")
    (out/"lean.txt").write_text(result.stdout, encoding="utf8")
    return names


def tlc(out):
    results = {}
    for name, prop in {"strict": "Balanced Linked Fresh", "lastUse": "Balanced Linked Fresh", "noDebit": "Balanced",
                       "noRefund": "Balanced", "repeatDebit": "Balanced", "blindRefund": "Linked",
                       "ignoreExpiry": "Fresh", "witness": "NeverRecovered"}.items():
        gate = "strict" if name in ("witness", "lastUse") else name
        initial = 1 if name == "lastUse" else 2
        full = name in ("strict", "lastUse")
        cfg = out/f"{name}.cfg"
        cfg.write_text(f'SPECIFICATION Spec\nCONSTANTS Mode = "{gate}"\n Initial = {initial}\n'
                       f'INVARIANT TypeOK {prop}\nCHECK_DEADLOCK TRUE\n', encoding="utf8")
        r = WORKER["run"](SKILLS/"tla-workflows/scripts/tlc.py", "--spec", HERE/"Lifecycle.tla",
                          "--java", os.getenv("JAVA_EXE", "java"), "--cfg", cfg, "--out", out/name,
                          expected=int(not full))
        if full:
            require(r["status"] == "completed" and r["remaining"] == 0, "incomplete TLC")
            results[name] = {"distinct": r["distinct"], "remaining": r["remaining"], "version": r["version"]}
        else:
            require(r.get("property_failure") == f"Invariant {prop} is violated.", name)
            text = (out/name/"tlc.stdout").read_text(encoding="utf8")
            trace = [dict(re.findall(r"/\\ (\w+) = (.*)", block)) for block in
                     re.findall(r"@!@!@STARTMSG 2217:4 @!@!@(.*?)@!@!@ENDMSG 2217 @!@!@", text, re.S)]
            require(trace and all(len(state) == 8 for state in trace), "incomplete TLC trace")
            results[name] = {"violated": prop, "trace": trace}
    return results


def handoffs(agent, registry, inputs):
    import hashlib
    authority = agent["authority"]
    orders = agent["orders"]
    require(authority["task"] == "TBD-coupon-lifecycle" and authority["state"] == "closed" and
            authority["epoch"] == len(orders) == 3 and len({o["id"] for o in orders}) == 3, "ledger closure")
    for epoch, (action, target) in enumerate([("review", "Services"), ("implement", "basket-checkout"),
                                             ("revise", "blockchain-guard")], 1):
        order = orders[epoch-1]
        require(order["worker"] == "lifecycle-agent" and (order["epoch"], order["action"], order["target"]) ==
                (epoch, action, target), "order fields")
        if epoch == 1:
            expected = WORKER["digest"](HERE/"evidence/review.md")
            require(agent["reviewFiles"] > 0 and not agent["reviewChanges"], "review scope")
        else:
            work = agent["handoffs"][epoch-2]
            changes = work["changedText"]
            require(changes and set(changes) == set(work["scope"]) and not work["staged"], target)
            expected = hashlib.sha256("".join(f"{changes[k]}  {k}\n" for k in sorted(changes)).encode()).hexdigest()
        require(order["result"] == expected, f"receipt {epoch}")
    final = {}
    for work in agent["handoffs"]:
        final.update(work["changedText"])
    require(final == inputs["worker"], "final delivery does not match worker receipts")
    for stage, files in zip(("afterWorker", "afterRevision"), agent["handoffs"]):
        impact = registry[stage]
        require(set(impact) == {"lifecycle.publication", "lifecycle.delivery"} and
                set(impact["lifecycle.publication"]["reasons"]) == set(files["changedText"]) and
                impact["lifecycle.delivery"]["reasons"] == ["@lifecycle.publication"], f"impact {stage}")
    require(registry["final"]["lifecycle.price"] == {"freshness": "CURRENT", "recorded": "PASS"} and
            set(registry["overall"]) == {"lifecycle.debit", "lifecycle.publication", "lifecycle.delivery"},
            "unexplained registry drift")
    roles, permit = {}, WORKER["permission"]
    for key, facts in [("review", "live !implement review_only"), ("edit", "live implement !review_only"),
                       ("closed", "!live implement !review_only")]:
        roles[key] = permit(facts+" !test_grant worker !research_exception !delegation_grant")
        require(roles[key] == {"edit_code": "allowed" if key == "edit" else "denied",
                              "spawn_worker": "denied", "write_tests": "denied"}, key)
    valid = "active known_order fields_match stored_current claim_matches unanswered"
    decisions = {"current": permit(valid, "submit_order")["submit_order"]}
    for reason, field in [("wrong_target", "fields_match"), ("already_submitted", "unanswered"),
                          ("stale_epoch", "stored_current")]:
        decisions[reason] = permit(valid.replace(field, "!"+field), "submit_order")["submit_order"]
    decisions["already_issued"] = permit("active current_pending", "issue_order")["issue_order"]
    decisions["closed"] = permit("!active !current_pending", "issue_order")["issue_order"]
    probes = agent["probes"]
    require(decisions["current"] == "allowed" and {p["reason"] for p in probes} == set(decisions)-{"current"}
            and all(decisions[p["reason"]] == "denied" for p in probes), "receiver mismatch")
    return {"roles": roles, "guards": decisions, "deniedProbes": len(probes)}
