"""Replay one ticket's saved observations, handoffs and acceptance model, without Docker."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parents[3]/".agents/skills"
DATA = HERE/"evidence"
GUARDS = HERE.parent/"Formal methods skills need a Harness pilot before adoption/epoch-guards.json"


def load(name):
    return json.loads((DATA/f"{name}.json").read_bytes())


def digest(path):
    return hashlib.sha256(path.read_text(encoding="utf-8-sig").encode()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def run(script, *args, expected=0):
    proc = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", script, *args],
                          encoding="utf8", capture_output=True, timeout=130)
    require(proc.returncode == expected, f"{script.name}: {proc.stderr or proc.stdout}")
    return json.loads(proc.stdout)


def code(out, capture):
    for name, fingerprint in capture["inputsText"].items():
        require(digest(HERE/name) == fingerprint, f"review changed input {name}")
    scores = {}
    for name, expected in {"before": 2, "naive": 5, "candidate": 26, "final": 26, "replicated": 26}.items():
        src = DATA/f"{name}.json"
        require(digest(src) == capture["cases"][name]["observationsText"], f"changed {name}")
        score = run(HERE/"adjudicate.py", src, "--out", out/name, expected=int(expected != 26))
        require(score["matchedScenarios"] == expected, f"outcome changed for {name}")
        scores[name] = score
    return scores


def permission(facts, action=None):
    args = ["--model", GUARDS, "--action", action] if action else []
    report = run(SKILLS/"z3-constraints/scripts/check.py", *args, "--when", *facts.split())
    require(set(report["solvers"]) == {"z3", "cvc5"}, "need both solvers")
    result = {}
    for key, outcomes in report["results"].items():
        possible = [k for k, v in outcomes.items() if v["status"] == "sat"]
        require(possible in (["allowed"], ["denied"]), f"ambiguous permission {key}")
        result[key] = possible[0]
    return result


def handoffs(capture):
    agent = load("agent")
    orders, scopes = agent["orders"], agent["workerScope"]
    task = agent["authority"]
    require(task["state"] == "closed" and task["epoch"] == len(orders) == len(scopes) == 3, "closure")
    history = load("registry")["history"]
    cases = capture["cases"]
    require(cases["replicated"]["handlerRaw"] == cases["final"]["handlerRaw"], "patch replay")
    require(history["before"]["handlerText"] == cases["before"]["handlerText"], "baseline")
    for i, (label, role) in enumerate([("review", "review"), ("candidate", "implement"), ("final", "revise")]):
        order, scope = orders[i], scopes[i]
        require(order["epoch"] == i+1 and order["action"] == role and
                order["worker"] == scope["worker"] and not scope["staged"], role)
        if i == 0:
            require(scope["changed"] == [] and order["target"] == "Services/Discount", role)
            expected = digest(DATA/"review.md")
        else:
            require(scope["changed"] == [order["target"]] == [capture["handler"]], role)
            require(history[label]["handlerText"] == cases[label]["handlerText"], label)
            impact = history[label]["impactSincePrevious"]
            require(list(impact) == ["coupon.postgres"] and
                    impact["coupon.postgres"]["reasons"] == scope["changed"], "registry impact")
            expected = cases[label]["handlerRaw"]
        require(order["result"] == scope["sha256"] == expected, f"receipt {role}")

    roles = {}
    for name, facts in [("review", "live !implement review_only"), ("implementAndRevise", "live implement !review_only"),
                        ("closed", "!live implement !review_only")]:
        roles[name] = permission(facts+" !test_grant worker !research_exception !delegation_grant")
        edit = "allowed" if name == "implementAndRevise" else "denied"
        require(roles[name] == {"edit_code": edit, "write_tests": "denied", "spawn_worker": "denied"}, name)

    # Isolate each denied predicate. A real request can violate several guards at once.
    submit = "active known_order fields_match stored_current claim_matches unanswered"
    guards = {"current": permission(submit, "submit_order")["submit_order"]}
    require(guards["current"] == "allowed", "positive submission")
    for reason, field in [("wrong_target", "fields_match"), ("already_submitted", "unanswered"),
                          ("stale_epoch", "stored_current")]:
        guards[reason] = permission(submit.replace(field, "!"+field), "submit_order")["submit_order"]
    guards["already_issued"] = permission("active current_pending", "issue_order")["issue_order"]
    guards["closed"] = permission("!active !current_pending", "issue_order")["issue_order"]
    probes = agent["coordinatorProbes"]
    require(len(probes) == 7 and {p["reason"] for p in probes} == set(guards)-{"current"} and
            all(guards[p["reason"]] == "denied" for p in probes), "negative probes")
    return {"roles": roles, "guardDecisions": guards, "deniedProbes": len(probes)}


def acceptance(out, scores):
    passing = [str(n) for n, key in [(2, "candidate"), (3, "final")] if scores[key]["status"] == "PASS"]
    results = {}
    for case in ["strict", "oldOrder", "oldProof", "buildOnly", "witness"]:
        gate = "strict" if case == "witness" else case
        invariant = "NeverResolveFinal" if case == "witness" else "SameRevision"
        cfg = out/f"{case}.cfg"
        cfg.write_text(f'SPECIFICATION Spec\nCONSTANTS\n  Gate = "{gate}"\n'
                       f'  Passing = {{{", ".join(passing)}}}\nINVARIANT Bound {invariant}\n'
                       'CHECK_DEADLOCK TRUE\n', encoding="utf8")
        report = run(SKILLS/"tla-workflows/scripts/tlc.py", "--spec", HERE/"TicketAcceptance.tla",
                     "--java", os.getenv("JAVA_EXE", "java"), "--cfg", cfg, "--out", out/case,
                     expected=int(case != "strict"))
        if case == "strict":
            require(report["status"] == "completed" and report["remaining"] == 0, "incomplete TLC")
        else:
            require(report.get("property_failure") == f"Invariant {invariant} is violated.", case)
        results[case] = {k: report[k] for k in ("status", "distinct", "property_failure") if k in report}
    return results


def project(out, capture, source):
    """Reconstruct the portable registry in a fresh local clone. Recreate the checkout-bound baseline."""
    root = out/"YGZ"
    source = source.resolve(strict=True)
    require(source.is_dir() and not out.is_relative_to(source), "use an external workspace")
    args = ["git", "-c", "core.longpaths=true", "-c", f"safe.directory={source.as_posix()}",
            "-c", f"safe.directory={source.as_posix()}/.git"]
    subprocess.run([*args, "clone", "--quiet", "--local", "--no-hardlinks", "--no-checkout",
                    "--", source, root], check=True, timeout=120)
    git = [*args, "-C", root]
    subprocess.run([*git, "checkout", "--quiet", "--detach", capture["ygz"]], check=True, timeout=90)
    data = load("registry")
    folder = root/"formal-verification"
    folder.mkdir()
    models, records = folder/"models", folder/"records"
    models.mkdir()
    records.mkdir()
    for file, key in [("registry", "definitions"), ("evidence", "evidence")]:
        (folder/f"{file}.json").write_text(json.dumps(data[key], indent=2)+"\n", encoding="utf8")
    (records/"lean.txt").write_text("\n".join(data["leanAudit"])+"\n", encoding="utf8")
    (records/"original.json").write_text(json.dumps(load("before"), indent=2)+"\n", encoding="utf8")
    ticket = (HERE/"ticket/ticket.md").read_text(encoding="utf8").splitlines()
    contract = [line.replace("[x]", "[ ]") for line in ticket if line.startswith("- [x] AC")]
    (models/"contract.txt").write_text("\n".join(contract)+"\n", encoding="utf8")
    for file in (HERE/"Observe.cs", HERE/"observe.py", HERE.parent/"ygz-coupons/Quantity.lean"):
        shutil.copyfile(file, models/file.name)
    audit = Path("lean-proofs/scripts/audit.py")
    tool = root/".agents/skills"/audit
    tool.parent.mkdir(parents=True)
    shutil.copyfile(SKILLS/audit, tool)

    command = [SKILLS/"formal-verification/scripts/registry.py", "--root", root, "--json"]
    before = run(*command)
    baseline = out/"baseline.json"
    baseline.write_text(json.dumps(before), encoding="utf8")
    patch = HERE/"coupon-quantity.patch"
    subprocess.run([*git, "apply", "--check", patch], check=True)
    subprocess.run([*git, "apply", patch], check=True)
    after = run(*command, "--baseline", baseline, expected=1)
    require(after["impact"] == data["impactAgainstBaseline"], "unexpected registry impact")
    require(digest(root/capture["handler"]) == capture["cases"]["final"]["handlerText"], "patch mismatch")
    for name, report in [("before", before), ("final", after)]:
        checks = {r["id"]: {"freshness": r["status"], "recorded": r["verdict"]} for r in report["checks"]}
        require(checks == data["history"][name]["checks"], f"registry {name}")
    (out/"after.json").write_text(json.dumps(after, indent=2)+"\n", encoding="utf8")
    print("Reproduced coupon.postgres CURRENT to STALE in a disposable YGZ clone.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--ygz", type=Path, help="optional local clone containing b144931")
    args = parser.parse_args()
    out = args.out.resolve()
    require(not out.is_relative_to(HERE.parents[3]), "use a fresh directory outside the Harness")
    if args.ygz:
        require(not out.is_relative_to(args.ygz.resolve()), "use a directory outside YGZ")
    out.mkdir(parents=True)
    capture = load("capture")
    scores = code(out, capture)
    report = {"scenarios": scores, "authority": handoffs(capture), "tlc": acceptance(out, scores)}
    if args.ygz:
        project(out, capture, args.ygz)
    (out/"summary.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf8")
    print("Reproduced the five comparisons, worker scope and decisions, and five TLC outcomes.")


if __name__ == "__main__":
    main()
