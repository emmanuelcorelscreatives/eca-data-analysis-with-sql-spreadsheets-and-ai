#!/usr/bin/env python3
"""Lesson 33: refresh the workbook from the latest clean SQL export and check totals.

Steps (the same steps the written runbook lists):
  1. Read the clean export produced by PostgreSQL / DuckDB.
  2. Replace the rows on the 'orders' sheet, keeping the header row and column order.
  3. Update the SQL control totals on the 'summary' sheet.
  4. Recalculate with LibreOffice headless.
  5. Read the calculated summary back and compare it with the SQL control totals.
  6. Append one row to the refresh log with PASS or FAIL.
"""
import sys
from pathlib import Path
import pandas as pd
from openpyxl import load_workbook

LAB = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LAB / "scripts"))
from recalc_libreoffice import recalc
from build_refreshable_workbook import HEADERS


def sql_control_totals():
    import subprocess
    out = subprocess.check_output(
        ["duckdb", "-no-agent", "-csv", "-noheader", "-separator", "|", "-c",
         "SELECT count(*), round(sum(net_revenue), 2) FROM 'exports/harbormart_orders_clean_duckdb.csv'"],
        cwd=LAB, text=True).strip()
    n, rev = out.split("|")
    return int(n), float(rev)


def refresh(export_csv: Path, workbook: Path, label: str) -> bool:
    df = pd.read_csv(export_csv, dtype={"order_id": str})
    if list(df.columns) != HEADERS:
        raise SystemExit(f"Header contract broken: {list(df.columns)}")
    df["order_date"] = pd.to_datetime(df["order_date"], format="%Y-%m-%d")
    sql_orders, sql_revenue = sql_control_totals()

    wb = load_workbook(workbook)
    ws = wb["orders"]
    ws.delete_rows(2, ws.max_row)
    for row in df.itertuples(index=False):
        ws.append([row.order_id, row.order_date.date(), row.region, row.channel, row.category,
                   int(row.units_sold), float(row.net_revenue), float(row.gross_margin)])
    for r in range(2, ws.max_row + 1):
        ws.cell(r, 2).number_format = "yyyy-mm-dd"
        ws.cell(r, 7).number_format = "0.00"
        ws.cell(r, 8).number_format = "0.00"
    wb["summary"]["B11"] = sql_orders
    wb["summary"]["B12"] = round(sql_revenue, 2)
    wb.save(workbook)

    recalced = recalc(workbook, LAB / "workbook" / "recalculated")
    calc = load_workbook(recalced, data_only=True)
    s = calc["summary"]
    wb_orders, wb_revenue, check = s["B8"].value, s["C8"].value, s["A17"].value
    ok = (int(wb_orders) == sql_orders) and abs(float(wb_revenue) - sql_revenue) < 0.005 and str(check).startswith("PASS")

    # Keep the formulas (not cached values) in the delivered workbook, and log the refresh.
    log = wb["refresh_log"]
    log.append([label, export_csv.name, len(df), int(wb_orders), round(float(wb_revenue), 2),
                sql_orders, round(sql_revenue, 2), "PASS" if ok else "FAIL"])
    wb.save(workbook)
    calc.save(LAB / "workbook" / f"harbormart_refreshable_calculated_{label}.xlsx")

    print(f"Refresh '{label}' from {export_csv.name}: loaded {len(df)} rows")
    print(f"  workbook totals (LibreOffice recalculated): orders={int(wb_orders)}  net_revenue={float(wb_revenue):.2f}")
    print(f"  SQL control totals                        : orders={sql_orders}  net_revenue={sql_revenue:.2f}")
    print(f"  summary!A17 formula says                  : {check}")
    print(f"  date range in workbook                    : {s['B13'].value:%Y-%m-%d} .. {s['B14'].value:%Y-%m-%d}")
    print("  REFRESH CHECK:", "PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    export = LAB / (sys.argv[1] if len(sys.argv) > 1 else "exports/harbormart_orders_clean_pg.csv")
    book = LAB / (sys.argv[2] if len(sys.argv) > 2 else "workbook/harbormart_refreshable.xlsx")
    label = sys.argv[3] if len(sys.argv) > 3 else "refresh"
    sys.exit(0 if refresh(export, book, label) else 1)
