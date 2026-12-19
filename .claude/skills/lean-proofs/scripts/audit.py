"""Check named theorems in one reviewed, standalone Lean 4 file."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

# Inspect the compiled module independently of the source's own output.
AUDIT = """import Lean.Elab.Command
import Lean.Util.CollectAxioms
import ProofInput

open Lean in
run_cmd do
  let env ← getEnv
  let permitted := [`propext, `Classical.choice, `Quot.sound]
  for n in [TARGETS] do
    let some (.thmInfo _) := env.find? n
      | logError m!"{n}: expected a theorem"
        continue
    let some i := env.getModuleIdxFor? n
      | logError m!"{n}: missing origin"
        continue
    unless env.header.moduleNames[i.toNat]! == `ProofInput do
      logError m!"{n}: imported from a different module"
      continue
    let deps ← Lean.collectAxioms n
    let extra := deps.filter fun ax => !permitted.contains ax
    if extra.isEmpty then
      logInfo m!"checked {n} {deps}"
    else
      logError m!"{n}: unexpected axioms {extra}"
"""


def check(args, folder):
    source = folder / "ProofInput.lean"
    source.write_bytes(args.source.read_bytes())
    command = [args.lean, "-DwarningAsError=true"]
    options = dict(cwd=folder, env={**os.environ, "LEAN_PATH": str(folder)},
                   timeout=args.timeout, capture_output=True, encoding="utf-8")
    build = subprocess.run([*command, "-o", "ProofInput.olean", source.name], **options)
    if build.returncode:
        print(build.stdout + build.stderr, file=sys.stderr)
        return 1
    targets = ", ".join("`" + name for name in args.names)
    proof = subprocess.run([*command, "--stdin"], input=AUDIT.replace("TARGETS", targets),
                           **options)
    print(proof.stdout + proof.stderr, end="")
    if proof.returncode:
        return 1
    checked = re.findall(r"^checked (\S+) ", proof.stdout, re.MULTILINE)
    if checked != args.names:
        print("inconclusive: missing target evidence", file=sys.stderr)
        return 2
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("names", nargs="+", help="fully qualified theorem names")
    parser.add_argument("--lean", default=os.getenv("LEAN_EXE", "lean"))
    parser.add_argument("--timeout", type=int, default=30, help="seconds per Lean invocation")
    args = parser.parse_args()
    if args.timeout <= 0 or args.source.suffix != ".lean":
        parser.error("use a .lean file and a positive timeout")
    if any(not re.fullmatch(r"[A-Za-z_][A-Za-z_0-9']*", part)
           for name in args.names for part in name.split(".")):
        parser.error("use ordinary dot-separated ASCII identifiers")
    try:
        if Path(args.lean).is_file():
            args.lean = str(Path(args.lean).resolve())
        with tempfile.TemporaryDirectory(prefix="lean-audit-") as folder:
            return check(args, Path(folder))
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(f"inconclusive: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")
    sys.exit(main())
