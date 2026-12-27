#!/usr/bin/env python3
import os, subprocess
from pathlib import Path

# 1. PostgreSQL 19 control total
pg = subprocess.check_output(
    ["psql", "-d", "harbormart", "-t", "-A", "-F", "|", "-c",
     "SELECT COUNT(*), ROUND(SUM(net_amount), 2), ROUND(SUM(gross_margin), 2) FROM lesson25.orders;"],
    text=True,
).strip().split("|")
assert pg == ["249", "45095.24", "25136.24"], f"PG19 control mismatch: {pg}"

# 2. DuckDB 2.0.1 LTS 3-format parity (CSV, JSON, Parquet)
dk = subprocess.check_output(
    ["duckdb", "-no-agent", "-csv", "-noheader", "-c", """
    SELECT 'CSV', COUNT(*), ROUND(SUM(net_amount),2), ROUND(SUM(gross_margin),2)
    FROM read_csv('raw/harbormart_orders_l25.csv', types={'net_amount':'DECIMAL(10,2)','gross_margin':'DECIMAL(10,2)'})
    UNION ALL
    SELECT 'JSON', COUNT(*), ROUND(SUM(CAST(net_amount AS DECIMAL(10,2))),2), ROUND(SUM(CAST(gross_margin AS DECIMAL(10,2))),2)
    FROM read_json('raw/harbormart_orders_l25.json')
    UNION ALL
    SELECT 'PARQUET', COUNT(*), ROUND(SUM(net_amount),2), ROUND(SUM(gross_margin),2)
    FROM read_parquet('raw/harbormart_orders_l25.parquet');
    """],
    text=True,
).strip().splitlines()
for line in dk:
    fmt, cnt, rev, gm = line.split(",")
    assert (cnt, rev, gm) == ("249", "45095.24", "25136.24"), f"Format {fmt} mismatch: {line}"

# 3. Challenge: expedited JSON orders = 63, $9,013.82 rev, $4,580.82 margin
ch = subprocess.check_output(
    ["duckdb", "-no-agent", "-csv", "-noheader", "-c",
     "SELECT COUNT(*), ROUND(SUM(CAST(net_amount AS DECIMAL(10,2))),2), ROUND(SUM(CAST(gross_margin AS DECIMAL(10,2))),2) FROM read_json('raw/harbormart_orders_l25.json') WHERE shipping_meta.expedited = true;"],
    text=True,
).strip().split(",")
assert ch == ["63", "9013.82", "4580.82"], f"Expedited JSON check failed: {ch}"

# 4. Benchmark: ensure 50k CSV & Parquet exist and Parquet is >20x smaller
subprocess.check_call(["duckdb", "-no-agent", "-c", ".read sql/03_parquet_columnar_benchmark.sql"], stdout=subprocess.DEVNULL)
csv_sz = Path("bench/harbormart_events_50k.csv").stat().st_size
pq_sz = Path("bench/harbormart_events_50k.parquet").stat().st_size
ratio = csv_sz / pq_sz
assert ratio > 20, f"Expected Parquet >20x smaller than CSV, got {ratio:.1f}x"

print("ALL LESSON 25 VERIFICATION CHECKS PASSED!")
print("  PG19 + DuckDB CSV/JSON/Parquet parity: 249 orders | $45,095.24 rev | $25,136.24 margin ($0.00 variance)")
print("  Nested JSON expedited orders: 63 orders | $9,013.82 rev | $4,580.82 margin")
print(f"  50k benchmark size: CSV={csv_sz/1e6:.2f} MB vs ZSTD Parquet={pq_sz/1e3:.1f} KB ({ratio:.1f}x smaller!)")
