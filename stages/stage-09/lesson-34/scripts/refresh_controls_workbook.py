#!/usr/bin/env python3
"""Lesson 34: refresh the workbook from a clean SQL export and check every control total.

1. Read the clean export.
2. Replace the orders sheet.
3. Write the SQL-side control totals onto the controls sheet.
4. Recalculate with LibreOffice headless.
5. Read the calculated controls back and compare SQL side with workbook side.
6. Append the refresh log.
"""
import sys
from datetime import datetime, date
from pathlib import Path
from openpyxl import load_workbook

LAB = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LAB / "scripts"))
from recalc_libreoffice import recalc
from build_controls_workbook import HEADERS, load_export, add_controls_sheet, sql_controls_from_export


def as_date(v):
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    return v


def refresh(export_csv: Path, workbook: Path, label: str) -> bool:
    df = load_export(export_csv)
    sql = sql_controls_from_export(export_csv)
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
    add_controls_sheet(wb, sql)
    wb.save(workbook)

    recalced = recalc(workbook, LAB / "workbook" / "recalculated")
    calc = load_workbook(recalced, data_only=True)
    c = calc["controls"]
    print(f"Refresh '{label}' from {export_csv.name}: loaded {len(df)} rows")
    print("  control            sql_side        workbook_side   status")
    ok = True
    for r in range(4, 10):
        name, sql_v, wb_v, status = c.cell(r, 1).value, c.cell(r, 2).value, c.cell(r, 3).value, c.cell(r, 5).value
        if name in ("first_order_date", "last_order_date"):
            sql_s = str(as_date(sql_v))
            wb_s = str(as_date(wb_v))
        elif name == "net_revenue":
            sql_s = f"{float(sql_v):.2f}"
            wb_s = f"{float(wb_v):.2f}"
        else:
            sql_s = str(int(round(float(sql_v))))
            wb_s = str(int(round(float(wb_v)))) if wb_v is not None else "None"
        print(f"  {name:<18} {sql_s:<15} {wb_s:<15} {status}")
        if status != "PASS":
            ok = False
    overall = c["A12"].value
    print(f"  overall: {overall}")
    ok = ok and str(overall).startswith("PASS")

    log = wb["refresh_log"]
    summary = calc["summary"]
    log.append([label, export_csv.name, len(df), int(summary["B8"].value), round(float(summary["C8"].value), 2),
                sql["row_count"], sql["net_revenue"], "PASS" if ok else "FAIL"])
    wb.save(workbook)
    calc.save(LAB / "workbook" / f"harbormart_controls_calculated_{label}.xlsx")
    print("  CONTROL CHECK:", "PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    export = LAB / (sys.argv[1] if len(sys.argv) > 1 else "exports/harbormart_orders_clean_pg.csv")
    book = LAB / (sys.argv[2] if len(sys.argv) > 2 else "workbook/harbormart_controls.xlsx")
    label = sys.argv[3] if len(sys.argv) > 3 else "refresh"
    sys.exit(0 if refresh(export, book, label) else 1)
