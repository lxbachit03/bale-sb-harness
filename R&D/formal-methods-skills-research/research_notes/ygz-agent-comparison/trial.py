"""Public observer and submission receipts. No oracle is shipped to workers."""
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
SHARED = Path("Services/BuildingBlocks/YGZ.BuildingBlocks.Shared")
TARGET = SHARED / "Utils/CalculatePrice.cs"
PROJECT = """<Project Sdk="Microsoft.NET.Sdk">
<PropertyGroup>
  <OutputType>Exe</OutputType><TargetFramework>net8.0</TargetFramework>
  <ImplicitUsings>enable</ImplicitUsings><Nullable>enable</Nullable>
  <EnableDefaultCompileItems>false</EnableDefaultCompileItems>
</PropertyGroup>
<ItemGroup>
  <Compile Include="Observer.cs"/>
  <ProjectReference Include="Shared/YGZ.BuildingBlocks.Shared.csproj"/>
</ItemGroup>
</Project>
"""


def save(path, obj):
    path.write_text(json.dumps(obj, indent=2) + "\n", encoding="utf8", newline="\n")


def call(command, folder, data=None, seconds=120):
    env = dict(os.environ, DOTNET_CLI_HOME=str(folder / ".dotnet"),
               DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_NOLOGO="1",
               NUGET_PACKAGES=str(folder / "packages"))
    p = subprocess.run(command, input=data, text=True, encoding="utf8", errors="replace",
                       capture_output=True, cwd=folder, env=env, timeout=seconds)
    if p.returncode:
        raise RuntimeError((p.stdout + p.stderr)[-2800:])
    return p.stdout


def observe(root, folder, feed, cases):
    if not (folder / "Shared").exists():
        folder.mkdir(parents=True, exist_ok=True)
        shutil.copytree(root / SHARED, folder / "Shared")
        shutil.copyfile(ROOT / "Observer.cs", folder / "Observer.cs")
        (folder / "Observer.csproj").write_text(PROJECT, encoding="utf8")
        call(["dotnet", "restore", "Observer.csproj", "--source", feed, "-p:NuGetAudit=false",
              "--disable-build-servers"], folder)
    shutil.copyfile(root / TARGET, folder / "Shared/Utils/CalculatePrice.cs")
    call(["dotnet", "build", "Observer.csproj", "--no-restore", "-c", "Release", "-v:q",
          "--disable-build-servers", "-p:UseSharedCompilation=false"], folder)
    raw = call(["dotnet", "--roll-forward", "Major", "bin/Release/net8.0/Observer.dll"],
               folder, json.dumps(cases))
    rows = [json.loads(line) for line in raw.splitlines()]
    if len(cases) != len(rows):
        raise ValueError("Incomplete observation")
    return rows


def solve(tool_dir, path):
    outputs = {}
    for name, options in (("z3", ["-in", "-smt2"]),
                          ("cvc5", ["--lang=smt2", "--incremental", "--produce-models"])):
        exe = tool_dir / (name + (".exe" if os.name == "nt" else ""))
        outputs[name] = call([exe, *options], path.parent, path.read_text(encoding="utf-8-sig"), 30)
    return outputs


def main():
    config = json.loads((ROOT / "local.json").read_bytes())
    work = ROOT / "scratch"
    work.mkdir(exist_ok=True)
    stage = "final" if (work / "draft.json").exists() else "draft"
    data = (ROOT / TARGET).read_bytes()
    receipt = {"at": datetime.now(timezone.utc).isoformat(),
               "source": hashlib.sha256(data).hexdigest(), "stage": stage}
    action, *args = sys.argv[1:]
    if (work / "final.json").exists():
        raise SystemExit("Already submitted.")
    if action == "submit" and args == [stage]:
        (work / (stage + ".cs")).write_bytes(data)
        save(work / (stage + ".json"), receipt)
        print(receipt)
    elif action in {"probe", "solve"}:
        start = time.monotonic()
        path = ROOT / (args[0] if args else "public.json")
        if action == "probe":
            cases = json.loads(path.read_bytes())
            if len(cases) > 100:
                raise ValueError("100 cases per batch")
            result = observe(ROOT, work / "build", config["feed"], cases)
            receipt["cases"] = cases
        else:
            result = solve(Path(config["solvers"]), path)
            receipt["smt"] = path.read_text(encoding="utf-8-sig")
        receipt.update(result=result, seconds=round(time.monotonic() - start, 3))
        save(work / f"{action}-{stage}-{time.time_ns()}.json", receipt)
        print(json.dumps(result))
    else:
        raise SystemExit("probe [scratch/cases.json] | submit draft | submit final | solve scratch/model.smt2")


if __name__ == "__main__":
    main()
