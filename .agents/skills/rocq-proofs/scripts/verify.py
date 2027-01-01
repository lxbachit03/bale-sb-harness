"""Compile a reviewed flat Rocq project and audit named claims, optionally extracting OCaml."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


def run(argv, work, timeout):
    proc = subprocess.run(argv, cwd=work, capture_output=True, encoding="utf-8", timeout=timeout)
    if proc.returncode:
        raise ValueError(f"{' '.join(argv)}\n{proc.stdout}{proc.stderr}")
    if proc.stderr.strip():
        print(proc.stderr, file=sys.stderr)
    return proc.stdout.strip()


def statements(args, work, modules):
    """Print each claim and every supplied definition its meaning rests on, without proofs."""
    header = ("Require " + " ".join(modules) + ".\nSet Printing All.\nSet Printing Fully Qualified.\n"
              "Set Printing Width 1000000.\nSet Printing Depth 1000000.\n")
    name_in = re.compile(r"(?<![\w.'])(?:" + "|".join(modules) + r")(?:\.[A-Za-z_][\w']*)+")

    def ask(queries):
        # A marker before each answer keeps the replies apart.
        text = "".join(f'Goal True. idtac "@@{i}". exact I. Qed.\n{q}\n' for i, q in enumerate(queries))
        (work / "ReadClaims.v").write_text(header + text, encoding="utf-8")
        out = run([args.rocq, "compile", "-q", "ReadClaims.v"], work, args.timeout)
        replies = re.split(r"^@@\d+$", out, flags=re.M)[1:]
        if len(replies) != len(queries):
            raise ValueError("could not separate the printed statements")
        return [" ".join(r.split()) for r in replies]

    texts, pending = {}, list(args.theorems)
    while pending:
        about = ask([f"About {n}." for n in pending])
        # A claim or an opaque proof counts by its type, anything else by its body too.
        closed = [n in args.theorems or " is opaque" in a or " is an axiom" in a
                  for n, a in zip(pending, about)]
        for n, reply in zip(pending, ask([f"Check @{n}." if c else f"Print {n}."
                                          for n, c in zip(pending, closed)])):
            texts[n] = reply
        pending = sorted({m for n in pending for m in name_in.findall(texts[n])} - texts.keys())
    claims = {}
    for target in args.theorems:
        reach, queue = {}, [target]
        while queue:
            n = queue.pop()
            if n not in reach:
                reach[n] = texts[n]
                queue.extend(name_in.findall(texts[n]))
        claims[target] = reach
    return claims


def compare_statements(saved, tool, version, found):
    """Return an exit code after comparing named claims with an earlier --save-statements file."""
    if saved.get("tool") != tool or not isinstance(saved.get("claims"), dict):
        raise ValueError(f"expected a {tool} file from --save-statements")
    absent = [name for name in found if name not in saved["claims"]]
    if absent:
        raise ValueError(f"no saved statement for {absent}")
    changed = False
    for name, parts in found.items():
        before = saved["claims"][name]
        for part in sorted(before.keys() | parts.keys()):
            if before.get(part) != parts.get(part):
                changed = True
                print(f"statement changed: {name}, in {part}\n  before: {before.get(part, 'absent')[:600]}"
                      f"\n  after:  {parts.get(part, 'absent')[:600]}", file=sys.stderr)
    if changed and saved.get("version") != version:
        raise ValueError(f"saved with {saved.get('version')}, now {version}; save again with one version")
    if not changed:
        print(f"statements unchanged: {len(found)}")
    return int(changed)


def verify(args, work):
    modules = []
    for path in args.files:
        if path.suffix != ".v" or not re.fullmatch("[A-Za-z][A-Za-z0-9_]*", path.stem):
            raise ValueError(f"expected a simple Rocq filename: {path}")
        if path.stem in modules + ["AuditTargets", "ExportCode", "ReadClaims"]:
            raise ValueError(f"duplicate or reserved module: {path.stem}")
        modules.append(path.stem)
        shutil.copyfile(path, work / path.name)

    targets = args.theorems + args.extract
    for name in targets:
        if (name.split(".")[0] not in modules or
                not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*(\.[A-Za-z_][A-Za-z0-9_']*)+", name)):
            raise ValueError(f"use a qualified target from the supplied modules: {name}")

    def compile_file(name):
        return run([args.rocq, "compile", "-q", name], work, args.timeout)

    version = run([args.rocq, "--version"], work, args.timeout)
    print(version)
    for path in args.files:
        compile_file(path.name)
    if args.save_statements:
        claims = statements(args, work, modules)
        with args.save_statements.open("x", encoding="utf-8") as out:
            json.dump({"tool": "rocq", "version": version, "claims": claims}, out, ensure_ascii=False, indent=1)
        print(f"saved {len(claims)} statements in {args.save_statements}, no proof checked")
        return 0
    header = "Require " + " ".join(modules) + ".\n"
    audit = [header]
    for name in targets:
        audit.append(f"Check {name}.")
        if name in args.theorems:
            audit.append(f"Goal True. let T := type of {name} in let S := type of T in "
                         "constr_eq S Prop. exact I. Qed.")
        audit.append(f"Print Assumptions {name}.")
    (work / "AuditTargets.v").write_text("\n".join(audit) + "\n", encoding="utf-8")
    output = compile_file("AuditTargets.v")
    print(output)
    if output.splitlines().count("Closed under the global context") != len(targets):
        raise ValueError("expected one closed assumption report per target")

    if args.statements:
        saved = json.loads(args.statements.read_text(encoding="utf-8-sig"))
        if compare_statements(saved, "rocq", version, statements(args, work, modules)):
            return 1
    if args.kernel:
        print(run([args.rocq, "check", "-silent", "-o", *modules], work, args.timeout))
    if args.extract:
        recipe = ("From Corelib Require Extraction.\n" + header +
                  'Extraction Language OCaml.\nSet Extraction Output Directory ".".\n'
                  'Extraction "receiver.ml" ' + " ".join(args.extract) + ".\n")
        (work / "ExportCode.v").write_text(recipe, encoding="utf-8")
        compile_file("ExportCode.v")
        files = ["receiver.mli", "receiver.ml"]
        run(["ocamlc", "-c", *files], work, args.timeout)
        args.out.mkdir()
        for name in files:
            shutil.copyfile(work / name, args.out / name)
        print(f"OCaml compiled, sources in {args.out}")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help="flat .v sources in dependency order")
    parser.add_argument("--theorems", nargs="+", required=True, help="Module.theorem ...")
    parser.add_argument("--extract", nargs="+", default=[], help="Module.function ...")
    parser.add_argument("--out", type=Path, help="new directory for extracted OCaml sources")
    parser.add_argument("--kernel", action="store_true", help="also recheck compiled modules")
    parser.add_argument("--rocq", default=os.getenv("ROCQ", "rocq"))
    parser.add_argument("--timeout", type=int, default=60, help="seconds per process")
    lock = parser.add_mutually_exclusive_group()
    lock.add_argument("--save-statements", type=Path, metavar="FILE",
                      help="record the claims and stop; unfinished proofs are allowed")
    lock.add_argument("--statements", type=Path, metavar="FILE",
                      help="also require the claims recorded by --save-statements")
    args = parser.parse_args()
    if args.timeout < 1 or bool(args.extract) != bool(args.out):
        parser.error("use a positive timeout and specify --extract and --out together")
    try:
        if args.out and args.out.exists():
            parser.error("output directory already exists")
        if Path(args.rocq).is_file():
            args.rocq = str(Path(args.rocq).resolve())
        with tempfile.TemporaryDirectory(prefix="rocq-check-") as folder:
            return verify(args, Path(folder))
    except ValueError as exc:
        print(f"not verified: {exc}", file=sys.stderr)
        return 1
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(f"inconclusive: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")
    sys.exit(main())
