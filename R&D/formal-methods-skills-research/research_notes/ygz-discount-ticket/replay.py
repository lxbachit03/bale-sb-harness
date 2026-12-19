"""Recheck this ticket. Optionally reproduce the registry or build the four C# variants."""
import argparse
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
EV = HERE/"evidence"
H = runpy.run_path(str(HERE/"handoff.py"))
SKILLS = H["SKILLS"]
require, digest = H["require"], H["digest"]
NAMES = ("before", "wide", "wire", "final")


def read(path):
    return json.loads(path.read_bytes())


def command(script, *args, expected=0):
    p = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", script, *args], timeout=500)
    require(p.returncode == expected, f"{script.name} returned {p.returncode}")


def restore(root, data):
    # Restore the original portable fingerprints. The baseline must be local to this clone.
    folder = root/"formal-verification"
    folder.mkdir()
    models, records = folder/"models", folder/"records"
    models.mkdir()
    records.mkdir()
    for file, value in [("registry", data["definitions"]), ("evidence", data["saved"])]:
        (folder/f"{file}.json").write_text(json.dumps(value, indent=2)+"\n", encoding="utf8")
    (records/"reference.txt").write_text("\n".join(read(EV/"rocq.json")), encoding="utf8")
    shutil.copyfile(EV/"before.json", records/"before.json")
    (records/"cart.json").write_text(json.dumps(read(EV/"scores.json")["before"], indent=2)+"\n", encoding="utf8")
    lines = (HERE/"ticket/ticket.md").read_text(encoding="utf8").splitlines()
    contract = [l.replace("[x]", "[ ]") for l in lines if l.startswith("- [x] AC")]
    (models/"contract.txt").write_text("\n".join(contract)+"\n", encoding="utf8")
    pilot = HERE.parent/"ygz-coupons"
    for name, src in {"Discount.v": pilot/"Discount.v", "adapter.ml": pilot/"adapter.ml",
                      "reference.py": pilot/"verify.py", "controls.py": pilot/"capture.py",
                      "database.py": HERE.parent/"ygz-coupon-ticket/observe.py",
                      "Observe.cs": HERE/"Observe.cs", "capture.py": HERE/"capture.py",
                      "compare.py": HERE/"compare.py"}.items():
        shutil.copyfile(src, models/name)
    verifier = Path("rocq-proofs/scripts/verify.py")
    dest = root/".agents/skills"/verifier
    dest.parent.mkdir(parents=True)
    shutil.copyfile(SKILLS/verifier, dest)


def project(source, out, feed, files):
    source = source.resolve(strict=True)
    require(source.is_dir() and not out.is_relative_to(source), "need a separate local clone")
    root = out/"YGZ"
    git = ["git", "--no-optional-locks", "-c", "core.longpaths=true", "-c", "core.commitGraph=false",
           "-c", f"safe.directory={source.as_posix()}", "-c", f"safe.directory={source.as_posix()}/.git"]
    subprocess.run([*git, "clone", "--quiet", "--no-hardlinks", "--no-checkout", "--", source, root],
                   check=True, timeout=180)
    git.extend(["-C", root])
    subprocess.run([*git, "checkout", "--quiet", "--detach", read(EV/"before.json")["revision"]],
                   check=True, timeout=120)
    data = read(EV/"registry.json")
    restore(root, data)
    registry = [SKILLS/"formal-verification/scripts/registry.py", "--root", root, "--json"]
    scopes = read(EV/"agent.json")["scopes"]
    comparisons = {"before": [], "wire": [("before", "wireOnly")],
                   "final": [("wire", "pricingOnly"), ("before", "overall")]}
    for i, name in enumerate(("before", "wire", "final")):
        if i:
            changes = scopes[i]["changedText"]
            patch = [*git, "apply", *[f"--include={p}" for p in changes]]
            subprocess.run([*patch, "--check", HERE/"coupon-discount.patch"], check=True)
            subprocess.run([*patch, HERE/"coupon-discount.patch"], check=True)
            for path, fingerprint in changes.items():
                require(digest(root/path) == fingerprint, f"wrong delivery {path}")
        snapshot = H["run"](*registry, expected=int(i != 0))
        (out/f"{name}.json").write_text(json.dumps(snapshot, indent=2)+"\n", encoding="utf8")
        states = {r["id"]: {"freshness": r["status"], "recorded": r["verdict"]} for r in snapshot["checks"]}
        require(states == data["checks"][name], f"review registry {name}")
        for prior, change in comparisons[name]:
            report = H["run"](*registry, "--baseline", out/f"{prior}.json", expected=1)
            require(report["impact"] == data[change], f"unexpected {change} impact")
        if feed:
            for variant in (("before", "wide") if not i else (name,)):
                folder = out/variant
                command(HERE/"capture.py", "--out", folder, "--source", root, "--feed", feed,
                        *(["--wide"] if variant == "wide" else []))
                files[variant] = folder/"observed.json"
    actual = set(subprocess.check_output([*git, "diff", "--name-only"], text=True).splitlines())
    require(actual == set(scopes[1]["changedText"]) | set(scopes[2]["changedText"]), "patch scope")
    subprocess.run([*git, "diff", "--check"], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--ygz", type=Path, help="local repository containing b144931")
    parser.add_argument("--feed", type=Path, help="also build and run with this local NuGet feed")
    args = parser.parse_args()
    out = args.out.resolve()
    require(not out.is_relative_to(HERE.parents[3]) and
            (not args.ygz or not out.is_relative_to(args.ygz.resolve())), "use a fresh external output directory")
    require(not args.feed or (args.ygz and args.feed.is_dir()), "--feed needs a directory and --ygz")
    out.mkdir(parents=True)
    for rel, fingerprint in read(EV/"inputs.json")["files"].items():
        require(digest(HERE/rel) == fingerprint, f"review changed input {rel}")
    files = {name: EV/f"{name}.json" for name in NAMES}
    if args.ygz:
        project(args.ygz, out, args.feed, files)
    proof = out/"comparison"
    # The original and the two partial variants must fail. Check each individual result below.
    command(HERE/"compare.py", *files.values(), "--out", proof, expected=1)
    scores = read(proof/"summary.json")
    require(len(scores) == len(NAMES) and dict(zip(NAMES, scores)) == read(EV/"scores.json"), "changed scores")
    require([s["status"] for s in scores] == ["FAIL", "FAIL", "FAIL", "PASS"], "changed verdicts")
    command(HERE/"handoff.py", "--out", out/"acceptance")
    print("Reproduced the three failing variants and passing final delivery.")


if __name__ == "__main__":
    main()
