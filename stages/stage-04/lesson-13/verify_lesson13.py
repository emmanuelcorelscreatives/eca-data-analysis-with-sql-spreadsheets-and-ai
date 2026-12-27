#!/usr/bin/env python3
"""Verification script for Stage 4, Lesson 13: Schemas, Keys & Core Queries (PG19 + DuckDB)."""
import subprocess, sys
from pathlib import Path

LAB = Path(__file__).resolve().parent

def psql_val(sql: str) -> str:
    out = subprocess.check_output(["psql", "-d", "harbormart", "-t", "-A", "-c", sql], cwd=str(LAB), text=True).strip()
    return out

def duckdb_val(sql: str) -> str:
    out = subprocess.check_output(["duckdb", "-no-agent", "-csv", "-noheader", "-c", sql], cwd=str(LAB), text=True).strip()
    return out

# 1. Reload schema & check row counts + total revenue
subprocess.run(["psql", "-d", "harbormart", "-v", "ON_ERROR_STOP=1", "-f", "sql/01_setup_schema_keys.sql"], cwd=str(LAB), check=True, stdout=subprocess.DEVNULL)
prod_cnt = int(psql_val("SELECT COUNT(*) FROM lesson13.products;"))
ord_cnt  = int(psql_val("SELECT COUNT(*) FROM lesson13.orders;"))
tot_rev  = float(psql_val("SELECT ROUND(SUM(net_amount), 2) FROM lesson13.orders;"))
assert prod_cnt == 16, f"Expected 16 products, got {prod_cnt}"
assert ord_cnt == 246, f"Expected 246 orders, got {ord_cnt}"
assert abs(tot_rev - 45095.24) < 0.01, f"Expected $45,095.24, got {tot_rev}"

# 2. Verify Primary Key, Foreign Key, and CHECK constraints actively reject invalid writes
pk_res = subprocess.run(["psql", "-d", "harbormart", "-c", "INSERT INTO lesson13.orders VALUES ('HM-7001','2027-01-15','2027-01','West','Online','Office','SKU-308','ErgoMesh Task Chair',1,100,48,48,52);"], capture_output=True, text=True)
assert pk_res.returncode != 0 and "orders_pkey" in pk_res.stderr, "PK failed to reject duplicate order_id"
fk_res = subprocess.run(["psql", "-d", "harbormart", "-c", "INSERT INTO lesson13.orders VALUES ('HM-9999','2027-01-15','2027-01','West','Online','Office','SKU-FAKE','Ghost Item',1,100,48,48,52);"], capture_output=True, text=True)
assert fk_res.returncode != 0 and "orders_sku_id_fkey" in fk_res.stderr, "FK failed to reject orphan sku_id"
ck_res = subprocess.run(["psql", "-d", "harbormart", "-c", "INSERT INTO lesson13.orders VALUES ('HM-9998','2027-01-15','2027-01','West','Online','Office','SKU-308','ErgoMesh Task Chair',0,100,48,48,52);"], capture_output=True, text=True)
assert ck_res.returncode != 0 and "orders_units_check" in ck_res.stderr, "CHECK failed to reject units=0"

# 3. Verify OR/AND precedence trap vs fixed IN (...) query
trap_cnt, trap_rev = psql_val("SELECT COUNT(*), ROUND(SUM(net_amount), 2) FROM lesson13.orders WHERE region = 'West' OR region = 'North' AND net_amount >= 150;").split("|")
fix_cnt, fix_rev   = psql_val("SELECT COUNT(*), ROUND(SUM(net_amount), 2) FROM lesson13.orders WHERE region IN ('West', 'North') AND net_amount >= 150;").split("|")
assert int(trap_cnt) == 80 and abs(float(trap_rev) - 22730.95) < 0.01
assert int(fix_cnt) == 30 and abs(float(fix_rev) - 18269.35) < 0.01

# 4. Verify DuckDB 2.0.1 LTS parity ($0.00 variance + identical top-5 order_ids)
dk_cnt, dk_rev = duckdb_val("SELECT COUNT(*), ROUND(SUM(net_amount), 2) FROM read_csv_auto('raw/harbormart_orders_l13.csv', header=true) WHERE region IN ('West', 'North') AND net_amount >= 150;").split(",")
assert int(dk_cnt) == int(fix_cnt) and abs(float(dk_rev) - float(fix_rev)) < 0.005, f"DuckDB parity mismatch: {dk_cnt},{dk_rev}"

pg_top5 = psql_val("SELECT order_id FROM lesson13.orders WHERE region IN ('West', 'North') AND net_amount >= 150 ORDER BY net_amount DESC, order_id ASC LIMIT 5;").splitlines()
dk_top5 = duckdb_val("SELECT order_id FROM read_csv_auto('raw/harbormart_orders_l13.csv', header=true) WHERE region IN ('West', 'North') AND net_amount >= 150 ORDER BY net_amount DESC, order_id ASC LIMIT 5;").splitlines()
assert len(pg_top5) == 5 and pg_top5 == dk_top5, f"Top-5 order_id mismatch: PG={pg_top5} vs DuckDB={dk_top5}"

# 5. Verify Mini-Challenge solution
ch_cnt, ch_rev = psql_val("SELECT COUNT(*), ROUND(SUM(net_amount), 2) FROM lesson13.orders WHERE order_month = '2026-12' AND channel IN ('Online', 'B2B_Direct') AND net_amount >= 150;").split("|")
assert int(ch_cnt) == 14 and abs(float(ch_rev) - 8907.25) < 0.01

print("ALL LESSON 13 VERIFICATION CHECKS PASSED!")
print(f"  PG19 Schema: {prod_cnt} products, {ord_cnt} orders, ${tot_rev:,.2f} total")
print("  Constraints: PK (orders_pkey), FK (orders_sku_id_fkey), CHECK (orders_units_check) all enforced")
print(f"  OR/AND Trap: {trap_cnt} rows (${float(trap_rev):,.2f}) -> Fixed IN(): {fix_cnt} rows (${float(fix_rev):,.2f}) | Leaked: 50 rows ($4,461.60)")
print(f"  DuckDB Parity: {dk_cnt} rows (${float(dk_rev):,.2f}), variance $0.00, Top-5 identical: {pg_top5}")
print(f"  Mini-Challenge: {ch_cnt} rows (${float(ch_rev):,.2f})")