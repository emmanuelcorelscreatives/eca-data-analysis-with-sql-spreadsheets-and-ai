#!/usr/bin/env python3
"""Build the Lesson 40 refreshable dashboard workbook from exported view CSVs."""
import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

BASE = Path(__file__).resolve().parents[1]
OUT = BASE / "outputs"
DASH = BASE / "dashboard"
DASH.mkdir(exist_ok=True)

def read_csv(name):
    with (OUT / name).open(newline="") as f:
        return list(csv.DictReader(f))

kpi = read_csv("dashboard_kpi.csv")[0]
plans = read_csv("dashboard_plan.csv")
regions = read_csv("dashboard_region.csv")
statuses = read_csv("dashboard_status.csv")
months = read_csv("dashboard_monthly.csv")

wb = Workbook()
header_fill = PatternFill("solid", fgColor="0F2744")
header_font = Font(color="FFFFFF", bold=True, name="Calibri", size=12)
title_font = Font(bold=True, name="Calibri", size=18, color="0F2744")
thin = Border(
    left=Side(style="thin", color="D0D7E2"),
    right=Side(style="thin", color="D0D7E2"),
    top=Side(style="thin", color="D0D7E2"),
    bottom=Side(style="thin", color="D0D7E2"),
)

def write_table(ws, start_row, headers, rows, money_cols=()):
    for c, h in enumerate(headers, 1):
        cell = ws.cell(start_row, c, h)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")
    for r_i, row in enumerate(rows, start_row + 1):
        for c, value in enumerate(row, 1):
            cell = ws.cell(r_i, c, value)
            cell.border = thin
            if c in money_cols and isinstance(value, (int, float)):
                cell.number_format = '#,##0.00'
    return start_row + len(rows)

ws = wb.active
ws.title = "KPI"
ws["A1"] = "HarborMart Plus validated dashboard"
ws["A1"].font = title_font
ws["A2"] = "Source: Lesson 39 validated marts. Refresh with scripts/refresh.sh."
labels = [
    ("Valid subscriptions", int(kpi["valid_subscriptions"]), "0"),
    ("Active", int(kpi["active_subscriptions"]), "0"),
    ("Paused", int(kpi["paused_subscriptions"]), "0"),
    ("Cancelled", int(kpi["cancelled_subscriptions"]), "0"),
    ("Paid revenue", float(kpi["paid_revenue"]), "#,##0.00"),
    ("Monthly mart paid revenue", float(kpi["monthly_paid_revenue"]), "#,##0.00"),
    ("Subscription exceptions", int(kpi["subscription_exceptions"]), "0"),
    ("Invoice exceptions", int(kpi["invoice_exceptions"]), "0"),
]
ws["A4"] = "Metric"
ws["B4"] = "Value"
ws["A4"].fill = header_fill
ws["B4"].fill = header_fill
ws["A4"].font = header_font
ws["B4"].font = header_font
for i, (label, value, fmt) in enumerate(labels, 5):
    ws.cell(i, 1, label).border = thin
    cell = ws.cell(i, 2, value)
    cell.border = thin
    cell.number_format = fmt
ws.column_dimensions["A"].width = 34
ws.column_dimensions["B"].width = 20

def add_sheet(name, title, headers, rows, money_cols):
    ws = wb.create_sheet(name)
    ws["A1"] = title
    ws["A1"].font = title_font
    write_table(ws, 3, headers, rows, money_cols)
    for i, h in enumerate(headers, 1):
        ws.column_dimensions[get_column_letter(i)].width = max(16, len(h) + 4)
    return ws

plan_rows = [[r["plan_name"], int(r["subscriptions"]), float(r["paid_revenue"]), float(r["revenue_share_pct"])] for r in plans]
region_rows = [[r["region"], int(r["subscriptions"]), float(r["paid_revenue"]), float(r["revenue_share_pct"])] for r in regions]
status_rows = [[r["status"], int(r["subscriptions"]), float(r["subscription_share_pct"])] for r in statuses]
month_rows = [[r["invoice_month"], int(r["paid_invoices"]), int(r["failed_invoices"]), float(r["paid_revenue"])] for r in months]

wp = add_sheet("By plan", "Paid revenue by plan", ["Plan", "Subscriptions", "Paid revenue", "Revenue share %"], plan_rows, (3,))
chart = BarChart()
chart.type = "col"
chart.title = "Paid revenue by plan"
chart.y_axis.title = "Paid revenue"
chart.x_axis.title = "Plan"
data = Reference(wp, min_col=3, min_row=3, max_row=3 + len(plan_rows))
cats = Reference(wp, min_col=1, min_row=4, max_row=3 + len(plan_rows))
chart.add_data(data, titles_from_data=True)
chart.set_categories(cats)
chart.shape = 4
chart.legend = None
chart.y_axis.numFmt = '#,##0'
wp.add_chart(chart, "F3")

wr = add_sheet("By region", "Paid revenue by region", ["Region", "Subscriptions", "Paid revenue", "Revenue share %"], region_rows, (3,))
chart = BarChart()
chart.type = "col"
chart.title = "Paid revenue by region"
chart.y_axis.title = "Paid revenue"
chart.x_axis.title = "Region"
data = Reference(wr, min_col=3, min_row=3, max_row=3 + len(region_rows))
cats = Reference(wr, min_col=1, min_row=4, max_row=3 + len(region_rows))
chart.add_data(data, titles_from_data=True)
chart.set_categories(cats)
chart.legend = None
chart.y_axis.numFmt = '#,##0'
wr.add_chart(chart, "F3")

add_sheet("By status", "Subscriptions by status", ["Status", "Subscriptions", "Share %"], status_rows, ())

wm = add_sheet("Monthly", "Paid revenue by invoice month", ["Invoice month", "Paid invoices", "Failed invoices", "Paid revenue"], month_rows, (4,))
line = LineChart()
line.title = "Paid revenue by invoice month"
line.y_axis.title = "Paid revenue"
line.x_axis.title = "Invoice month"
line.style = 10
data = Reference(wm, min_col=4, min_row=3, max_row=3 + len(month_rows))
cats = Reference(wm, min_col=1, min_row=4, max_row=3 + len(month_rows))
line.add_data(data, titles_from_data=True)
line.set_categories(cats)
line.y_axis.numFmt = '#,##0'
wm.add_chart(line, "F3")

path = DASH / "harbormart_plus_dashboard.xlsx"
wb.save(path)
print(f"Wrote {path}")
print(f"KPI paid revenue: {kpi['paid_revenue']}")
print(f"Plans: {len(plans)}  Regions: {len(regions)}  Statuses: {len(statuses)}  Months: {len(months)}")
