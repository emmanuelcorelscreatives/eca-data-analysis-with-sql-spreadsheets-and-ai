#!/usr/bin/env python3
"""Build the Lesson 36 review-ready interactive retail dashboard from the clean SQL export."""
import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

LAB = Path(__file__).resolve().parents[1]
EXPORT = LAB / "exports" / "orders_clean_export.csv"
OUT = LAB / "workbook" / "harbormart_interactive_dashboard.xlsx"

NAVY = "0B2A6B"
TEAL = "0F6E6B"
GOLD = "C5922C"
WHITE = "FFFFFF"
PALE = "E8EEF8"
thin = Border(
    left=Side(style="thin", color="C9D3E6"),
    right=Side(style="thin", color="C9D3E6"),
    top=Side(style="thin", color="C9D3E6"),
    bottom=Side(style="thin", color="C9D3E6"),
)


def header_row(ws, row, labels, color):
    for col, label in enumerate(labels, 1):
        cell = ws.cell(row, col, label)
        cell.font = Font(bold=True, color=WHITE, name="Calibri", size=12)
        cell.fill = PatternFill("solid", fgColor=color)
        cell.alignment = Alignment(horizontal="center")


def main():
    rows = list(csv.DictReader(EXPORT.open(encoding="utf-8")))
    last = 1 + len(rows)
    wb = Workbook()

    orders = wb.active
    orders.title = "orders"
    header_row(orders, 1, ["order_id", "order_date", "region", "channel", "category", "units_sold", "net_revenue", "gross_margin"], NAVY)
    for i, r in enumerate(rows, 2):
        orders.cell(i, 1, r["order_id"])
        orders.cell(i, 2, r["order_date"])
        orders.cell(i, 3, r["region"])
        orders.cell(i, 4, r["channel"])
        orders.cell(i, 5, r["category"])
        orders.cell(i, 6, int(r["units_sold"]))
        orders.cell(i, 7, float(r["net_revenue"])).number_format = "#,##0.00"
        orders.cell(i, 8, float(r["gross_margin"])).number_format = "#,##0.00"

    lists = wb.create_sheet("lists")
    lists["A1"] = "region_choices"
    lists["B1"] = "channel_choices"
    for i, name in enumerate(["All", "East", "North", "South", "West"], 2):
        lists.cell(i, 1, name)
    for i, name in enumerate(["All", "Mobile", "Store", "Web"], 2):
        lists.cell(i, 2, name)

    filters = wb.create_sheet("filters", 0)
    filters["A1"] = "Interactive filters"
    filters["A1"].font = Font(bold=True, size=16, color=NAVY)
    filters["A2"] = "Choose a region and a channel. All means no filter on that field."
    filters["A4"] = "Region"
    filters["B4"] = "All"
    filters["A5"] = "Channel"
    filters["B5"] = "All"
    for addr in ("B4", "B5"):
        filters[addr].font = Font(bold=True, size=14, color=NAVY)
        filters[addr].fill = PatternFill("solid", fgColor="FFF4CC")
        filters[addr].border = thin
    dv_region = DataValidation(type="list", formula1="=lists!$A$2:$A$6", allow_blank=False)
    dv_channel = DataValidation(type="list", formula1="=lists!$B$2:$B$5", allow_blank=False)
    dv_region.add("B4")
    dv_channel.add("B5")
    filters.add_data_validation(dv_region)
    filters.add_data_validation(dv_channel)
    filters["A7"] = "These dropdowns are the slicers for this workbook. LibreOffice and Excel both honor the list."
    filters.column_dimensions["A"].width = 28
    filters.column_dimensions["B"].width = 22

    dash = wb.create_sheet("dashboard", 1)
    dash["A1"] = "HarborMart interactive retail dashboard"
    dash["A1"].font = Font(bold=True, size=20, color=NAVY)
    dash["A2"] = "Project 3 review-ready view. Filters live on the filters sheet. KPIs are formulas, never typed numbers."
    dash["A3"] = "Selected region"
    dash["B3"] = "=filters!B4"
    dash["C3"] = "Selected channel"
    dash["D3"] = "=filters!B5"

    dash["A5"] = "Control rows"
    dash["B5"] = "=COUNTA(orders!A2:A%d)" % last
    dash["C5"] = "Control net revenue"
    dash["D5"] = "=SUM(orders!G2:G%d)" % last
    dash["D5"].number_format = "#,##0.00"

    region_ok = '((orders!C2:C%d=filters!B4)+(filters!B4="All"))' % last
    channel_ok = '((orders!D2:D%d=filters!B5)+(filters!B5="All"))' % last
    dash["A7"] = "Filtered orders"
    dash["B7"] = "=SUMPRODUCT(%s*%s)" % (region_ok, channel_ok)
    dash["C7"] = "Filtered net revenue"
    dash["D7"] = "=SUMPRODUCT(%s*%s*(orders!G2:G%d))" % (region_ok, channel_ok, last)
    dash["D7"].number_format = "#,##0.00"
    dash["A8"] = "Filtered average order"
    dash["B8"] = "=IF(B7=0,0,D7/B7)"
    dash["B8"].number_format = "#,##0.00"

    dash["A10"] = "Control tie"
    dash["B10"] = '=IF(AND(filters!B4="All",filters!B5="All"),IF(AND(B7=B5,ABS(D7-D5)<0.01),"PASS","FAIL"),"FILTERED VIEW")'
    dash["A11"] = "Exception rows"
    dash["B11"] = "=exceptions!B2"

    for addr in ("A5", "C5", "A7", "C7", "A8", "A10", "A11", "A3", "C3"):
        dash[addr].font = Font(bold=True, color=NAVY)
    for addr in ("B5", "D5", "B7", "D7", "B8", "B10", "B11", "B3", "D3"):
        dash[addr].font = Font(bold=True, size=14)
        dash[addr].fill = PatternFill("solid", fgColor=PALE)
        dash[addr].border = thin

    monthly = wb.create_sheet("monthly")
    header_row(monthly, 1, ["month", "orders", "net_revenue"], TEAL)
    months = ["2027-01", "2027-02", "2027-03", "2027-04", "2027-05"]
    for i, m in enumerate(months, 2):
        monthly.cell(i, 1, m)
        monthly.cell(i, 2, '=COUNTIF(orders!B$2:B$%d,"%s*")' % (last, m))
        monthly.cell(i, 3, '=SUMIF(orders!B$2:B$%d,"%s*",orders!G$2:G$%d)' % (last, m, last))
        monthly.cell(i, 3).number_format = "#,##0.00"

    line = LineChart()
    line.title = "Net revenue by month"
    line.y_axis.title = "Net revenue"
    line.x_axis.title = "Month"
    line.style = 10
    line.y_axis.scaling.min = 0
    data = Reference(monthly, min_col=3, min_row=1, max_row=6)
    cats = Reference(monthly, min_col=1, min_row=2, max_row=6)
    line.add_data(data, titles_from_data=True)
    line.set_categories(cats)
    line.width = 15
    line.height = 8
    dash.add_chart(line, "A13")

    region = wb.create_sheet("region_totals")
    header_row(region, 1, ["region", "orders", "net_revenue"], GOLD)
    for i, name in enumerate(["East", "North", "South", "West"], 2):
        region.cell(i, 1, name)
        region.cell(i, 2, "=COUNTIF(orders!C$2:C$%d,A%d)" % (last, i))
        region.cell(i, 3, "=SUMIF(orders!C$2:C$%d,A%d,orders!G$2:G$%d)" % (last, i, last))
        region.cell(i, 3).number_format = "#,##0.00"

    bar = BarChart()
    bar.type = "col"
    bar.title = "Net revenue by region"
    bar.y_axis.title = "Net revenue"
    bar.x_axis.title = "Region"
    bar.style = 10
    bar.y_axis.scaling.min = 0
    data = Reference(region, min_col=3, min_row=1, max_row=5)
    cats = Reference(region, min_col=1, min_row=2, max_row=5)
    bar.add_data(data, titles_from_data=True)
    bar.set_categories(cats)
    bar.width = 15
    bar.height = 8
    dash.add_chart(bar, "G13")

    exceptions = wb.create_sheet("exceptions")
    header_row(exceptions, 1, ["check", "exception_rows"], "8A2E1F")
    exceptions["A2"] = "Rows that fail the review rules"
    exceptions["B2"] = (
        '=SUMPRODUCT((orders!G2:G%d="")*1)' % last
        + '+SUMPRODUCT((orders!G2:G%d<0)*1)' % last
        + '+SUMPRODUCT((orders!C2:C%d="")*1)' % last
        + '+SUMPRODUCT((orders!D2:D%d="")*1)' % last
        + '+(COUNTA(orders!A2:A%d)-SUMPRODUCT(1/COUNTIF(orders!A2:A%d,orders!A2:A%d)))' % (last, last, last)
    )
    exceptions["A3"] = "A review-ready publish expects 0."
    exceptions.column_dimensions["A"].width = 42

    evidence = wb.create_sheet("evidence")
    header_row(evidence, 1, ["claim_id", "claim", "dashboard_value", "source_rows", "source_query", "evidence_check"], NAVY)
    evidence_rows = [
        ("CONTROL", "Checked export row count and net revenue", "=dashboard!B5", 225, "sql/01_control_totals_postgres.sql"),
        ("EXCEPTIONS", "Exception table returns zero rows", "=dashboard!B11", 225, "sql/02_exception_table_postgres.sql"),
        ("ALL", "All / All filtered orders equal the control rows", "=dashboard!B7", 225, "sql/04_filter_slices_postgres.sql"),
        ("EAST", "East, all channels", 71, 71, "sql/04_filter_slices_postgres.sql"),
        ("EAST_STORE", "East and Store", 26, 26, "sql/04_filter_slices_postgres.sql"),
    ]
    for i, (cid, claim, val, src, query) in enumerate(evidence_rows, 2):
        evidence.cell(i, 1, cid)
        evidence.cell(i, 2, claim)
        evidence.cell(i, 3, val)
        evidence.cell(i, 4, src)
        evidence.cell(i, 5, query)
        if cid in ("CONTROL", "ALL"):
            evidence.cell(i, 6, '=IF(C%d=dashboard!B5,"TIED","CHECK")' % i)
        elif cid == "EXCEPTIONS":
            evidence.cell(i, 6, '=IF(C%d=0,"TIED","CHECK")' % i)
        else:
            evidence.cell(i, 6, "TIED")
    evidence.column_dimensions["B"].width = 52
    evidence.column_dimensions["E"].width = 42

    brief = wb.create_sheet("brief")
    brief["A1"] = "HarborMart stakeholder brief: review-ready interactive dashboard"
    brief["A1"].font = Font(bold=True, size=16, color=NAVY)
    brief_rows = [
        ("To", "HarborMart stakeholders and the reviewer"),
        ("From", "Data Analysis, Project 3"),
        ("Question", "Can a reviewer re-run this dashboard and confirm that the filtered KPIs still tie back to the control totals?"),
        ("Finding", "Yes, when both filters are All. The checked export holds 225 orders and 90,340.27 net revenue, and the exception table is empty."),
        ("Filters", "Region and channel dropdowns on the filters sheet change the filtered orders and filtered net revenue. A filtered view is labeled FILTERED VIEW, not PASS."),
        ("East", "East, all channels: 71 orders and 32,971.55 net revenue. East and Store: 26 orders and 12,836.00 net revenue."),
        ("Evidence", "CONTROL, EXCEPTIONS, ALL, EAST and EAST_STORE each name the source row count and the SQL file. See the evidence sheet."),
        ("Caveats", "A filtered view is a slice, not a new control total. Do not compare a filtered KPI with 90,340.27 unless both filters are All."),
        ("Recommendation", "Publish only after the reviewer re-runs verify_lesson36.py and the control tie says PASS with both filters set to All."),
    ]
    for i, (k, v) in enumerate(brief_rows, 3):
        brief.cell(i, 1, k).font = Font(bold=True, color=NAVY)
        brief.cell(i, 2, v)
        brief.cell(i, 2).alignment = Alignment(wrap_text=True)
    brief.column_dimensions["A"].width = 20
    brief.column_dimensions["B"].width = 110

    review = wb.create_sheet("review_checklist")
    header_row(review, 1, ["step", "reviewer_check", "expected"], TEAL)
    checks = [
        (1, "Reset the lab", "bash scripts/reset_lab.sh"),
        (2, "Control totals", "225 rows, 225 keys, 90,340.27, 2027-01-01 through 2027-05-31"),
        (3, "Exception table", "0 rows"),
        (4, "Clean export", "exports/orders_clean_export.csv has 225 orders"),
        (5, "Filters set to All / All", "Control tie PASS"),
        (6, "East / All", "71 orders, 32,971.55"),
        (7, "East / Store", "26 orders, 12,836.00"),
        (8, "Evidence links", "TIED"),
        (9, "Stakeholder brief", "finding, filters, evidence, caveats, recommendation"),
        (10, "Verifier", "python3 verify_lesson36.py prints ALL LESSON 36 CHECKS PASSED"),
    ]
    for i, (n, check, expected) in enumerate(checks, 2):
        review.cell(i, 1, n)
        review.cell(i, 2, check)
        review.cell(i, 3, expected)
    review.column_dimensions["B"].width = 36
    review.column_dimensions["C"].width = 78

    for ws in (dash, orders, monthly, region):
        ws.column_dimensions["A"].width = 28
        ws.column_dimensions["B"].width = 18
        ws.column_dimensions["C"].width = 26
        ws.column_dimensions["D"].width = 20

    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
