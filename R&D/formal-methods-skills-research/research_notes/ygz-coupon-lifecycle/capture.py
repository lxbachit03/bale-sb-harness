"""Build only the YGZ service paths exercised by the synthetic checkout host."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
DISCOUNT = runpy.run_path(str(HERE.parent/"ygz-discount-ticket/capture.py"))
PG = DISCOUNT["PG"]
ORD = "Ordering/YGZ.Ordering."
TRIAL = "Services/Discount/YGZ.Discount.Infrastructure/Persistence/CouponClaims.cs"


def prepare(source, feed, out):
    git = ["git", "--no-optional-locks", "-c", f"safe.directory={source.as_posix()}", "-C", source]
    if subprocess.check_output(git+["rev-parse", "HEAD"], text=True).strip() != PG["PIN"]:
        raise ValueError("wrong YGZ base revision")
    out.mkdir(parents=True)
    inputs = {}
    for folder in (*DISCOUNT["FOLDERS"], ORD+"Application", ORD+"Domain", ORD+"Infrastructure/Persistence"):
        for path in (source/"Services"/folder).rglob("*"):
            rel = path.relative_to(source)
            if {"bin", "obj", "Migrations"}.intersection(rel.parts) or path.suffix not in {".cs", ".csproj", ".proto", ".resx"}:
                continue
            if "YGZ.Ordering.Infrastructure" in rel.parts and not (
                    "Configurations" in rel.parts or rel.name in ("OrderDbContext.cs", "GenericRepository.cs")):
                continue
            (out/rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, out/rel)
            inputs[rel.as_posix()] = DISCOUNT["fingerprint"](out/rel)
    for rel in ("Services/Basket/YGZ.Basket.Api/Contracts/CheckoutBasketRequest.cs",
                "Services/Basket/YGZ.Basket.Api/Mappings/CheckoutBasketMapping.cs"):
        (out/rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source/rel, out/rel)
        inputs[rel] = DISCOUNT["fingerprint"](out/rel)
    dest = out/"Observer"
    dest.mkdir()
    for name in ["Observe.cs", "Adapters.cs"]:
        shutil.copyfile(HERE/name, dest/name)
    # Include the original ordering context, configurations and repository. No email/host infrastructure.
    flag = "COORDINATED" if TRIAL in inputs else "COMBINED"
    (dest/"Observer.csproj").write_text(f"""<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFramework>net8.0</TargetFramework>
    <OutputType>Exe</OutputType>
    <UseAppHost>false</UseAppHost>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
    <DefineConstants>$(DefineConstants);{flag}</DefineConstants>
  </PropertyGroup>
  <ItemGroup>
    <FrameworkReference Include="Microsoft.AspNetCore.App" />
    <ProjectReference Include="../Services/Discount/YGZ.Discount.Grpc/YGZ.Discount.Grpc.csproj" Aliases="server" />
    <ProjectReference Include="../Services/Basket/YGZ.Basket.Application/YGZ.Basket.Application.csproj" Aliases="global,basket" />
    <ProjectReference Include="../Services/Ordering/YGZ.Ordering.Application/YGZ.Ordering.Application.csproj" Aliases="global,ordering" />
    <Compile Include="../Services/Basket/YGZ.Basket.Api/**/*.cs" />
    <Compile Include="../Services/Ordering/YGZ.Ordering.Infrastructure/Persistence/**/*.cs" />
  </ItemGroup>
</Project>""", encoding="utf8")
    (out/"NuGet.Config").write_text("<configuration><packageSources><clear/></packageSources></configuration>")
    (out/"inputs.json").write_text(json.dumps(inputs, sort_keys=True, indent=2)+"\n", encoding="utf8")
    with (out/"build.log").open("wb") as log:
        subprocess.run(["dotnet", "build", "-c", "Release", "--source", str(feed), "--disable-build-servers",
                        "-p:NuGetAudit=false", "-p:UseSharedCompilation=false", "--verbosity", "quiet"],
                       cwd=dest, stdout=log, stderr=subprocess.STDOUT, timeout=360, check=True)
    return flag, hashlib.sha256(json.dumps(inputs, sort_keys=True).encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--feed", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--direct", action="store_true", help="debit before each delivery without reconciliation")
    args = parser.parse_args()
    source, feed, out = args.source.resolve(), args.feed.resolve(), args.out.resolve()
    if not feed.is_dir() or out.exists() or out.is_relative_to(source) or out.is_relative_to(HERE.parents[3]):
        parser.error("supply an offline feed and a fresh external output directory")
    os.environ.update(DOTNET_CLI_HOME=str(out), DOTNET_NOLOGO="1", DOTNET_CLI_TELEMETRY_OPTOUT="1")
    os.environ.setdefault("NUGET_PACKAGES", str(out/"packages"))
    flag, fingerprint = prepare(source, feed, out)
    if args.direct and flag != "COMBINED":
        parser.error("run --direct only on the two-patch baseline")
    os.environ["YGZ_TRIAL_CONTROL"] = "direct" if args.direct else ""
    result = PG["observe"](out)
    if args.direct:
        flag = "DIRECT"
    result.update(revision=PG["PIN"], inputs=fingerprint, mode=flag)
    (out/"observed.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf8")
    print(flag, "PostgreSQL", result["postgres"], len(result["rows"]), "cases", fingerprint)


if __name__ == "__main__":
    main()
