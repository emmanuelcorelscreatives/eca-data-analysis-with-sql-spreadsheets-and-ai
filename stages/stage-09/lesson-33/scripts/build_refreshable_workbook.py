#!/usr/bin/env python3
"""Lesson 33: build a refreshable workbook whose formulas read the exported data.

Sheets
  orders   : the clean SQL export, loaded as typed values (dates as real dates, money as numbers)
  summary  : SUMIFS / COUNTIFS formulas by region, plus control totals and a refresh check
  refresh  : the refresh log (one row per refresh, written by refresh_workbook.py)

The formulas are ordinary spreadsheet formulas. LibreOffice headless recalculates them for real;
Excel recalculates the same formulas when the file is opened there.
"""
import sys
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

LAB = Path(__file__).resolve().parent.parent
REGIONS = ["East", "North", "South", "West"]
HEADERS = ["order_id", "order_date", "region", "channel", "category", "units_sold", "net_revenue", "gross_margin"]


def load_export(csv_path: Path) -> pd.DataFrame:
    df = pd.read_csv(csv_path, dtype={"order_id": str})
    if list(df.columns) != HEADERS:
        raise SystemExit(f"Header contract broken: {list(df.columns)} != {HEADERS}")
    df["order_date"] = pd.to_datetime(df["order_date"], format="%Y-%m-%d")
    return df


def build(csv_path: Path, out_path: Path, sql_orders: int, sql_revenue: float, label: str) -> None:
    df = load_export(csv_path)
    wb = Workbook()
    ws = wb.active
    ws.title = "orders"
    ws.append(HEADERS)
    for c in ws[1]:
        c.font = Font(bold=True)
    for row in df.itertuples(index=False):
        ws.append([row.order_id, row.order_date.date(), row.region, row.channel, row.category,
                   int(row.units_sold), float(row.net_revenue), float(row.gross_margin)])
    for r in range(2, ws.max_row + 1):
        ws.cell(r, 2).number_format = "yyyy-mm-dd"
        ws.cell(r, 7).number_format = "0.00"
        ws.cell(r, 8).number_format = "0.00"

    s = wb.create_sheet("summary")
    bold = Font(bold=True)
    s["A1"] = "HarborMart Refreshable Workbook - Lesson 33"
    s["A1"].font = Font(bold=True, size=13)
    s["A3"], s["B3"], s["C3"], s["D3"] = "region", "orders", "net_revenue", "gross_margin"
    for c in s[3]:
        c.font = bold
    for i, region in enumerate(REGIONS):
        r = 4 + i
        s.cell(r, 1, region)
        s.cell(r, 2, f'=COUNTIFS(orders!$C:$C,A{r})')
        s.cell(r, 3, f'=SUMIFS(orders!$G:$G,orders!$C:$C,A{r})')
        s.cell(r, 4, f'=SUMIFS(orders!$H:$H,orders!$C:$C,A{r})')
        s.cell(r, 3).number_format = "#,##0.00"
        s.cell(r, 4).number_format = "#,##0.00"
    s["A8"] = "TOTAL"
    s["A8"].font = bold
    s["B8"] = "=SUM(B4:B7)"
    s["C8"] = "=SUM(C4:C7)"
    s["D8"] = "=SUM(D4:D7)"
    s["C8"].number_format = "#,##0.00"
    s["D8"].number_format = "#,##0.00"

    s["A10"] = "Control totals exported by SQL"
    s["A10"].font = bold
    s["A11"], s["B11"] = "sql_orders", sql_orders
    s["A12"], s["B12"] = "sql_net_revenue", round(sql_revenue, 2)
    s["A13"], s["B13"] = "first_order_date", "=MIN(orders!B:B)"
    s["A14"], s["B14"] = "last_order_date", "=MAX(orders!B:B)"
    s["B13"].number_format = "yyyy-mm-dd"
    s["B14"].number_format = "yyyy-mm-dd"
    s["A16"] = "Refresh check"
    s["A16"].font = bold
    s["A17"] = '=IF(AND(B8=B11,ABS(C8-B12)<0.005),"PASS: workbook totals match SQL","FAIL: totals differ from SQL")'
    s["A17"].fill = PatternFill("solid", fgColor="FFF2CC")
    s.column_dimensions["A"].width = 30

    lg = wb.create_sheet("refresh_log")
    lg.append(["refresh", "source_export", "rows_loaded", "workbook_orders", "workbook_net_revenue",
               "sql_orders", "sql_net_revenue", "check"])
    for c in lg[1]:
        c.font = bold
    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out_path)
    print(f"Built {out_path.relative_to(LAB)}: {len(df)} order rows, summary formulas, refresh log")


if __name__ == "__main__":
    src = LAB / (sys.argv[1] if len(sys.argv) > 1 else "exports/harbormart_orders_clean_pg.csv")
    dst = LAB / (sys.argv[2] if len(sys.argv) > 2 else "workbook/harbormart_refreshable.xlsx")
    build(src, dst, int(sys.argv[3]) if len(sys.argv) > 3 else 180,
          float(sys.argv[4]) if len(sys.argv) > 4 else 59750.85,
          sys.argv[5] if len(sys.argv) > 5 else "initial_q1_2027")
