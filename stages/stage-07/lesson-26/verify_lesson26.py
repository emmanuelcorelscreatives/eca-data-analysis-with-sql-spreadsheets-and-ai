#!/usr/bin/env python3
import subprocess
from pathlib import Path

# 1. Run PG19 setup + DuckDB attach/export + bidirectional pipeline
subprocess.check_call(["psql", "-d", "harbormart", "-f", "sql/01_setup_pg19_bridge_schema.sql"], stdout=subprocess.DEVNULL)
subprocess.check_call(["duckdb", "-no-agent", "-c", ".read sql/02_duckdb_pg_attach_bridge.sql"], stdout=subprocess.DEVNULL)
subprocess.check_call(["duckdb", "-no-agent", "-c", ".read sql/03_copy_pipeline_and_parity.sql"], stdout=subprocess.DEVNULL)

# 2. Verify PG19 mart table written by DuckDB matches control totals ($0.00 variance)
pg_mart = subprocess.check_output(
    ["psql", "-d", "harbormart", "-t", "-A", "-F", "|", "-c",
     "SELECT SUM(orders), ROUND(SUM(net_rev), 2), ROUND(SUM(gross_margin), 2) FROM lesson26.channel_region_mart;"],
    text=True,
).strip().split("|")
assert pg_mart == ["249", "45095.24", "25136.24"], f"PG19 mart mismatch: {pg_mart}"

# 3. Verify Parquet snapshot preserves all 10 NULL-region orders ($796.73)
null_chk = subprocess.check_output(
    ["duckdb", "-no-agent", "-csv", "-noheader", "-c",
     "SELECT COUNT(*), COUNT(*) FILTER (WHERE region IS NULL), ROUND(SUM(net_amount) FILTER (WHERE region IS NULL), 2) FROM read_parquet('exports/orders_from_pg.parquet');"],
    text=True,
).strip().split(",")
assert null_chk == ["249", "10", "796.73"], f"Parquet NULL preservation check failed: {null_chk}"

# 4. Verify Parquet mart matches PG19 mart with $0.00 variance
pq_mart = subprocess.check_output(
    ["duckdb", "-no-agent", "-csv", "-noheader", "-c",
     "SELECT SUM(orders), ROUND(SUM(net_rev), 2), ROUND(SUM(gross_margin), 2) FROM read_parquet('exports/channel_region_mart.parquet');"],
    text=True,
).strip().split(",")
assert pq_mart == ["249", "45095.24", "25136.24"], f"Parquet mart mismatch: {pq_mart}"

# 5. Verify challenge solution runs cleanly
ch = subprocess.check_output(
    ["duckdb", "-no-agent", "-csv", "-noheader", "-c", ".read solution/challenge_solution.sql"],
    text=True,
).strip().splitlines()
assert len(ch) == 5 and ch[0].split(",")[-3:] == ["249", "10", "45095.24"], f"Challenge mismatch: {ch}"

print("ALL LESSON 26 VERIFICATION CHECKS PASSED!")
print("  Live PG19 ATTACH (host=/var/run/postgresql): 249 orders | $45,095.24 rev | $25,136.24 margin")
print("  Parquet NULL preservation: 10 NULL-region orders ($796.73) preserved intact")
print("  Bidirectional DuckDB -> PG19 channel_region_mart + Parquet parity: $0.00 rev & margin variance")
