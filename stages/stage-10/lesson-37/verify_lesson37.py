#!/usr/bin/env python3
"""Re-run Lesson 37 from a clean reset and check real PostgreSQL 19 plan nodes and row counts.
Timings are printed by EXPLAIN but are not asserted, because they vary between runs."""
import subprocess
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parent
DB = "harbormart_l37"
failures = []

def run(cmd):
    res = subprocess.run(cmd, shell=True, cwd=LAB, text=True, capture_output=True)
    if res.returncode != 0:
        print(res.stdout)
        print(res.stderr)
        raise SystemExit(f"command failed: {cmd}")
    return res.stdout + res.stderr

def check(name, text, needle):
    ok = needle in text
    print(("PASS" if ok else "FAIL"), name, "|", needle)
    if not ok:
        failures.append(name)

def main():
    version = run("psql -d postgres -Atc 'show server_version;'").strip()
    print("PostgreSQL server_version:", version)
    if not version.startswith("19"):
        failures.append("server version")
        print("FAIL expected PostgreSQL 19, got", version)

    run("bash scripts/reset_lab.sh")
    counts = run(f"psql -d {DB} -Atc \"SELECT count(*) FROM orders; SELECT count(*) FROM customers;\"")
    check("orders rows", counts, "800000")
    check("customers rows", counts, "20000")

    seq = run(f"psql -d {DB} -f sql/01_seq_scan_baseline_postgres.sql")
    check("baseline seq scan", seq, "Seq Scan on orders")
    check("baseline actual returned rows", seq, "rows=4000.00")
    check("baseline removed by filter", seq, "Rows Removed by Filter: 796000")

    idx = run(f"psql -d {DB} -f sql/02_index_scan_postgres.sql")
    check("index scan", idx, "Index Scan using orders_status_idx")

    bmp = run(f"psql -d {DB} -f sql/03_bitmap_heap_scan_postgres.sql")
    check("bitmap heap scan", bmp, "Bitmap Heap Scan on orders")
    check("bitmap index scan", bmp, "Bitmap Index Scan on orders_region_idx")
    check("bitmap east rows", bmp, "rows=200000.00")

    only = run(f"psql -d {DB} -f sql/04_index_only_scan_postgres.sql")
    check("index only scan", only, "Index Only Scan using orders_status_cover_idx")
    check("heap fetches zero", only, "Heap Fetches: 0")

    joins = run(f"psql -d {DB} -f sql/05_joins_postgres.sql")
    check("hash join", joins, "Hash Join")
    check("hash aggregate", joins, "HashAggregate")
    check("nested loop", joins, "Nested Loop")
    check("nested loop loops", joins, "loops=21")
    check("merge join", joins, "Merge Join")
    check("sort", joins, "Sort Method:")

    comp = run(f"psql -d {DB} -f sql/06_composite_column_order_postgres.sql")
    check("composite region leading", comp, "Index Only Scan using orders_region_date_idx")
    check("composite date leading", comp, "Index Only Scan using orders_date_region_idx")

    part = run(f"psql -d {DB} -f sql/07_partial_index_postgres.sql")
    check("partial index", part, "orders_returned_partial_idx")
    check("partial index size", part, "104 kB")

    stale = run(f"psql -d {DB} -f sql/08_stale_statistics_postgres.sql")
    import re
    blocks = stale.split("===")
    stale_i = next(i for i, b in enumerate(blocks) if "stale statistics" in b)
    after_i = next(i for i, b in enumerate(blocks) if "after ANALYZE" in b)
    stale_block = blocks[stale_i + 1]
    after_block = blocks[after_i + 1]
    def est_actual(block):
        m = re.search(r"\(cost=[^)]* rows=(\d+) width=\d+\) \(actual time=[^)]* rows=([0-9.]+)", block)
        return int(m.group(1)), float(m.group(2))
    se, sa = est_actual(stale_block)
    ae, aa = est_actual(after_block)
    print("stale estimate/actual", se, sa, "after analyze", ae, aa)
    if sa == 44000 and se < 10000:
        print("PASS stale statistics underestimate")
    else:
        print("FAIL stale statistics underestimate")
        failures.append("stale statistics")
    if aa == 44000 and abs(ae - aa) / aa < 0.15:
        print("PASS ANALYZE estimate close to actual")
    else:
        print("FAIL ANALYZE estimate close to actual")
        failures.append("analyze estimate")

    weak = run(f"psql -d {DB} -f sql/09_when_index_does_not_help_postgres.sql")
    check("low selectivity seq scan", weak, "Seq Scan on orders")
    check("function filter", weak, "Filter: (lower(region) = 'east'::text)")
    check("sargable index cond", weak, "Index Cond: (region = 'East'::text)")

    writes = run(f"psql -d {DB} -f sql/10_write_cost_postgres.sql")
    check("write timing shown", writes, "Time:")
    check("indexed table larger", writes, "indexed")

    challenge = run(f"psql -d {DB} -f solution/challenge_solution.sql")
    check("challenge solution", challenge, "CHALLENGE PASSED")

    if failures:
        print("FAILED:", ", ".join(failures))
        sys.exit(1)
    print("ALL LESSON 37 CHECKS PASSED")

if __name__ == "__main__":
    main()
