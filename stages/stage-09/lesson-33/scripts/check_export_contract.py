#!/usr/bin/env python3
"""Lesson 33: check that an export obeys the clean export contract.

Contract
  - UTF-8 without BOM, comma delimiter, exactly one header row
  - stable headers in the fixed order below
  - ISO 8601 dates YYYY-MM-DD
  - money as plain decimals with exactly 2 decimals and no thousands separators
  - rows sorted by order_id, order_id unique
  - PostgreSQL and DuckDB exports byte-identical, and the Parquet file carries the same types and totals
"""
import csv, re, subprocess, sys
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
HEADERS = ["order_id", "order_date", "region", "channel", "category", "units_sold", "net_revenue", "gross_margin"]
ISO = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MONEY = re.compile(r"^-?\d+\.\d{2}$")


def check_csv(path: Path) -> list[str]:
    errs = []
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        errs.append("file starts with a UTF-8 BOM")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return [f"{path.name}: not valid UTF-8"]
    rows = list(csv.reader(text.splitlines()))
    if rows[0] != HEADERS:
        errs.append(f"headers {rows[0]} != contract {HEADERS}")
    ids = []
    for i, row in enumerate(rows[1:], start=2):
        if len(row) != len(HEADERS):
            errs.append(f"line {i}: {len(row)} fields"); continue
        ids.append(row[0])
        if not ISO.match(row[1]):
            errs.append(f"line {i}: order_date '{row[1]}' is not ISO 8601")
        if not row[5].isdigit():
            errs.append(f"line {i}: units_sold '{row[5]}' is not an integer")
        for col, val in ((6, row[6]), (7, row[7])):
            if not MONEY.match(val):
                errs.append(f"line {i}: {HEADERS[col]} '{val}' is not a plain 2-decimal number")
    if ids != sorted(ids):
        errs.append("rows are not sorted by order_id")
    if len(ids) != len(set(ids)):
        errs.append("duplicate order_id values")
    return errs


def main():
    targets = sys.argv[1:] or ["exports/harbormart_orders_clean_pg.csv", "exports/harbormart_orders_clean_duckdb.csv"]
    failed = False
    for t in targets:
        p = LAB / t
        errs = check_csv(p)
        n = sum(1 for _ in open(p)) - 1
        print(f"{t}: {n} data rows -> {'CONTRACT OK' if not errs else 'CONTRACT FAILED'}")
        for e in errs[:6]:
            print("   -", e)
        if len(errs) > 6:
            print(f"   - ... {len(errs) - 6} more")
        failed |= bool(errs)
    if not sys.argv[1:]:
        pg = (LAB / "exports/harbormart_orders_clean_pg.csv").read_bytes()
        dk = (LAB / "exports/harbormart_orders_clean_duckdb.csv").read_bytes()
        same = pg == dk
        print("PostgreSQL export == DuckDB export (byte-identical):", same)
        failed |= not same
        def dq(sql):
            out = subprocess.check_output(["duckdb", "-no-agent", "-csv", "-noheader", "-separator", "|", "-c", sql], cwd=LAB, text=True)
            return [line.split("|") for line in out.strip().splitlines()]
        types = dq("DESCRIBE SELECT * FROM 'exports/harbormart_orders_clean.parquet'")
        tmap = {r[0]: r[1] for r in types}
        print("Parquet column types:", ", ".join(f"{k} {v}" for k, v in tmap.items()))
        pq = [float(x) for x in dq("SELECT count(*), round(sum(net_revenue),2) FROM 'exports/harbormart_orders_clean.parquet'")[0]]
        cs = [float(x) for x in dq("SELECT count(*), round(sum(net_revenue),2) FROM 'exports/harbormart_orders_clean_duckdb.csv'")[0]]
        print(f"Parquet totals: orders={int(pq[0])} net_revenue={pq[1]:.2f} | CSV totals: orders={int(cs[0])} net_revenue={cs[1]:.2f}")
        ok = tmap.get("order_date") == "DATE" and str(tmap.get("net_revenue", "")).startswith("DECIMAL") and pq == cs
        print("Parquet typed and reconciled with CSV:", ok)
        failed |= not ok
    print("EXPORT CONTRACT:", "FAILED" if failed else "PASSED")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
