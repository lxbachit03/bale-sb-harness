"""Compare ordered check-sat answers for a reviewed, self-contained SMT-LIB model."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys


def check_queries(text, expected):
    # Count requests outside comments, string literals and quoted symbols.
    code = re.sub(r';[^\n]*|"(?:[^"]|"")*"|\|[^|]*\|', " ", text)
    requests = re.findall(r"\(\s*check-sat(?:-assuming)?(?=[\s)])", code)
    if len(requests) != len(expected):
        raise ValueError(f"expected {len(expected)} answers for {len(requests)} queries")
    if re.search(r"\(\s*echo\b", code):
        for literal in re.findall(r'"(?:[^"]|"")*"', text):
            if any(line.strip() in {"sat", "unsat", "unknown"}
                   for line in literal[1:-1].splitlines()):
                raise ValueError("echoed status text can be confused with a solver answer")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--expect", required=True, nargs="+", choices=("sat", "unsat"),
                        help="expected replies in query order")
    parser.add_argument("--z3", default=os.getenv("Z3_EXE", "z3"))
    parser.add_argument("--cvc5", default=os.getenv("CVC5_EXE"), help="optional second solver")
    parser.add_argument("--timeout", type=int, default=30, help="seconds per solver process")
    args = parser.parse_args()
    if args.timeout < 1:
        parser.error("--timeout must be positive")

    commands = {"z3": [args.z3, "-in", "-smt2"]}
    if args.cvc5:
        commands["cvc5"] = [args.cvc5, "--lang=smt2", "--incremental", "--produce-models"]

    runs = {}
    report = {"status": "inconclusive", "expected": args.expect, "solvers": runs}
    try:
        text = args.model.read_text(encoding="utf-8-sig")
        check_queries(text, args.expect)
        model = text.encode("utf-8")
        report["model_sha256"] = hashlib.sha256(model).hexdigest()
        for name, command in commands.items():
            runs[name] = {}
            try:
                proc = subprocess.run(command, input=model, capture_output=True, timeout=args.timeout)
            except OSError as exc:
                raise ValueError(f"cannot run {name} ({command[0]}): {exc}") from exc
            output = proc.stdout.decode("utf-8")
            errors = proc.stderr.decode("utf-8")
            lines = [line.strip() for line in output.splitlines()]
            answers = [s for s in lines if s in ("sat", "unsat", "unknown")]
            runs[name].update(answers=answers, stdout=output, stderr=errors, exit=proc.returncode)
            if (proc.returncode or errors.strip() or "unsupported" in lines
                    or re.search(r'(?m)^\s*\(error\s+"', output)):
                raise ValueError(f"{name} diagnostic or nonzero exit, inspect its reply")
            if "unknown" in answers or len(answers) != len(args.expect):
                raise ValueError(f"{name} returned unknown or an unexpected number of answers")
            if answers != runs["z3"]["answers"]:
                raise ValueError("solver disagreement")
        report["status"] = "match" if runs["z3"]["answers"] == args.expect else "mismatch"
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        report["reason"] = str(exc)
    print(json.dumps(report, indent=2))
    return {"match": 0, "mismatch": 1, "inconclusive": 2}[report["status"]]


if __name__ == "__main__":
    sys.exit(main())
