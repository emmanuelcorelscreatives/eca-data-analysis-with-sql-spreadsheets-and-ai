#!/usr/bin/env python3
"""Build a deterministic handover folder, manifest with SHA-256 checksums, and zip."""
import hashlib
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "outputs" / "handover_package"
ZIP = ROOT / "outputs" / "handover_package.zip"

FILES = [
    ("README.md", ROOT / "README.md"),
    ("environment.lock", ROOT / "environment.lock"),
    ("requirements.txt", ROOT / "requirements.txt"),
    ("metrics/metric_definitions.csv", ROOT / "metrics" / "metric_definitions.csv"),
    ("outputs/metric_results.csv", ROOT / "outputs" / "metric_results.csv"),
    ("outputs/metric_definition_sheet.csv", ROOT / "outputs" / "metric_definition_sheet.csv"),
    ("outputs/quality_checklist.csv", ROOT / "outputs" / "quality_checklist.csv"),
    ("scripts/refresh.sh", ROOT / "scripts" / "refresh.sh"),
]

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

if PKG.exists():
    shutil.rmtree(PKG)
PKG.mkdir(parents=True)

manifest_rows = ["path,sha256,bytes"]
for rel, src in FILES:
    dest = PKG / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dest)
    manifest_rows.append(f"{rel},{sha256(dest)},{dest.stat().st_size}")

manifest = PKG / "MANIFEST.csv"
manifest.write_text("\n".join(manifest_rows) + "\n")

if ZIP.exists():
    ZIP.unlink()

members = sorted(p for p in PKG.rglob("*") if p.is_file())
with zipfile.ZipFile(ZIP, "w") as zf:
    for path in members:
        rel = path.relative_to(PKG).as_posix()
        info = zipfile.ZipInfo(rel, date_time=(2027, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        zf.writestr(info, path.read_bytes())

print("Handover package")
print(manifest.read_text(), end="")
print(f"zip sha256 {sha256(ZIP)}")
print(f"zip bytes {ZIP.stat().st_size}")
