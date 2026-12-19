"""Build the local recovery pilot with a cached NuGet feed and an isolated PostgreSQL."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
PREV = HERE.parent/"ygz-coupon-lifecycle"
LIFE = runpy.run_path(str(PREV/"capture.py"))
PG = LIFE["PG"]
PARENT = HERE.parents[3]
PATCHES = [HERE.parent/"ygz-coupon-ticket/coupon-quantity.patch",
           HERE.parent/"ygz-discount-ticket/coupon-discount.patch",
           PREV/"coupon-lifecycle.patch", HERE/"checkout-recovery.patch"]


def checkout(source, out):
    root = out/"YGZ"
    git = ["git", "--no-optional-locks", "-c", "core.longpaths=true", "-c", "core.commitGraph=false",
           "-c", f"safe.directory={source.as_posix()}", "-c", f"safe.directory={source.as_posix()}/.git"]
    subprocess.run([*git, "clone", "--quiet", "--no-hardlinks", "--no-checkout", "--", source, root],
                   check=True, timeout=180)
    git.extend(["-C", root])
    subprocess.run([*git, "checkout", "--quiet", "--detach", PG["PIN"]], check=True)
    for patch in PATCHES:
        subprocess.run([*git, "apply", "--check", patch], check=True)
        subprocess.run([*git, "apply", patch], check=True)
    subprocess.run([*git, "diff", "--check"], check=True)
    return root


def prepare(source, out):
    inputs = {}
    for folder in (*LIFE["DISCOUNT"]["FOLDERS"], "Basket/YGZ.Basket.Infrastructure",
                   "Basket/YGZ.Basket.Api/Contracts", "Basket/YGZ.Basket.Api/Mappings",
                   "Basket/YGZ.Basket.Api/Controllers", "Ordering/YGZ.Ordering.Application",
                   "Ordering/YGZ.Ordering.Domain", "Ordering/YGZ.Ordering.Infrastructure/Persistence"):
        for path in (source/"Services"/folder).rglob("*"):
            rel = path.relative_to(source)
            if {"bin", "obj", "Migrations"}.intersection(rel.parts) or path.suffix not in {".cs", ".csproj", ".proto", ".resx"}:
                continue
            if "YGZ.Ordering.Infrastructure" in rel.parts and not (
                    "Configurations" in rel.parts or rel.name in ("OrderDbContext.cs", "GenericRepository.cs")):
                continue
            if "YGZ.Basket.Api" in rel.parts and (path.name.endswith("Example.cs") or
                   "Controllers" in rel.parts and path.name not in {"BasketController.cs", "ApiController.cs"}
                   or "Mappings" in rel.parts and path.name != "CheckoutBasketMapping.cs"):
                continue
            (out/rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, out/rel)
            inputs[rel.as_posix()] = LIFE["DISCOUNT"]["fingerprint"](out/rel)
    dest = out/"Observer"
    dest.mkdir(exist_ok=True)
    for f in HERE.glob("*.cs"):
        shutil.copyfile(f, dest/f.name)
        inputs["Observer/"+f.name] = LIFE["DISCOUNT"]["fingerprint"](f)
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
    <ProjectReference Include="../Services/Basket/YGZ.Basket.Infrastructure/YGZ.Basket.Infrastructure.csproj" />
    <ProjectReference Include="../Services/Ordering/YGZ.Ordering.Application/YGZ.Ordering.Application.csproj" Aliases="global,ordering" />
    <Compile Include="../Services/Basket/YGZ.Basket.Api/**/*.cs" />
    <Compile Include="../Services/Ordering/YGZ.Ordering.Infrastructure/Persistence/**/*.cs" />
  </ItemGroup>
</Project>""", encoding="utf8")
    (out/"NuGet.Config").write_text("<configuration><packageSources><clear/></packageSources></configuration>")
    (out/"inputs.json").write_text(json.dumps(inputs, sort_keys=True, indent=2)+"\n", encoding="utf8")
    return hashlib.sha256(json.dumps(inputs, sort_keys=True).encode()).hexdigest()


def build(out, feeds):
    os.environ.update(DOTNET_CLI_HOME=str(out), DOTNET_NOLOGO="1", DOTNET_CLI_TELEMETRY_OPTOUT="1",
                      NUGET_PACKAGES=str(out/"packages"))
    with (out/"build.log").open("wb") as log:
        subprocess.run(["dotnet", "build", "-c", "Release", *[v for f in feeds for v in ["--source", str(f)]],
                        "--disable-build-servers", "-p:NuGetAudit=false", "-p:UseSharedCompilation=false",
                        "--verbosity", "quiet"], cwd=out/"Observer", stdout=log, stderr=subprocess.STDOUT,
                       timeout=420, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ygz", type=Path, required=True)
    parser.add_argument("--feed", type=Path, action="append", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    out = args.out.resolve()
    source = args.ygz.resolve(strict=True)
    feeds = [f.resolve(strict=True) for f in args.feed]
    if not source.is_dir() or not all(f.is_dir() for f in feeds) or out.is_relative_to(source) or out.is_relative_to(PARENT):
        parser.error("use a local clone, local feeds and a fresh external output directory")
    out.mkdir(parents=True)
    inputs = prepare(checkout(source, out), out)
    build(out, feeds)
    result = PG["observe"](out)
    result.update(revision=PG["PIN"], inputs=inputs)
    (out/"observed.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf8")
    print(result["postgres"], len(result["cases"]), "scenarios", inputs)


if __name__ == "__main__":
    main()
