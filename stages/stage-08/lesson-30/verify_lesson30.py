#!/usr/bin/env python3
"""End-to-end verification suite for Data Analysis 2027 — Lesson 30."""
import subprocess, sys
from pathlib import Path

LAB = Path(__file__).resolve().parent

def run_step(label: str, cmd: list[str]):
    print(f"\n--- {label} ---")
    res = subprocess.run(cmd, cwd=str(LAB), text=True, capture_output=True)
    if res.stdout:
        print(res.stdout.strip())
    if res.returncode != 0:
        print(res.stderr.strip(), file=sys.stderr)
        raise SystemExit(f"FAILED: {label}")

run_step("1. Build & Recalculate Workbooks (LibreOffice Calc Headless)", [sys.executable, "scripts/build_audit_workbooks.py"])
run_step("2. Audit Broken vs Fixed Workbooks against Pandas =PY() Reference", [sys.executable, "scripts/audit_workbook_and_py.py"])
run_step("3. Verify Power Query M Audit Script Exists & Contains Safety Controls", [
    sys.executable, "-c",
    "t=open('powerquery/harbormart_get_data_audit.pq').read(); assert 'Text.Trim' in t and 'Currency.Type' in t and '#datetime(2027, 2, 1' in t; print('Power Query M audit controls verified.')"
])
run_step("4. Verify Challenge Solution", [sys.executable, "solution/challenge_solution.py"])

print("\nALL LESSON 30 CHECKS PASSED!")
