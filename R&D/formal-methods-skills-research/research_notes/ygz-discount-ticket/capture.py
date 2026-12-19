"""Build the YGZ working sources and observe synthetic coupons in a disposable PostgreSQL."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
PG = runpy.run_path(str(HERE.parent/"ygz-coupon-ticket/observe.py"))
PILOT = runpy.run_path(str(HERE.parent/"ygz-coupons/capture.py"))
FOLDERS = ("Discount", "Basket/YGZ.Basket.Application", "Basket/YGZ.Basket.Domain",
           "BuildingBlocks/YGZ.BuildingBlocks.Shared", "BuildingBlocks/YGZ.BuildingBlocks.Messaging",
           "Catalog/YGZ.Catalog.Api/Protos")


def fingerprint(path):
    return hashlib.sha256(path.read_text(encoding="utf-8-sig").encode()).hexdigest()


def build(source, feed, out, control):
    revision = subprocess.check_output(["git", "--no-optional-locks", "-c",
        f"safe.directory={source.as_posix()}", "-C", source, "rev-parse", "HEAD"], text=True).strip()
    if revision != PILOT["PIN"]:
        raise ValueError("need a YGZ checkout based on b144931")
    out.mkdir(parents=True)
    files = []
    for folder in FOLDERS:
        for path in (source/"Services"/folder).rglob("*"):
            rel = path.relative_to(source)
            if {"bin", "obj"}.intersection(rel.parts) or path.suffix not in {".cs", ".csproj", ".proto", ".resx"}:
                continue
            (out/rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, out/rel)
            files.append(rel.as_posix())
    if control:
        PILOT["change_controls"](out, "wide")
    dest = out/"Observer"
    dest.mkdir()
    shutil.copyfile(HERE/"Observe.cs", dest/"Program.cs")
    (dest/"Observer.csproj").write_text("""<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFramework>net8.0</TargetFramework>
    <OutputType>Exe</OutputType>
    <UseAppHost>false</UseAppHost>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
  </PropertyGroup>
  <ItemGroup>
    <FrameworkReference Include="Microsoft.AspNetCore.App" />
    <ProjectReference Include="../Services/Discount/YGZ.Discount.Grpc/YGZ.Discount.Grpc.csproj" Aliases="server" />
    <ProjectReference Include="../Services/Basket/YGZ.Basket.Application/YGZ.Basket.Application.csproj" Aliases="global,basket" />
  </ItemGroup>
</Project>""", encoding="utf8")
    (out/"NuGet.Config").write_text("<configuration><packageSources><clear/></packageSources></configuration>")
    manifest = {p: fingerprint(out/p) for p in sorted(files)}
    (out/"inputs.json").write_text(json.dumps(manifest, indent=2), encoding="utf8")
    with (out/"build.log").open("wb") as log:
        subprocess.run(["dotnet", "build", "-c", "Release", "--source", str(feed),
                        "--disable-build-servers", "-p:NuGetAudit=false", "-p:UseSharedCompilation=false",
                        "--verbosity", "quiet"], cwd=dest, stdout=log, stderr=subprocess.STDOUT,
                       timeout=300, check=True)
    return hashlib.sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--feed", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--wide", action="store_true", help="apply the phase 8 inequality-only control in scratch")
    args = parser.parse_args()
    source, feed, out = args.source.resolve(), args.feed.resolve(), args.out.resolve()
    if not feed.is_dir() or out.exists() or out.is_relative_to(source) or out.is_relative_to(HERE.parents[3]):
        parser.error("use a local feed and a fresh output directory outside either checkout")
    os.environ.update(DOTNET_CLI_HOME=str(out), DOTNET_NOLOGO="1", DOTNET_CLI_TELEMETRY_OPTOUT="1")
    os.environ.setdefault("NUGET_PACKAGES", str(out/"packages"))
    inputs = build(source, feed, out, args.wide)
    result = PG["observe"](out)
    result.update(revision=PILOT["PIN"], inputs=inputs)
    (out/"observed.json").write_text(json.dumps(result)+"\n", encoding="utf8")
    print("PostgreSQL", result["postgres"], "scenarios", len(result["observations"]), "inputs", inputs)


if __name__ == "__main__":
    main()
