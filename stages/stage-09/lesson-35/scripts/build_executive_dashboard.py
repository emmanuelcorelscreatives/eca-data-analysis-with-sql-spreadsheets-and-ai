#!/usr/bin/env python3
"""Build the Lesson 35 executive dashboard workbook from the SQL-fed exports."""
import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.chart.series import SeriesLabel
from openpyxl.worksheet.datavalidation import DataValidation

LAB = Path(__file__).resolve().parents[1]
EXPORTS = LAB / "exports"
OUT = LAB / "workbook" / "harbormart_executive_dashboard.xlsx"

NAVY = "0B1F3A"
GOLD = "C5922C"
TEAL = "0F6E6B"
WHITE = "FFFFFF"
LIGHT = "F4F7FB"
RED = "9B2C2C"

thin = Border(
    left=Side(style="thin", color="D0D7E2"),
    right=Side(style="thin", color="D0D7E2"),
    top=Side(style="thin", color="D0D7E2"),
    bottom=Side(style="thin", color="D0D7E2"),
)

def read_csv(name):
    with open(EXPORTS / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def header_row(ws, row, values, fill=NAVY):
    for col, val in enumerate(values, 1):
        cell = ws.cell(row, col, val)
        cell.font = Font(bold=True, color=WHITE, name="Calibri", size=11)
        cell.fill = PatternFill("solid", fgColor=fill)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

def main():
    orders = read_csv("orders_for_dashboard.csv")
    monthly = read_csv("monthly_metrics.csv")
    regions = read_csv("region_april_may.csv")

    wb = Workbook()

    # orders sheet: the SQL-fed detail. Control totals are formulas over this sheet.
    ws_o = wb.active
    ws_o.title = "orders"
    cols = ["order_id", "order_date", "region", "channel", "category", "units_sold", "net_revenue", "gross_margin"]
    header_row(ws_o, 1, cols)
    for i, r in enumerate(orders, 2):
        ws_o.cell(i, 1, r["order_id"])
        ws_o.cell(i, 2, r["order_date"])
        ws_o.cell(i, 3, r["region"])
        ws_o.cell(i, 4, r["channel"])
        ws_o.cell(i, 5, r["category"])
        ws_o.cell(i, 6, int(r["units_sold"]))
        ws_o.cell(i, 7, float(r["net_revenue"]))
        ws_o.cell(i, 8, float(r["gross_margin"]))
        ws_o.cell(i, 7).number_format = '#,##0.00'
    last = 1 + len(orders)

    # monthly SQL table
    ws_m = wb.create_sheet("monthly")
    header_row(ws_m, 1, ["month", "orders", "net_revenue", "avg_order_value"], TEAL)
    for i, r in enumerate(monthly, 2):
        ws_m.cell(i, 1, r["month"])
        ws_m.cell(i, 2, int(r["orders"]))
        ws_m.cell(i, 3, float(r["net_revenue"])).number_format = '#,##0.00'
        # workbook-side average, so the KPI is a formula rather than a pasted SQL number
        ws_m.cell(i, 4, f"=C{i}/B{i}").number_format = '#,##0.00'
    m_last = 1 + len(monthly)

    # region comparison
    ws_r = wb.create_sheet("region_compare")
    header_row(ws_r, 1, ["region", "april_orders", "april_revenue", "may_orders", "may_revenue", "revenue_change"], TEAL)
    for i, r in enumerate(regions, 2):
        ws_r.cell(i, 1, r["region"])
        ws_r.cell(i, 2, int(r["april_orders"]))
        ws_r.cell(i, 3, float(r["april_revenue"])).number_format = '#,##0.00'
        ws_r.cell(i, 4, int(r["may_orders"]))
        ws_r.cell(i, 5, float(r["may_revenue"])).number_format = '#,##0.00'
        ws_r.cell(i, 6, f"=E{i}-C{i}").number_format = '#,##0.00'
    r_last = 1 + len(regions)

    # dashboard
    ws = wb.create_sheet("dashboard", 0)
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 1
    ws.merge_cells("A1:L1")
    ws["A1"] = "HarborMart executive dashboard: why is May net revenue lower than April?"
    ws["A1"].font = Font(bold=True, color=WHITE, size=20, name="Calibri")
    ws["A1"].fill = PatternFill("solid", fgColor=NAVY)
    ws["A1"].alignment = Alignment(vertical="center", indent=1)
    ws.row_dimensions[1].height = 32

    ws.merge_cells("A2:L2")
    ws["A2"] = "Decision metrics only: monthly net revenue, order count, average order value, and the April-to-May change by region. Source: Lesson 34 controlled export."
    ws["A2"].font = Font(italic=True, color="334155", size=11)
    ws.row_dimensions[2].height = 20

    labels = [
        (3, "A", "Control rows", f"=COUNTA(orders!A2:A{last})"),
        (3, "C", "Control net revenue", f"=SUM(orders!G2:G{last})"),
        (3, "E", "April net revenue", '=SUMIF(monthly!A:A,"2027-04",monthly!C:C)'),
        (3, "G", "May net revenue", '=SUMIF(monthly!A:A,"2027-05",monthly!C:C)'),
        (3, "I", "May minus April", "=G4-E4"),
        (3, "K", "Monthly revenue ties to control", f'=IF(ABS(SUM(monthly!C2:C{m_last})-C4)<0.01,"PASS","FAIL")'),
    ]
    # place label on row 3 and value on row 4, two columns each
    pairs = [
        ("A", "B", "Control rows", f"=COUNTA(orders!A2:A{last})", "0"),
        ("C", "D", "Control net revenue", f"=SUM(orders!G2:G{last})", '#,##0.00'),
        ("E", "F", "April net revenue", '=SUMIF(monthly!A:A,"2027-04",monthly!C:C)', '#,##0.00'),
        ("G", "H", "May net revenue", '=SUMIF(monthly!A:A,"2027-05",monthly!C:C)', '#,##0.00'),
        ("I", "J", "May minus April", "=G4-E4", '#,##0.00'),
        ("K", "L", "Ties to control", f'=IF(ABS(SUM(monthly!C2:C{m_last})-C4)<0.01,"PASS","FAIL")', "@"),
    ]
    for a, b, label, formula, fmt in pairs:
        ws.merge_cells(f"{a}3:{b}3")
        ws[f"{a}3"] = label
        ws[f"{a}3"].font = Font(bold=True, color=WHITE, size=10)
        ws[f"{a}3"].fill = PatternFill("solid", fgColor=TEAL)
        ws[f"{a}3"].alignment = Alignment(horizontal="center")
        ws.merge_cells(f"{a}4:{b}4")
        ws[f"{a}4"] = formula
        ws[f"{a}4"].font = Font(bold=True, size=16, color=NAVY)
        ws[f"{a}4"].alignment = Alignment(horizontal="center")
        ws[f"{a}4"].number_format = fmt
        ws[f"{a}4"].fill = PatternFill("solid", fgColor=LIGHT)

    pairs2 = [
        ("A", "B", "April orders", '=SUMIF(monthly!A:A,"2027-04",monthly!B:B)', "0"),
        ("C", "D", "May orders", '=SUMIF(monthly!A:A,"2027-05",monthly!B:B)', "0"),
        ("E", "F", "April avg order", "=E4/A6", '#,##0.00'),
        ("G", "H", "May avg order", "=G4/C6", '#,##0.00'),
        ("I", "J", "East change", '=SUMIF(region_compare!A:A,"East",region_compare!F:F)', '#,##0.00'),
        ("K", "L", "Region changes sum", f"=SUM(region_compare!F2:F{r_last})", '#,##0.00'),
    ]
    for a, b, label, formula, fmt in pairs2:
        ws.merge_cells(f"{a}5:{b}5")
        ws[f"{a}5"] = label
        ws[f"{a}5"].font = Font(bold=True, color=WHITE, size=10)
        ws[f"{a}5"].fill = PatternFill("solid", fgColor="1E3A5F")
        ws[f"{a}5"].alignment = Alignment(horizontal="center")
        ws.merge_cells(f"{a}6:{b}6")
        ws[f"{a}6"] = formula
        ws[f"{a}6"].font = Font(bold=True, size=16, color=NAVY)
        ws[f"{a}6"].alignment = Alignment(horizontal="center")
        ws[f"{a}6"].number_format = fmt
        ws[f"{a}6"].fill = PatternFill("solid", fgColor=LIGHT)

    ws.merge_cells("A8:F8")
    ws["A8"] = "Line chart: net revenue by month. A line fits a trend over time."
    ws["A8"].font = Font(bold=True, color=NAVY, size=12)
    ws.merge_cells("G8:L8")
    ws["G8"] = "Column chart: April vs May by region. Columns fit a comparison."
    ws["G8"].font = Font(bold=True, color=NAVY, size=12)

    line = LineChart()
    line.title = "Net revenue by month"
    line.style = 10
    line.y_axis.title = "Net revenue"
    line.x_axis.title = "Month"
    line.height = 8
    line.width = 15
    data = Reference(ws_m, min_col=3, min_row=1, max_row=m_last)
    cats = Reference(ws_m, min_col=1, min_row=2, max_row=m_last)
    line.add_data(data, titles_from_data=True)
    line.set_categories(cats)
    line.shape = 4
    ws.add_chart(line, "A9")

    bar = BarChart()
    bar.type = "col"
    bar.grouping = "clustered"
    bar.title = "April vs May net revenue by region"
    bar.y_axis.title = "Net revenue"
    bar.x_axis.title = "Region"
    bar.height = 8
    bar.width = 15
    data = Reference(ws_r, min_col=3, max_col=3, min_row=1, max_row=r_last)
    data2 = Reference(ws_r, min_col=5, max_col=5, min_row=1, max_row=r_last)
    cats = Reference(ws_r, min_col=1, min_row=2, max_row=r_last)
    bar.add_data(data, titles_from_data=True)
    bar.add_data(data2, titles_from_data=True)
    bar.set_categories(cats)
    ws.add_chart(bar, "G9")

    ws.merge_cells("A25:L25")
    ws["A25"] = "May revenue fell 3,830.04 while average order value rose. Orders fell from 27 to 18. East fell 4,500.96; North rose 1,450.68."
    ws["A25"].font = Font(size=11, color="1F2937")
    ws["A25"].alignment = Alignment(wrap_text=True, vertical="center")
    ws.row_dimensions[25].height = 32

    for col in range(1, 13):
        ws.column_dimensions[get_column_letter(col)].width = 14

    # evidence sheet
    ws_e = wb.create_sheet("evidence")
    header_row(ws_e, 1, ["claim_id", "claim", "dashboard_value", "source_rows", "source_query", "evidence_check"], NAVY)
    evidence = [
        ("CONTROL", "Checked table row count and net revenue", "=dashboard!A4", 225, "sql/01_control_totals_postgres.sql", '=IF(AND(C2=225,dashboard!C4=90340.27),"TIED","CHECK")'),
        ("APRIL", "April net revenue from 27 orders", "=dashboard!E4", 27, "sql/02_monthly_decision_metrics_postgres.sql", '=IF(AND(C3=17209.73,D3=27),"TIED","CHECK")'),
        ("MAY", "May net revenue from 18 orders", "=dashboard!G4", 18, "sql/02_monthly_decision_metrics_postgres.sql", '=IF(AND(C4=13379.69,D4=18),"TIED","CHECK")'),
        ("CHANGE", "May minus April net revenue", "=dashboard!I4", 45, "sql/02_monthly_decision_metrics_postgres.sql", '=IF(ABS(C5+3830.04)<0.01,"TIED","CHECK")'),
        ("EAST", "East April-to-May revenue change", "=dashboard!I6", 14, "sql/03_region_april_may_postgres.sql", '=IF(ABS(C6+4500.96)<0.01,"TIED","CHECK")'),
        ("AOV", "May average order value is higher than April", "=dashboard!G6", 18, "sql/02_monthly_decision_metrics_postgres.sql", '=IF(AND(C7>dashboard!E6,ABS(C7-743.32)<0.01),"TIED","CHECK")'),
    ]
    for i, row in enumerate(evidence, 2):
        for c, val in enumerate(row, 1):
            cell = ws_e.cell(i, c, val)
            cell.alignment = Alignment(wrap_text=True, vertical="center")
            cell.border = thin
        ws_e.cell(i, 3).number_format = '#,##0.00'
    ws_e.column_dimensions["A"].width = 14
    ws_e.column_dimensions["B"].width = 48
    ws_e.column_dimensions["C"].width = 18
    ws_e.column_dimensions["D"].width = 14
    ws_e.column_dimensions["E"].width = 46
    ws_e.column_dimensions["F"].width = 18
    ws_e["A9"] = "Each claim points at the dashboard formula, the number of source rows, and the SQL file that produced the table. A claim with no evidence link is not ready for the memo."
    ws_e.merge_cells("A9:F9")

    # memo sheet, one page
    ws_b = wb.create_sheet("memo")
    ws_b.page_setup.orientation = "portrait"
    ws_b.page_setup.fitToPage = True
    ws_b.page_setup.fitToWidth = 1
    ws_b.page_setup.fitToHeight = 1
    ws_b.page_setup.paperSize = ws_b.PAPERSIZE_A4
    ws_b.sheet_view.showGridLines = False
    ws_b.column_dimensions["A"].width = 22
    ws_b.column_dimensions["B"].width = 78
    ws_b.merge_cells("A1:B1")
    ws_b["A1"] = "HarborMart memo: May net revenue versus April"
    ws_b["A1"].font = Font(bold=True, size=18, color=WHITE)
    ws_b["A1"].fill = PatternFill("solid", fgColor=NAVY)
    ws_b.row_dimensions[1].height = 28

    memo_rows = [
        ("To", "HarborMart leadership"),
        ("From", "Data Analysis, controlled month-2 refresh"),
        ("Question", "May net revenue is lower than April. Is each order smaller, or are there fewer orders, and which region explains the drop?"),
        ("Finding", "May net revenue fell because there were fewer orders, not because orders got smaller. The drop is concentrated in East."),
        ("Numbers", "April: 27 orders, net revenue 17,209.73, average order 637.40. May: 18 orders, net revenue 13,379.69, average order 743.32. Change: -3,830.04 (-22.26%). East change: -4,500.96, from 10 orders to 4."),
        ("Evidence", "Control totals: 225 rows, 225 distinct keys, 90,340.27, 2027-01-01 through 2027-05-31. Monthly rows sum to the control total. See the evidence sheet: CONTROL, APRIL, MAY, CHANGE, EAST, AOV."),
        ("Caveats", "April and May have fewer orders than January to March, so the monthly pattern is not a full-year trend. North rose by 1,450.68, which offsets part of the East drop. This memo does not explain why East orders fell."),
        ("Recommendation", "Review East order volume for May before changing prices. Average order value rose, so a price cut is not supported by these numbers. Ask operations why East fell from 10 orders to 4."),
    ]
    for i, (k, v) in enumerate(memo_rows, 3):
        ws_b.cell(i, 1, k).font = Font(bold=True, color=NAVY, size=12)
        ws_b.cell(i, 1).alignment = Alignment(vertical="top")
        ws_b.cell(i, 2, v).alignment = Alignment(wrap_text=True, vertical="top")
        ws_b.cell(i, 2).font = Font(size=12)
        ws_b.row_dimensions[i].height = 48 if k in ("Question", "Numbers", "Evidence", "Caveats", "Recommendation") else 24

    OUT.parent.mkdir(exist_ok=True)
    wb.save(OUT)
    print("wrote", OUT)

if __name__ == "__main__":
    main()
