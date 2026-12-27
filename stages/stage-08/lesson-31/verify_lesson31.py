#!/usr/bin/env python3
"""End-to-end verification suite for Data Analysis 2027 — Lesson 31 (PostgreSQL 19 + DuckDB 2.0 LTS)."""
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

run_step("1. Dual-Engine MRE Audit (PostgreSQL 19 + DuckDB 2.0 LTS + EXPLAIN)", [sys.executable, "scripts/run_dual_engine_audit.py"])

sol_sql = (LAB / "solution/challenge_solution.sql").read_text()
run_step("2. Challenge Solution on DuckDB 2.0 LTS", [
    "duckdb", "-no-agent", "-csv", "-noheader", "-c", sol_sql
])
run_step("3. Challenge Solution on PostgreSQL 19", [
    "psql", "-d", "postgres", "-v", "ON_ERROR_STOP=1", "-A", "-F", ",", "-t", "-c", sol_sql
])

# Assert exact cross-engine challenge parity
dk_out = subprocess.check_output(["duckdb", "-no-agent", "-csv", "-noheader", "-c", sol_sql], text=True).strip()
pg_out = subprocess.check_output(["psql", "-d", "postgres", "-v", "ON_ERROR_STOP=1", "-A", "-F", ",", "-t", "-c", sol_sql], text=True).strip()
assert dk_out == "3,600.00,2,33.33", f"DuckDB challenge mismatch: {dk_out}"
assert pg_out == "3,600.00,2,33.33", f"PG challenge mismatch: {pg_out}"

print("\nALL LESSON 31 CHECKS PASSED!")
