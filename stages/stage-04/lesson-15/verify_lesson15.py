#!/usr/bin/env python3
"""Verification script for Stage 4, Lesson 15: Business Categories with CASE, Safe Division (NULLIF/COALESCE) & Casting."""
import subprocess
from pathlib import Path

LAB = Path(__file__).resolve().parent

def psql_val(sql: str) -> str:
    return subprocess.check_output(["psql", "-d", "harbormart", "-t", "-A", "-c", sql], cwd=str(LAB), text=True).strip()

def duckdb_val(sql: str) -> str:
    return subprocess.check_output(["duckdb", "-no-agent", "-csv", "-noheader", "-c", sql], cwd=str(LAB), text=True).strip()

subprocess.run(["psql", "-d", "harbormart", "-v", "ON_ERROR_STOP=1", "-f", "sql/01_setup_case_cast_schema.sql"], cwd=str(LAB), check=True, stdout=subprocess.DEVNULL)
tot, paid, zero_cnt, null_reg, rev = psql_val(
    "SELECT COUNT(*), COUNT(*) FILTER (WHERE net_amount > 0), COUNT(*) FILTER (WHERE net_amount = 0), "
    "COUNT(*) FILTER (WHERE region IS NULL), ROUND(SUM(net_amount), 2) FROM lesson15.orders;"
).split("|")
assert int(tot) == 249 and int(paid) == 246 and int(zero_cnt) == 3 and int(null_reg) == 10 and abs(float(rev) - 45095.24) < 0.01

# Confirm raw division by zero fails
p_err = subprocess.run(
    ["psql", "-d", "harbormart", "-c", "SELECT gross_margin / net_amount FROM lesson15.orders WHERE net_amount = 0;"],
    cwd=str(LAB), capture_output=True, text=True
)
assert p_err.returncode != 0 and "division by zero" in p_err.stderr.lower()

# Confirm CASE tiers
tiers = {}
for line in psql_val(
    "SELECT CASE WHEN net_amount = 0 THEN 'Promo / Replacement' WHEN net_amount >= 500 THEN 'Enterprise' "
    "WHEN net_amount >= 150 THEN 'Mid-Market' ELSE 'Standard' END AS t, COUNT(*), ROUND(SUM(net_amount),2) "
    "FROM lesson15.orders GROUP BY 1;"
).splitlines():
    k, c, r = line.split("|")
    tiers[k] = (int(c), float(r))
assert tiers["Mid-Market"] == (75, 16678.60)
assert tiers["Standard"] == (166, 14929.64)
assert tiers["Enterprise"] == (5, 13487.00)
assert tiers["Promo / Replacement"] == (3, 0.00)

# Confirm NULLIF + COALESCE safe margin
safe_zero = psql_val("SELECT COUNT(*) FROM lesson15.orders WHERE net_amount = 0 AND COALESCE(ROUND(gross_margin / NULLIF(net_amount,0) * 100, 2), 0.00) = 0.00;")
assert int(safe_zero) == 3

# Confirm integer division trap vs ::NUMERIC cast
broken, exact = psql_val(
    "SELECT (COUNT(*) FILTER (WHERE net_amount >= 500) / COUNT(*)), "
    "ROUND(100.0 * (COUNT(*) FILTER (WHERE net_amount >= 500))::NUMERIC / COUNT(*)::NUMERIC, 2) FROM lesson15.orders;"
).split("|")
assert int(broken) == 0 and abs(float(exact) - 2.01) < 0.001

# Confirm DuckDB parity
duck_tiers = {}
for line in duckdb_val((LAB / "sql/03_duckdb_parity_check.sql").read_text()).splitlines():
    k, c, r = line.split(",")
    duck_tiers[k] = (int(c), float(r))
assert duck_tiers == tiers

# Confirm mini-challenge solution
bands = {}
for line in psql_val(
    "SELECT CASE WHEN net_amount = 0 THEN 'No Revenue' "
    "WHEN gross_margin / NULLIF(net_amount, 0) >= 0.60 THEN 'High Margin (>= 60%)' "
    "WHEN gross_margin / NULLIF(net_amount, 0) >= 0.40 THEN 'Healthy (40-59.99%)' "
    "ELSE 'Watch (< 40%)' END, COUNT(*), ROUND(SUM(net_amount), 2) FROM lesson15.orders GROUP BY 1;"
).splitlines():
    k, c, r = line.split("|")
    bands[k] = (int(c), float(r))
assert bands["High Margin (>= 60%)"] == (80, 24213.13)
assert bands["Healthy (40-59.99%)"] == (96, 14883.03)
assert bands["Watch (< 40%)"] == (70, 5999.08)
assert bands["No Revenue"] == (3, 0.00)

print("ALL LESSON 15 VERIFICATION CHECKS PASSED!")
print("  PG19 Schema: 249 orders (246 paid + 3 $0.00 replacements, 10 NULL regions), total $45,095.24")
print("  CASE Tiers: Mid-Market 75 ($16,678.60) | Standard 166 ($14,929.64) | Enterprise 5 ($13,487.00) | Promo/Repl 3 ($0.00)")
print("  Safe Division: raw / 0 -> ERROR: division by zero | NULLIF + COALESCE -> 0.00% on all 3 rows")
print("  Casting: integer 5/249 -> 0 | ::NUMERIC -> 2.01% | DuckDB parity variance $0.00")
print("  Mini-Challenge: High 80 ($24,213.13) | Healthy 96 ($14,883.03) | Watch 70 ($5,999.08) | No Rev 3 ($0.00)")
