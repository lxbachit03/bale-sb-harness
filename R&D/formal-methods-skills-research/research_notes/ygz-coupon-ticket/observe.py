"""Observe one pinned YGZ ticket with real PostgreSQL in a fresh disposable database."""
import argparse
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import subprocess
import time

HERE = Path(__file__).resolve().parent
POSTGRES = "postgres@sha256:74e110c41804365e3915fcc09d5e7a1eff50161aaa94d5da0e58e0cd75ae509c"
PIN = "b144931bfda55938676845ccfbb282b18b298a9c"


def docker(*args, env=None, check=True):
    return subprocess.run(["docker", *args], env=env, capture_output=True, text=True,
                          timeout=60, check=check).stdout.strip()


def observe(out):
    password = secrets.token_hex(32)
    cid = docker("run", "--rm", "--detach", "--pull=never",
                 "--tmpfs", "/var/lib/postgresql/data:rw",
                 "--publish", "127.0.0.1::5432",
                 "-e", "POSTGRES_DB=coupon_lab", "-e", "POSTGRES_PASSWORD",
                 POSTGRES, env={**os.environ, "POSTGRES_PASSWORD": password})
    if not re.fullmatch("[0-9a-f]{64}", cid):
        raise ValueError("unknown container identity")
    try:
        binding = docker("port", cid, "5432/tcp")
        if not re.fullmatch(r"127\.0\.0\.1:\d+", binding):
            raise ValueError("expected a local-only database")
        for _ in range(45):
            if "accepting connections" in docker("exec", cid, "pg_isready", "-h", "127.0.0.1",
                                                  "-U", "postgres", "-d", "coupon_lab", check=False):
                break
            time.sleep(0.4)
        else:
            raise TimeoutError("database did not start")
        proc = subprocess.run(["dotnet", "--roll-forward", "Major",
                               "bin/Release/net8.0/Observer.dll", binding.split(":")[-1]],
                              cwd=out/"Observer", capture_output=True, input=password+"\n",
                              text=True, timeout=150)
        if proc.returncode:
            raise RuntimeError(proc.stderr.replace(password, "<redacted>")[:2500])
        return json.loads(proc.stdout)
    finally:
        docker("rm", "-f", cid)


def build(source, feed, out, mode):
    revision = subprocess.check_output(["git", "--no-optional-locks", "-c",
        f"safe.directory={source.as_posix()}", "-C", source, "rev-parse", "HEAD"], text=True).strip()
    if revision != PIN:
        raise ValueError("wrong YGZ revision")
    out.mkdir(parents=True)
    for folder in ("Discount", "BuildingBlocks/YGZ.BuildingBlocks.Shared",
                   "BuildingBlocks/YGZ.BuildingBlocks.Messaging", "Catalog/YGZ.Catalog.Api/Protos"):
        for path in (source/"Services"/folder).rglob("*"):
            rel = path.relative_to(source)
            if {"bin", "obj"}.intersection(rel.parts) or path.suffix not in {".cs", ".csproj", ".proto", ".resx"}:
                continue
            (out/rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, out/rel)
    if mode == "naive":
        path = out/"Services/Discount/YGZ.Discount.Domain/Coupon/Coupon.cs"
        text = path.read_text(encoding="utf-8-sig")
        text = text.replace("required int AvailableQuantity { get; init; }",
                            "int AvailableQuantity { get; private set; }")
        end = 'throw new InvalidOperationException("Coupon out of stock");\n        }'
        if text.count(end) != 1:
            raise ValueError("review the negative control")
        path.write_text(text.replace(end, end + "\n        AvailableQuantity--;"), encoding="utf8")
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
    <ProjectReference Include="../Services/Discount/YGZ.Discount.Grpc/YGZ.Discount.Grpc.csproj" />
  </ItemGroup>
</Project>""")
    (out/"NuGet.Config").write_text("<configuration><packageSources><clear/></packageSources></configuration>")
    with (out/"build.log").open("wb") as log:
        subprocess.run(["dotnet", "build", "-c", "Release", "--source", str(feed),
                        "--disable-build-servers", "-p:NuGetAudit=false",
                        "-p:UseSharedCompilation=false", "--verbosity", "quiet"],
                       cwd=dest, stdout=log, stderr=subprocess.STDOUT, timeout=240, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--feed", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--mode", choices=["actual", "naive"], default="actual")
    args = parser.parse_args()
    root, feed, out = args.source.resolve(), args.feed.resolve(), args.out.resolve()
    if not feed.is_dir() or out.exists() or out.is_relative_to(root) or out.is_relative_to(HERE.parents[3]):
        parser.error("use a local feed and a fresh external output directory")
    os.environ.update(DOTNET_CLI_HOME=str(out), DOTNET_NOLOGO="1", DOTNET_CLI_TELEMETRY_OPTOUT="1")
    os.environ.setdefault("NUGET_PACKAGES", str(out/"packages"))
    build(root, feed, out, args.mode)
    data = observe(out)
    (out/"observed.json").write_text(json.dumps(data, indent=2)+"\n", encoding="utf8")
    print("PostgreSQL", data["postgres"], "scenarios", len(data["observations"]))


if __name__ == "__main__":
    main()
