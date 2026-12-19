"""Apply the prerequisite patches and the local phase 11 experiment in a fresh YGZ clone."""
import argparse
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys

HERE = Path(__file__).resolve().parent
CAPTURE = runpy.run_path(str(HERE/"capture.py"))
PG = CAPTURE["PG"]


def measure(root, feed, out):
    source = root.resolve(strict=True)
    if not source.is_dir() or out.is_relative_to(source):
        raise ValueError("use an existing local YGZ repository and separate output path")
    repo = out/"YGZ"
    git = ["git", "--no-optional-locks", "-c", "core.longpaths=true", "-c", "core.commitGraph=false",
           "-c", f"safe.directory={source.as_posix()}", "-c", f"safe.directory={source.as_posix()}/.git"]
    subprocess.run([*git, "clone", "--no-hardlinks", "--quiet", "--no-checkout", "--", source, repo],
                   check=True, timeout=180)
    git.extend(["-C", repo])
    subprocess.run([*git, "checkout", "--quiet", "--detach", PG["PIN"]], check=True)

    def apply(patch):
        subprocess.run([*git, "apply", "--check", patch], check=True)
        subprocess.run([*git, "apply", patch], check=True)

    def build(name):
        dest = out/name
        os.environ.update(DOTNET_CLI_HOME=str(dest), DOTNET_NOLOGO="1", DOTNET_CLI_TELEMETRY_OPTOUT="1")
        os.environ.setdefault("NUGET_PACKAGES", str(out/"packages"))
        flag, fingerprint = CAPTURE["prepare"](repo, feed, dest)
        if flag != name.upper():
            raise ValueError(f"wrong sources for {name}")
        for variant in (("combined", "direct") if name == "combined" else ("coordinated",)):
            os.environ["YGZ_TRIAL_CONTROL"] = "direct" if variant == "direct" else ""
            result = PG["observe"](dest)
            result.update(mode=variant.upper(), revision=PG["PIN"], inputs=fingerprint)
            (out/f"{variant}.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf8")
            print(variant, len(result["rows"]), "scenarios", fingerprint, flush=True)

    apply(HERE.parent/"ygz-coupon-ticket/coupon-quantity.patch")
    apply(HERE.parent/"ygz-discount-ticket/coupon-discount.patch")
    build("combined")
    apply(HERE/"coupon-lifecycle.patch")
    subprocess.run([*git, "diff", "--check"], check=True)
    build("coordinated")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ygz", type=Path)
    parser.add_argument("--feed", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    out = args.out.resolve()
    if out.is_relative_to(HERE.parents[3]) or (args.ygz and out.is_relative_to(args.ygz.resolve())):
        parser.error("choose a fresh external directory")
    if bool(args.ygz) != bool(args.feed) or (args.feed and not args.feed.is_dir()):
        parser.error("use --ygz and --feed together with a local NuGet feed")
    out.mkdir(parents=True)
    captures = HERE/"evidence"
    if args.ygz:
        measure(args.ygz, args.feed.resolve(), out)
        captures = out
    subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", HERE/"verify.py",
                    "--captures", captures, "--out", out/"proof"], check=True, timeout=480)


if __name__ == "__main__":
    main()
