"""Compile a reviewed flat Rocq project and audit named claims, optionally extracting OCaml."""
import argparse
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


def verify(args, work):
    modules = []
    for path in args.files:
        if path.suffix != ".v" or not re.fullmatch("[A-Za-z][A-Za-z0-9_]*", path.stem):
            raise ValueError(f"expected a simple Rocq filename: {path}")
        if path.stem in modules + ["AuditTargets", "ExportCode"]:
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

    print(run([args.rocq, "--version"], work, args.timeout))
    for path in args.files:
        compile_file(path.name)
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help="flat .v sources in dependency order")
    parser.add_argument("--theorems", nargs="+", required=True, help="Module.theorem ...")
    parser.add_argument("--extract", nargs="+", default=[], help="Module.function ...")
    parser.add_argument("--out", type=Path, help="new directory for extracted OCaml sources")
    parser.add_argument("--kernel", action="store_true", help="also recheck compiled modules")
    parser.add_argument("--rocq", default=os.getenv("ROCQ", "rocq"))
    parser.add_argument("--timeout", type=int, default=60, help="seconds per process")
    args = parser.parse_args()
    if args.timeout < 1 or bool(args.extract) != bool(args.out):
        parser.error("use a positive timeout and specify --extract and --out together")
    try:
        if args.out and args.out.exists():
            parser.error("output directory already exists")
        if Path(args.rocq).is_file():
            args.rocq = str(Path(args.rocq).resolve())
        with tempfile.TemporaryDirectory(prefix="rocq-check-") as folder:
            verify(args, Path(folder))
    except ValueError as exc:
        print(f"not verified: {exc}", file=sys.stderr)
        return 1
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(f"inconclusive: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")
    sys.exit(main())
