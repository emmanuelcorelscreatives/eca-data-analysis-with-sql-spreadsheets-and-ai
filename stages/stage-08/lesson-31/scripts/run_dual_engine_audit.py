#!/usr/bin/env python3
"""Run Lesson 31 Minimal Reproducible Examples live on BOTH PostgreSQL 19 and DuckDB 2.0 LTS."""
import subprocess, sys
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
SQL_DIR = LAB / "sql"

def run_pg(sql_text: str) -> str:
    # Run via postgres superuser (peer auth on local socket) or direct psql
    for cmd in [
        ["psql", "-d", "postgres", "-v", "ON_ERROR_STOP=1", "-A", "-F", "|", "-t", "-c", sql_text],
        ["sudo", "-u", "postgres", "psql", "-d", "postgres", "-v", "ON_ERROR_STOP=1", "-A", "-F", "|", "-t", "-c", sql_text],
    ]:
        res = subprocess.run(cmd, text=True, capture_output=True)
        if res.returncode == 0:
            return res.stdout.strip()
    raise RuntimeError(f"PostgreSQL execution failed: {res.stderr}")

def run_duckdb(sql_text: str) -> str:
    res = subprocess.run(
        ["duckdb", "-no-agent", "-csv", "-noheader", "-c", sql_text],
        text=True, capture_output=True
    )
    if res.returncode != 0:
        raise RuntimeError(f"DuckDB execution failed: {res.stderr}")
    return res.stdout.strip().replace(",", "|")

print("=== LESSON 31 DUAL-ENGINE SQL AUDIT (PostgreSQL 19 vs DuckDB 2.0 LTS) ===")

# 1) MRE 1: Join Fan-Out
s1 = (SQL_DIR / "01_mre_join_fanout_and_grain.sql").read_text()
pg1, dk1 = run_pg(s1), run_duckdb(s1)
print("\n[MRE 1] Join Fan-Out & Grain Pre-Aggregation:")
print("  PostgreSQL 19 ->", pg1.replace("\n", "  ||  "))
print("  DuckDB 2.0    ->", dk1.replace("\n", "  ||  "))
assert "AI_BROKEN_FANOUT|5|750.00|450.00" in pg1 and "AUDITED_PREAGG|3|450.00|450.00" in pg1
assert "AI_BROKEN_FANOUT|5|750.00|450.00" in dk1 and "AUDITED_PREAGG|3|450.00|450.00" in dk1

# 2) MRE 2: NULL in NOT IN + Dialect Integer Division Trap (3 / 4)
s2 = (SQL_DIR / "02_mre_null_not_in_and_int_div.sql").read_text()
pg2, dk2 = run_pg(s2), run_duckdb(s2)
pg_div = run_pg("SELECT 3 / 4 AS raw_div, ROUND(CAST(3 AS NUMERIC) / NULLIF(4, 0), 4) AS safe_div;")
dk_div = run_duckdb("SELECT 3 / 4 AS raw_div, CAST(ROUND(CAST(3 AS DECIMAL(10,4)) / NULLIF(4, 0), 4) AS DECIMAL(10,4)) AS safe_div;")
print("\n[MRE 2] NULL in NOT IN (3-Valued Logic) & Dialect Integer Division (3 / 4):")
print("  PostgreSQL 19 NOT IN ->", pg2.replace("\n", "  ||  "))
print("  DuckDB 2.0    NOT IN ->", dk2.replace("\n", "  ||  "))
print("  Dialect Trap (3 / 4) -> PostgreSQL:", pg_div, " | DuckDB:", dk_div)
assert "AI_BROKEN_NOT_IN|0" in pg2 and "AUDITED_NOT_EXISTS|3" in pg2
assert "AI_BROKEN_NOT_IN|0" in dk2 and "AUDITED_NOT_EXISTS|3" in dk2
assert pg_div.startswith("0|0.7500"), f"Expected PG integer division 0, got {pg_div}"
assert dk_div.startswith("0.75|0.7500"), f"Expected DuckDB float division 0.75, got {dk_div}"

# 3) MRE 3: Window Frame Defaults (RANGE vs ROWS)
s3 = (SQL_DIR / "03_mre_window_frame_and_timezone.sql").read_text()
pg3, dk3 = run_pg(s3), run_duckdb(s3)
print("\n[MRE 3] Window Frame Defaults (RANGE vs ROWS on tied 2027-01-02):")
print("  PostgreSQL 19 ->", pg3.replace("\n", "  ||  "))
print("  DuckDB 2.0    ->", dk3.replace("\n", "  ||  "))
assert "2|2027-01-02|50.00|200.00|150.00" in pg3 and "2|2027-01-02|50.00|200.00|150.00" in dk3

# 4) MRE 4: Timezone DATE_TRUNC + Safe Division
s4 = (SQL_DIR / "04_mre_timezone_and_ratio.sql").read_text()
pg4, dk4 = run_pg(s4), run_duckdb(s4)
print("\n[MRE 4] Timezone DATE_TRUNC ('2027-02-01 01:30+00' UTC vs America/Chicago):")
print("  PostgreSQL 19 ->", pg4)
print("  DuckDB 2.0    ->", dk4)
assert pg4 == "ORD-901|2027-02-01|2027-01-31|0.7500" or pg4 == "ORD-901|2027-02-01|2027-01-01|0.7500"
assert "ORD-901|2027-02-01|2027-01-01|0.7500" in pg4 and "ORD-901|2027-02-01|2027-01-01|0.7500" in dk4

# 5) Live EXPLAIN on MRE 1 in PostgreSQL 19
exp_pg = run_pg("EXPLAIN (COSTS OFF) " + s1)
print("\n[EXPLAIN] PostgreSQL 19 Plan Snippet (showing Join before Aggregate):")
for line in exp_pg.splitlines()[:10]:
    print(" ", line)
assert "Join" in exp_pg or "Aggregate" in exp_pg

print("\nDUAL-ENGINE AUDIT PASSED: Every MRE & fix verified on BOTH PostgreSQL 19 and DuckDB 2.0 LTS!")
