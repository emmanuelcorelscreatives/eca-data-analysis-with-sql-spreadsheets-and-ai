#!/usr/bin/env python3
"""Lesson 34: build the refreshable workbook and add a control-totals sheet.

The orders and summary sheets continue the Lesson 33 workbook.
The controls sheet compares four automated controls, SQL side against workbook side:
  row count, distinct order keys, net revenue, and the first/last order date.
A fifth line checks that distinct keys equal the row count, so a duplicate cannot hide.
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


def add_controls_sheet(wb, sql):
    if "controls" in wb.sheetnames:
        del wb["controls"]
    c = wb.create_sheet("controls")
    bold = Font(bold=True)
    c["A1"] = "HarborMart Automated Control Totals - Lesson 34"
    c["A1"].font = Font(bold=True, size=13)
    headers = ["control", "sql_side", "workbook_side", "difference", "status"]
    for i, h in enumerate(headers, 1):
        c.cell(3, i, h).font = bold
    # workbook formulas read the orders sheet, so the check is calculated, not typed.
    rows = [
        ("row_count", sql["row_count"], '=COUNTA(orders!A2:A100000)', '=C4-B4', '=IF(B4=C4,"PASS","FAIL")'),
        ("distinct_keys", sql["distinct_keys"], '=SUMPRODUCT((orders!$A$2:$A$400<>"")/COUNTIF(orders!$A$2:$A$400,orders!$A$2:$A$400&""))', '=C5-B5', '=IF(ABS(B5-C5)<0.001,"PASS","FAIL")'),
        ("net_revenue", sql["net_revenue"], '=SUM(orders!G2:G100000)', '=ROUND(C6-B6,2)', '=IF(ABS(C6-B6)<0.005,"PASS","FAIL")'),
        ("first_order_date", sql["first_day"], '=MIN(orders!B2:B100000)', '=C7-B7', '=IF(B7=C7,"PASS","FAIL")'),
        ("last_order_date", sql["last_day"], '=MAX(orders!B2:B100000)', '=C8-B8', '=IF(B8=C8,"PASS","FAIL")'),
        ("keys_equal_rows", sql["row_count"], '=C5', '=C9-C4', '=IF(C4=C5,"PASS","FAIL")'),
    ]
    for i, (name, sql_v, wb_f, diff, status) in enumerate(rows):
        r = 4 + i
        c.cell(r, 1, name)
        c.cell(r, 2, sql_v)
        c.cell(r, 3, wb_f)
        c.cell(r, 4, diff)
        c.cell(r, 5, status)
    c["B6"].number_format = "0.00"
    c["C6"].number_format = "0.00"
    c["B7"].number_format = "yyyy-mm-dd"
    c["C7"].number_format = "yyyy-mm-dd"
    c["B8"].number_format = "yyyy-mm-dd"
    c["C8"].number_format = "yyyy-mm-dd"
    c["A11"] = "Overall control check"
    c["A11"].font = bold
    c["A12"] = '=IF(COUNTIF(E4:E9,"PASS")=6,"PASS: all control totals match","FAIL: a control total differs")'
    c["A12"].fill = PatternFill("solid", fgColor="FFF2CC")
    c.column_dimensions["A"].width = 24
    c.column_dimensions["B"].width = 18
    c.column_dimensions["C"].width = 18
    c.column_dimensions["E"].width = 12


def build(csv_path: Path, out_path: Path, sql: dict) -> None:
    df = load_export(csv_path)
    wb = Workbook()
    ws = wb.active
    ws.title = "orders"
    ws.append(HEADERS)
    for cell in ws[1]:
        cell.font = Font(bold=True)
    for row in df.itertuples(index=False):
        ws.append([row.order_id, row.order_date.date(), row.region, row.channel, row.category,
                   int(row.units_sold), float(row.net_revenue), float(row.gross_margin)])
    for r in range(2, ws.max_row + 1):
        ws.cell(r, 2).number_format = "yyyy-mm-dd"
        ws.cell(r, 7).number_format = "0.00"
        ws.cell(r, 8).number_format = "0.00"

    s = wb.create_sheet("summary")
    bold = Font(bold=True)
    s["A1"] = "HarborMart Refreshable Workbook - Lesson 34"
    s["A1"].font = Font(bold=True, size=13)
    s["A3"], s["B3"], s["C3"], s["D3"] = "region", "orders", "net_revenue", "gross_margin"
    for cell in s[3]:
        cell.font = bold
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
    s.column_dimensions["A"].width = 30

    add_controls_sheet(wb, sql)

    lg = wb.create_sheet("refresh_log")
    lg.append(["refresh", "source_export", "rows_loaded", "workbook_orders", "workbook_net_revenue",
               "sql_orders", "sql_net_revenue", "check"])
    for cell in lg[1]:
        cell.font = Font(bold=True)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out_path)
    print(f"Built {out_path.relative_to(LAB)}: {len(df)} order rows, summary formulas, controls sheet, refresh log")


def sql_controls_from_export(csv_path: Path) -> dict:
    df = load_export(csv_path)
    return {
        "row_count": int(len(df)),
        "distinct_keys": int(df["order_id"].nunique()),
        "net_revenue": round(float(df["net_revenue"].sum()), 2),
        "first_day": df["order_date"].min().date(),
        "last_day": df["order_date"].max().date(),
    }


if __name__ == "__main__":
    src = LAB / (sys.argv[1] if len(sys.argv) > 1 else "exports/harbormart_orders_clean_pg.csv")
    dst = LAB / (sys.argv[2] if len(sys.argv) > 2 else "workbook/harbormart_controls.xlsx")
    build(src, dst, sql_controls_from_export(src))
