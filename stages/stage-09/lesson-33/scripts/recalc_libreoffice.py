#!/usr/bin/env python3
"""Recalculate a workbook for real with LibreOffice headless and return the recalculated path.

LibreOffice writes freshly calculated formula results into the converted copy, so openpyxl can
read them back with data_only=True. Nothing here imitates Excel: it is a real spreadsheet engine.
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path


def recalc(xlsx: Path, out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    profile = tempfile.mkdtemp(prefix="l33_lo_profile_")
    try:
        subprocess.run([
            "soffice", f"-env:UserInstallation=file://{profile}", "--headless", "--calc",
            "--convert-to", "xlsx:Calc Office Open XML", "--outdir", str(out_dir), str(xlsx),
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    finally:
        shutil.rmtree(profile, ignore_errors=True)
    return out_dir / xlsx.name


if __name__ == "__main__":
    src = Path(sys.argv[1])
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else src.parent / "recalculated"
    print(recalc(src, dst))
