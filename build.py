"""Create the portable archive from this repository."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parent
out = root / "releases" / "csv-header-1.0.0.zip"
out.parent.mkdir(exist_ok=True)
with ZipFile(out, "w") as archive:
    for name in ["headercheck.py", "example.csv", "test_headercheck.py", "README.md", "LICENSE"]:
        info = ZipInfo(name)
        info.create_system = 3
        info.external_attr = 0o100644 << 16
        archive.writestr(info, (root / name).read_bytes(), compress_type=ZIP_DEFLATED)
print(out.name, out.stat().st_size, "bytes")
