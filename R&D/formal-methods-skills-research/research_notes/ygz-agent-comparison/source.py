"""Materialize the same YGZ source slice without touching the checkout."""
import hashlib
import io
from pathlib import Path
import subprocess
import tarfile

PIN = "b144931bfda55938676845ccfbb282b18b298a9c"
SHARED = Path("Services/BuildingBlocks/YGZ.BuildingBlocks.Shared")
TARGET = SHARED / "Utils/CalculatePrice.cs"
DISCOUNT = Path(__file__).resolve().parent.parent / "ygz-discount-ticket/coupon-discount.patch"
PATHS = [SHARED, "Services/Basket/YGZ.Basket.Application",
         "Services/Discount/YGZ.Discount.Grpc",
         "Services/Ordering/YGZ.Ordering.Infrastructure/Persistence/Configurations"]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def apply(root, patch):
    cmd = ["git", "-c", "core.autocrlf=false", "apply", "--whitespace=error"]
    for args in (["--check"], []):
        subprocess.run([*cmd, *args, patch.resolve()], cwd=root, check=True)


def extract(ygz, root):
    root.mkdir(parents=True, exist_ok=False)
    cmd = ["git", "--no-optional-locks", "-c", "core.commitGraph=false",
           "-c", "safe.directory=" + ygz.resolve().as_posix(), "-C", ygz,
           "archive", "--format=tar", PIN, *PATHS]
    with tarfile.open(fileobj=io.BytesIO(subprocess.check_output(cmd))) as archive:
        for entry in archive:
            path = root / entry.name
            if entry.isfile() and path.suffix in {".cs", ".csproj", ".proto", ".resx"}:
                if not path.resolve().is_relative_to(root.resolve()):
                    raise ValueError(entry.name)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(archive.extractfile(entry).read().replace(b"\r\n", b"\n"))
    apply(root, DISCOUNT)
