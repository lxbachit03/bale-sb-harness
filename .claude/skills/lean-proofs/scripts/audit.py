"""Check named theorems in one reviewed, standalone Lean 4 file."""
import argparse
import json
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

# Print each claim and, in the same module, every definition its meaning rests on.
# Proof terms, positions and bound variable names are left out.
STATEMENTS = """import Lean.Elab.Command
import ProofInput

open Lean in
partial def shape : Expr → String
  | .bvar i => s!"#{i}"
  | .sort l => s!"Sort({l})"
  | .const n ls => if ls.isEmpty then s!"{n}" else s!"{n}.{ls}"
  | .app f a => s!"({shape f} {shape a})"
  | .lam _ t b _ => s!"(fun {shape t} => {shape b})"
  | .forallE _ t b _ => s!"({shape t} -> {shape b})"
  | .letE _ t v b _ => s!"(let {shape t} := {shape v}; {shape b})"
  | .lit (.natVal n) => s!"{n}"
  | .lit (.strVal s) => reprStr s
  | .mdata _ e => shape e
  | .proj n i e => s!"{shape e}.{n}.{i}"
  | .fvar _ => "?free"
  | .mvar _ => "?meta"

open Lean in
run_cmd do
  let env ← getEnv
  let here (n : Name) := (env.getModuleIdxFor? n).any fun i => env.header.moduleNames[i.toNat]! == `ProofInput
  let mut claims := #[]
  for target in [TARGETS] do
    unless here target do
      logError m!"{target}: missing from this file"
      continue
    let mut parts := #[]
    let mut seen : NameSet := {}
    let mut queue := #[target]
    while !queue.isEmpty do
      let n := queue.back!
      queue := queue.pop
      if seen.contains n || !here n then continue
      seen := seen.insert n
      let some info := env.find? n | continue
      let body : Option Expr := match info with
        | .defnInfo d => some d.value
        | .opaqueInfo d => some d.value
        | _ => none
      let mut text := s!"{info.levelParams} : {shape info.type}"
      queue := queue ++ info.type.getUsedConstants
      if let some v := body then
        text := text ++ s!" := {shape v}"
        queue := queue ++ v.getUsedConstants
      if let .axiomInfo _ := info then text := "axiom " ++ text
      if let .inductInfo i := info then
        text := text ++ s!" constructors {i.ctors}"
        queue := queue ++ i.ctors.toArray
      parts := parts.push (toString n, Json.str text)
    claims := claims.push (toString target, Json.mkObj parts.toList)
  IO.FS.writeFile "statements.json" (Json.compress (Json.mkObj
    [("version", Json.str Lean.versionString), ("claims", Json.mkObj claims.toList)]))
"""


def statements(args, folder, options):
    """Read the claims from the compiled module, not from the source text."""
    targets = ", ".join("`" + name for name in args.names)
    proc = subprocess.run([args.lean, "--stdin"], input=STATEMENTS.replace("TARGETS", targets), **options)
    if proc.returncode:
        raise ValueError(proc.stdout + proc.stderr)
    return json.loads((folder / "statements.json").read_text(encoding="utf-8"))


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


def check(args, folder):
    source = folder / "ProofInput.lean"
    source.write_bytes(args.source.read_bytes())
    command = [args.lean, "-DwarningAsError=true"]
    if args.save_statements:
        command = [args.lean]
    options = dict(cwd=folder, env={**os.environ, "LEAN_PATH": str(folder)},
                   timeout=args.timeout, capture_output=True, encoding="utf-8")
    build = subprocess.run([*command, "-o", "ProofInput.olean", source.name], **options)
    if build.returncode:
        print(build.stdout + build.stderr, file=sys.stderr)
        return 1
    if args.save_statements:
        found = statements(args, folder, options)
        with args.save_statements.open("x", encoding="utf-8") as out:
            json.dump({"tool": "lean", **found}, out, ensure_ascii=False, indent=1)
        print(f"saved {len(found['claims'])} statements in {args.save_statements}, no proof checked")
        return 0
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
    if args.statements:
        found = statements(args, folder, options)
        saved = json.loads(args.statements.read_text(encoding="utf-8-sig"))
        return compare_statements(saved, "lean", found["version"], found["claims"])
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("names", nargs="+", help="fully qualified theorem names")
    parser.add_argument("--lean", default=os.getenv("LEAN_EXE", "lean"))
    parser.add_argument("--timeout", type=int, default=30, help="seconds per Lean invocation")
    lock = parser.add_mutually_exclusive_group()
    lock.add_argument("--save-statements", type=Path, metavar="FILE",
                      help="record the claims and stop; unfinished proofs are allowed")
    lock.add_argument("--statements", type=Path, metavar="FILE",
                      help="also require the claims recorded by --save-statements")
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
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        print(f"inconclusive: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")
    sys.exit(main())
