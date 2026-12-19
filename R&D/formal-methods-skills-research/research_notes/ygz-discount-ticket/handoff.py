"""Replay the recorded worker decisions and the bounded two-delivery acceptance model."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import runpy

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE/"evidence"
PREVIOUS = runpy.run_path(str(HERE.parent/"ygz-coupon-ticket/workflow.py"))
permission = PREVIOUS["permission"]
require = PREVIOUS["require"]
run = PREVIOUS["run"]
digest = PREVIOUS["digest"]
SKILLS = PREVIOUS["SKILLS"]


def receipt(files):
    lines = "".join(f"{files[k]}  {k}\n" for k in sorted(files))
    return hashlib.sha256(lines.encode()).hexdigest()


def authority(agent):
    orders = agent["orders"]
    scopes = agent["scopes"]
    require(agent["authority"]["state"] == "closed" and
            agent["authority"]["task"] == "TBD-fix-coupon-discount" and
            agent["authority"]["epoch"] == len(orders) == len(scopes) == 3, "unfinished handoff")
    require(len({o["id"] for o in orders}) == 3, "duplicate order")
    for i, target in enumerate(["Services", "discount-wire", "basket-pricing"]):
        order, scope = orders[i], scopes[i]
        require(order["target"] == target and order["epoch"] == i+1 and
                order["worker"] == "discount-agent" and not scope["staged"], target)
        changed = set(scope["changedText"])
        if i == 0:
            require(order["action"] == "review" and not changed, target)
            expected = digest(EVIDENCE/"review.md")
        else:
            require(order["action"] == "implement" and changed and changed <= set(scope["scope"]) and
                    changed == set(scope["changedRaw"]), target)
            expected = receipt(scope["changedText"])
        require(order["result"] == expected, f"wrong receipt for {target}")

    roles = {}
    for key, facts in [("review", "live !implement review_only"), ("edit", "live implement !review_only"),
                       ("closed", "!live implement !review_only")]:
        roles[key] = permission(facts+" !test_grant worker !research_exception !delegation_grant")
        require(roles[key] == {"edit_code": "allowed" if key == "edit" else "denied",
                              "spawn_worker": "denied", "write_tests": "denied"}, key)

    # Check one failing guard at a time. A live invalid request can fail several.
    valid = "active known_order fields_match stored_current claim_matches unanswered"
    decisions = {"current": permission(valid, "submit_order")["submit_order"]}
    for reason, field in [("wrong_target", "fields_match"), ("already_submitted", "unanswered"),
                          ("stale_epoch", "stored_current")]:
        decisions[reason] = permission(valid.replace(field, "!"+field), "submit_order")["submit_order"]
    decisions["already_issued"] = permission("active current_pending", "issue_order")["issue_order"]
    decisions["closed"] = permission("!active !current_pending", "issue_order")["issue_order"]
    probes = agent["probes"]
    require(decisions["current"] == "allowed" and {p["reason"] for p in probes} == set(decisions)-{"current"}
            and all(decisions[p["reason"]] == "denied" for p in probes), "receiver mismatch")
    return {"roles": roles, "guards": decisions, "rejectedProbes": len(probes)}


def acceptance(scores, out):
    wire, cart = [], []
    for i, name in [(2, "wire"), (3, "final")]:
        checks = scores[name]["byCriterion"]
        if checks["AC1"] == [128, 128]:
            wire.append(str(i))
        if all(checks[k] == [n, n] for k, n in [("AC2", 128), ("AC3", 128), ("AC4", 64)]):
            cart.append(str(i))
    require(wire == ["2", "3"] and cart == ["3"], "different claims, review the model bounds")
    result = {}
    for case in ("strict", "wireOnly", "ignoreVerdict", "oldOrder", "oldReport", "reuseWitness"):
        gate = "strict" if case == "reuseWitness" else case
        invariant = "NoReuse" if case == "reuseWitness" else "Valid"
        cfg = out/f"{case}.cfg"
        cfg.write_text(f'SPECIFICATION Spec\nCONSTANTS\n  Gate = "{gate}"\n'
                       f'  WirePass = {{{", ".join(wire)}}}\n  CartPass = {{{", ".join(cart)}}}\n'
                       f'INVARIANT Bound {invariant}\nCHECK_DEADLOCK TRUE\n', encoding="utf8")
        report = run(SKILLS/"tla-workflows/scripts/tlc.py", "--spec", HERE/"DiscountAcceptance.tla",
                     "--java", os.getenv("JAVA_EXE", "java"), "--cfg", cfg, "--out", out/case,
                     expected=int(case != "strict"))
        if case == "strict":
            require(report["status"] == "completed" and report["remaining"] == 0, "incomplete exploration")
            result[case] = {"distinct": report["distinct"], "remaining": report["remaining"]}
        else:
            require(report.get("property_failure") == f"Invariant {invariant} is violated.", case)
            log = (out/case/"tlc.stdout").read_text(encoding="utf8")
            states = []
            for block in re.findall(r'@!@!@STARTMSG 2217:4 @!@!@(.*?)@!@!@ENDMSG 2217 @!@!@', log, re.S):
                state = dict(re.findall(r'/\\ (\w+) = (\w+)', block))
                states.append([int(state[k]) for k in ("revision", "receipt", "wire", "cart")]
                              + [state["resolved"] == "TRUE"])
            require(states and states[-1][-1], f"missing TLC trace {case}")
            result[case] = {"violated": invariant, "trace": states}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    out = parser.parse_args().out.resolve()
    out.mkdir(parents=True)
    agent = json.loads((EVIDENCE/"agent.json").read_bytes())
    scores = json.loads((EVIDENCE/"scores.json").read_bytes())
    registry = json.loads((EVIDENCE/"registry.json").read_bytes())
    # The wire projection can be reused only for a pricing-only edit.
    require(set(registry["pricingOnly"]) == {"discount.cart"} and
            sorted(registry["pricingOnly"]["discount.cart"]["reasons"]) ==
            sorted(agent["scopes"][2]["changedText"]), "wire inputs changed")
    result = {"worker": authority(agent), "columns": ["revision", "receipt", "wire", "cart", "resolved"],
              "tlc": acceptance(scores, out)}
    (out/"handoff.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf8")
    print("Reproduced the permission decisions and six TLC outcomes.")


if __name__ == "__main__":
    main()
