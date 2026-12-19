"""Collect application observations in a fresh directory using an offline NuGet feed."""
import argparse
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import tarfile

HERE = Path(__file__).resolve().parent
YGZ = HERE.parents[3]/"mock-sources/YGZ-Microservices-Multitenancy"
PIN = "b144931bfda55938676845ccfbb282b18b298a9c"


def sources():
    folders = ["BuildingBlocks/YGZ.BuildingBlocks.Shared", "BuildingBlocks/YGZ.BuildingBlocks.Messaging",
               "Discount", "Basket/YGZ.Basket.Domain", "Basket/YGZ.Basket.Application",
               "Catalog/YGZ.Catalog.Api/Protos"]
    git = ["git", "--no-optional-locks", "-c", f"safe.directory={YGZ.as_posix()}", "-C", str(YGZ)]
    if subprocess.check_output(git + ["rev-parse", "HEAD"]).decode().strip() != PIN:
        raise ValueError(f"expected YGZ at {PIN}")
    archive = subprocess.check_output(git + ["archive", "--format=tar", PIN, "--",
                                              *["Services/" + f for f in folders]])
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        return {f.name: tar.extractfile(f).read() for f in tar
                if f.isfile() and f.name.endswith((".cs", ".csproj", ".proto", ".resx"))}


def capture(kind, mode, files, out, feed):
    name = "quantity" if kind == "Quantity" else mode
    tree = out / ("src-" + name)
    tree.mkdir()
    for rel, data in files.items():
        path = tree/rel
        if not path.resolve().is_relative_to(tree):
            raise ValueError(rel)
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_bytes(data)
    if mode != "original":
        change_controls(tree, mode)
    dest = tree / "Observer"
    dest.mkdir()
    shutil.copyfile(HERE/(kind + ".cs"), dest/"Program.cs")
    refs = ['Discount/YGZ.Discount.Application'] if kind == "Quantity" else [
        'Discount/YGZ.Discount.Grpc', 'Basket/YGZ.Basket.Application']
    links = []
    for ref in refs:
        alias = {"YGZ.Discount.Grpc": "server", "YGZ.Basket.Application": "global,basket"}.get(Path(ref).name)
        aliases = f' Aliases="{alias}"' if alias else ""
        links.append(f'<ProjectReference Include="../Services/{ref}/{Path(ref).name}.csproj"{aliases} />')
    (dest/"Observer.csproj").write_text(f"""<Project Sdk="Microsoft.NET.Sdk">
    <PropertyGroup>
        <OutputType>Exe</OutputType>
        <TargetFramework>net8.0</TargetFramework>
        <ImplicitUsings>enable</ImplicitUsings>
        <Nullable>enable</Nullable>
        <UseAppHost>false</UseAppHost>
    </PropertyGroup>
    <ItemGroup>
        <FrameworkReference Include="Microsoft.AspNetCore.App" />
        {''.join(links)}
    </ItemGroup>
</Project>""", encoding="utf8")
    with (out/(name + ".build.log")).open("wb") as log:
        subprocess.run(["dotnet", "build", "-c", "Release", "--source", str(feed), "--disable-build-servers",
                        "-p:NuGetAudit=false", "-p:UseSharedCompilation=false", "--verbosity", "quiet"],
                       cwd=dest, stdout=log, stderr=subprocess.STDOUT, check=True, timeout=300)
    response = subprocess.check_output(["dotnet", "--roll-forward", "Major", "bin/Release/net8.0/Observer.dll"],
                                       cwd=dest, timeout=60)
    json.loads(response)
    (out/(name + ".json")).write_bytes(response)
    print(f"Captured {name}", flush=True)


def change_controls(tree, mode):
    # The caller passes a fresh scratch copy. Never edit the pinned clone.
    if mode not in ("wide", "named", "boundary", "typed"):
        raise ValueError(mode)
    basket = tree/"Services/Basket/YGZ.Basket.Application/ShoppingCarts"
    old = "discountType == EDiscountType.PERCENTAGE && discountValue > 0 && discountValue < 1"
    new = old.replace("< 1", "<= 1")
    if mode != "wide":
        new = new.replace("discountType == EDiscountType.PERCENTAGE", "discountType?.Name == EDiscountType.PERCENTAGE.Name")
    if mode == "boundary":
        new = f'({old}) || (discountType?.Name == EDiscountType.PERCENTAGE.Name && discountValue == 1m)'
    count = 0
    for path in basket.rglob("*Handler.cs"):
        lines = path.read_text(encoding="utf-8-sig").splitlines(keepends=True)
        changed = [line.replace(old, new) if line.lstrip().startswith("if (") else line for line in lines]
        if lines != changed:
            count += sum(a != b for a, b in zip(lines, changed))
            path.write_text("".join(changed), encoding="utf-8")
    if count != 7:
        raise ValueError(f"expected seven active sites, got {count}")
    if mode == "typed":
        shared = tree/"Services/BuildingBlocks/YGZ.BuildingBlocks.Shared/Utils"
        path = tree/"Services/Discount/YGZ.Discount.Grpc/GrpcServices/DiscountService.cs"
        text = path.read_text(encoding="utf-8-sig")
        path.write_text(text.replace('"FIXED" => EDiscountTypeGrpc.DiscountTypeFixed',
                                     '"FIXED" or "FIXED_AMOUNT" => EDiscountTypeGrpc.DiscountTypeFixed'), encoding="utf8")
        path = shared/"ConvertGrpcEnumToNormalEnum.cs"
        text = path.read_text(encoding="utf-8-sig")
        path.write_text(text.replace("DiscountGrpcEnumConstants.DISCOUNT_TYPE_FIXED_AMOUNT_GRPC_ENUM =>",
                                     'DiscountGrpcEnumConstants.DISCOUNT_TYPE_FIXED_AMOUNT_GRPC_ENUM or "DiscountTypeFixed" =>'), encoding="utf8")
        path = shared/"CalculatePrice.cs"
        prefix, suffix = path.read_text(encoding="utf-8-sig").split("public static EfficientCart CalculateEfficientCart(")
        for kind in ("PERCENTAGE", "FIXED_AMOUNT"):
            suffix = suffix.replace(f"discountTypeEnum.Equals(EDiscountType.{kind})", f"discountTypeEnum.Name == EDiscountType.{kind}.Name")
        path.write_text(prefix + "public static EfficientCart CalculateEfficientCart(" + suffix, encoding="utf8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--feed", required=True, type=Path, help="local folder of cached NuGet packages")
    args = parser.parse_args()
    out, feed = args.out.resolve(), args.feed.resolve(strict=True)
    if not feed.is_dir() or out.is_relative_to(HERE.parents[3]):
        parser.error("use a local feed and a new output directory outside the repository")
    files = sources()
    out.mkdir(parents=True)
    os.environ.update(DOTNET_CLI_HOME=str(out), NUGET_PACKAGES=str(out/"packages"),
                      DOTNET_NOLOGO="1", DOTNET_CLI_TELEMETRY_OPTOUT="1")
    (out/"NuGet.Config").write_text("<configuration><packageSources><clear/></packageSources></configuration>")
    capture("Quantity", "original", files, out, feed)
    for mode in ("original", "wide", "named", "boundary", "typed"):
        capture("Discount", mode, files, out, feed)


if __name__ == "__main__":
    main()
