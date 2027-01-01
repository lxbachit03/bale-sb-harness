"""Find permission overlaps in a finite Boolean model. Never perform the actions."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

SKILL = Path(__file__).resolve().parents[1]
DOCS = SKILL.parents[2] / "docs-harness"
OUTCOMES = {"allowed": (True, False), "denied": (False, True),
            "conflict": (True, True), "uncovered": (False, False)}


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate JSON key")
    return obj


def load_model(path):
    model = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
    if not model["sources"] or not model["actions"] or not model["facts"]:
        raise ValueError("missing sources, actions or facts")
    for source, expected in model["sources"].items():
        data = (DOCS / source).read_text(encoding="utf-8-sig").encode()
        actual = hashlib.sha256(data).hexdigest()
        if actual != expected:
            raise ValueError(f"Review changed source {source} before updating its SHA-256: {actual}")
    return model


def term(literal, facts):
    name = literal.removeprefix("!")
    if name not in facts:
        raise ValueError(f"unknown fact {literal}")
    return name if literal == name else f"(not {name})"


def guard(literals, facts):
    if not isinstance(literals, list) or not literals:
        raise ValueError(f"expected a nonempty list of literals: {literals}")
    return "(and " + " ".join(term(x, facts) for x in literals) + ")"


def query_parts(model, rules, when):
    facts = model["facts"]
    clauses = {key: f"(not {guard(group, facts)})" for key, group in model["exclude"].items()}
    for literal in when:
        label = "given_" + literal.replace("!", "no_")
        if label in clauses:
            raise ValueError(f"duplicate label {label}")
        clauses[label] = term(literal, facts)

    if set(rules) != {"allow", "deny"} or not all(rules.values()):
        raise ValueError("each action needs independent allow and deny rules")
    symbols = facts.copy()
    sides = []
    for effect in ("allow", "deny"):
        names = []
        for name, literals in rules[effect].items():
            symbol = "hit_" + name
            if name in clauses or name == "goal":
                raise ValueError(f"duplicate or reserved label {name}")
            clauses[name] = f"(= {symbol} {guard(literals, facts)})"
            symbols.append(symbol)
            names.append(symbol)
        sides.append("(or " + " ".join(names) + ")")

    labels = symbols + list(clauses) + ["goal"]
    if len(set(labels)) != len(labels) or any(not re.fullmatch("[a-z][a-z0-9_]*", n) for n in labels):
        raise ValueError("use distinct lowercase names beginning with a letter")
    lines = ["(set-logic QF_UF)", "(set-option :produce-models true)",
             "(set-option :produce-unsat-cores true)"]
    lines.extend(f"(declare-const {s} Bool)" for s in symbols)
    lines.extend(f"(assert (! {expr} :named {k}))" for k, expr in clauses.items())
    goals = {}
    for key, flags in OUTCOMES.items():
        terms = [side if active else f"(not {side})" for side, active in zip(sides, flags)]
        goals[key] = f"(and {' '.join(terms)})"
    return "\n".join(lines), goals, symbols, clauses


def solve(command, text, symbols, clauses, timeout):
    def run(query):
        try:
            proc = subprocess.run(command, input=query, text=True, capture_output=True,
                                  timeout=timeout, check=False)
        except FileNotFoundError as exc:
            raise ValueError(f"missing solver {command[0]}, check --z3 or --cvc5") from exc
        if proc.returncode or proc.stderr or "(error" in proc.stdout:
            raise ValueError(f"{command[0]} exit {proc.returncode}: {proc.stderr or proc.stdout}")
        return proc.stdout.strip()

    # Request evidence only on the appropriate SMT-LIB branch.
    status = run(text)
    if status == "unknown":
        raise ValueError(run(text + "(get-info :reason-unknown)\n"))
    if status not in ("sat", "unsat"):
        raise ValueError(f"unexpected solver response: {status!r}")
    request = "(get-unsat-core)" if status == "unsat" else f"(get-value ({' '.join(symbols)}))"
    query = text + request + "\n"
    output = run(query)
    verdict, _, evidence = output.partition("\n")
    if status != verdict:
        raise ValueError(f"inconsistent solver replies: {status} then {output}")
    if status == "unsat":
        core = evidence.strip("() \n").split()
        if not core or not set(core).issubset(set(clauses) | {"goal"}):
            raise ValueError(f"invalid core: {evidence}")
        return {"status": status, "core": core}, query, output
    pairs = re.findall(r"\((\w+)\s+(true|false)\)", evidence)
    if len(pairs) != len(symbols) or {k for k, _ in pairs} != set(symbols):
        raise ValueError(f"incomplete model: {evidence}")
    return {"status": status, "true": [k for k, v in pairs if v == "true"]}, query, output


def check(args, report):
    model = load_model(args.model)
    actions = model["actions"]
    if args.action:
        if args.action not in actions:
            raise ValueError(f"unknown action {args.action}, choose from {', '.join(actions)}")
        actions = {args.action: actions[args.action]}
    draft = args.allow or args.deny
    if draft:
        if not args.action:
            raise ValueError("specify --action for the proposed rule")
        side = actions[args.action]["allow" if args.allow else "deny"]
        if "proposal" in side:
            raise ValueError("proposal label already used")
        side["proposal"] = draft

    commands = {"z3": [args.z3, "-in", "-smt2", f"-t:{args.timeout * 1000}"]}
    if args.cvc5:
        commands["cvc5"] = [args.cvc5, "--lang=smt2", f"--tlimit-per={args.timeout * 1000}"]
    report.update(solvers=list(commands), facts=model["facts"], when=args.when, results={})
    if args.out:
        args.out.mkdir(parents=True, exist_ok=False)

    conflict = False
    for action, rules in actions.items():
        if not re.fullmatch("[a-z][a-z0-9_]*", action):
            raise ValueError(f"invalid action {action}")
        base, goals, symbols, clauses = query_parts(model, rules, args.when)
        if draft:
            goals["proposal_applies"] = "hit_proposal"
        results = report["results"][action] = {}
        queries = {label: (base, goal) for label, goal in goals.items()}
        if draft and args.when:
            # A narrower grant can deliberately exclude this case and still be reachable.
            unrestricted, _, _, _ = query_parts(model, rules, [])
            queries["proposal_possible"] = (unrestricted, "hit_proposal")
        for label, (prefix, goal) in queries.items():
            query = f"{prefix}\n(assert (! {goal} :named goal))\n(check-sat)\n"
            for engine, command in commands.items():
                result, smt, output = solve(command, query, symbols, clauses, args.timeout)
                if args.out:
                    name = args.out / f"{action}-{label}"
                    if engine == "z3":
                        name.with_suffix(".smt2").write_text(smt, encoding="utf-8")
                    name.with_suffix(f".{engine}.txt").write_text(output + "\n", encoding="utf-8")
                if engine == "z3":
                    results[label] = result
                elif result["status"] != results[label]["status"]:
                    raise ValueError(f"solver disagreement on {action}/{label}")
        if not any(results[k]["status"] == "sat" for k in OUTCOMES):
            raise ValueError(f"impossible context for {action}")
        reachability = "proposal_possible" if args.when else "proposal_applies"
        if draft and results[reachability]["status"] != "sat":
            raise ValueError("proposal cannot apply in any modeled context")
        if results["conflict"]["status"] == "sat":
            conflict = True
        elif not args.when and results["allowed"]["status"] != "sat":
            raise ValueError(f"no reachable permission for {action}")
    if conflict:
        return "conflict"
    if args.no_gaps and any(r["uncovered"]["status"] == "sat" for r in report["results"].values()):
        return "gap"
    return "no_conflict"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, default=SKILL / "assets/permissions.json")
    parser.add_argument("--action", help="limit to one modeled action")
    parser.add_argument("--when", nargs="+", default=[], help="facts, with ! for false")
    proposal = parser.add_mutually_exclusive_group()
    proposal.add_argument("--allow", nargs="+", help="proposed grant when all listed literals hold")
    proposal.add_argument("--deny", nargs="+", help="proposed refusal when all listed literals hold")
    parser.add_argument("--no-gaps", action="store_true", help="also fail when a case has no decision")
    parser.add_argument("--z3", default=os.getenv("Z3_EXE", "z3"))
    parser.add_argument("--cvc5", default=os.getenv("CVC5_EXE"), help="optional second solver")
    parser.add_argument("--timeout", type=int, default=5, help="seconds per solver process")
    parser.add_argument("--out", type=Path, help="new folder for SMT-LIB queries and raw replies")
    args = parser.parse_args()
    if args.timeout < 1:
        parser.error("--timeout must be positive")
    report = {"status": "inconclusive"}
    try:
        report["status"] = check(args, report)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.TimeoutExpired) as exc:
        report["reason"] = str(exc)
    print(json.dumps(report, indent=2))
    return {"no_conflict": 0, "conflict": 1, "gap": 1, "inconclusive": 2}[report["status"]]


if __name__ == "__main__":
    sys.exit(main())
