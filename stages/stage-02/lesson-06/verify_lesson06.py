#!/usr/bin/env python3
'''Reconcile HarborMart Stage 2 Lesson 6 cleaned Calc workbook against DuckDB 2.0.1 LTS.'''
import json, subprocess, sys
from pathlib import Path
import openpyxl

LAB = Path(__file__).resolve().parent
RAW_XLSX = LAB / "raw" / "harbormart_messy_export.xlsx"
CLEAN_XLSX = LAB / "harbormart_clean_l06.xlsx"
SQL_FILE = LAB / "sql" / "l06_duckdb_cleaning_audit.sql"

def main():
    wb = openpyxl.load_workbook(CLEAN_XLSX, data_only=True)
    ws_rec = wb["Reconciliation"]
    raw_rows = int(ws_rec["B2"].value)
    clean_rows = int(ws_rec["C2"].value)
    raw_num_rows = int(ws_rec["B3"].value)
    clean_num_rows = int(ws_rec["C3"].value)
    naive_sum = round(float(ws_rec["B4"].value), 2)
    clean_sum = round(float(ws_rec["C4"].value), 2)
    gap = round(float(ws_rec["D4"].value), 2)
    valid_dates = int(ws_rec["C5"].value)
    repaired_text = int(ws_rec["B6"].value)

    cat_sheet = {}
    for r in range(10, 14):
        cat_sheet[ws_rec.cell(r, 1).value] = (int(ws_rec.cell(r, 2).value), round(float(ws_rec.cell(r, 3).value), 2))

    # Run DuckDB reconciliation
    sql_first = SQL_FILE.read_text().split("-- Canonical category breakdown")[0]
    duck_json = subprocess.check_output(
        ["duckdb", "-json", "-c", sql_first],
        cwd=str(LAB), text=True
    )
    d = json.loads(duck_json)[0]

    assert raw_rows == clean_rows == int(d["total_rows"]) == 250, (raw_rows, clean_rows, d["total_rows"])
    assert valid_dates == int(d["valid_iso_dates"]) == 250, (valid_dates, d["valid_iso_dates"])
    assert clean_num_rows == 250
    assert repaired_text == int(d["messy_numeric_rows"]), (repaired_text, d["messy_numeric_rows"])
    assert abs(naive_sum - float(d["naive_numeric_sum"])) < 0.01, (naive_sum, d["naive_numeric_sum"])
    assert abs(clean_sum - float(d["true_reconciled_sum"])) < 0.01, (clean_sum, d["true_reconciled_sum"])
    assert abs(gap - float(d["missing_dollar_gap"])) < 0.01, (gap, d["missing_dollar_gap"])
    assert int(d["clean_distinct_categories"]) == 4
    sql_second = SQL_FILE.read_text().split("-- Canonical category breakdown")[1]
    duck_cats = json.loads(subprocess.check_output(["duckdb", "-json", "-c", sql_second], cwd=str(LAB), text=True))
    for row in duck_cats:
        c_name = row["category_clean"]
        assert c_name in cat_sheet, (c_name, cat_sheet)
        assert cat_sheet[c_name][0] == int(row["orders"]), (c_name, cat_sheet[c_name][0], row["orders"])
        assert abs(cat_sheet[c_name][1] - float(row["net_revenue"])) < 0.01, (c_name, cat_sheet[c_name][1], row["net_revenue"])

    print("============================================================")
    print("  HARBORMART LESSON 6 CLEANING & RECONCILIATION AUDIT: PASS")
    print("============================================================")
    print(f"  Rows preserved      : {raw_rows} raw -> {clean_rows} clean (0 lost)")
    print(f"  Distinct categories : {d['raw_distinct_categories']} raw variants -> {d['clean_distinct_categories']} canonical")
    print(f"  ISO dates parsed    : {valid_dates} / {clean_rows} (100% valid)")
    print(f"  Text amounts fixed  : {repaired_text} skipped rows recovered")
    print(f"  Naive Raw SUM       : ${naive_sum:,.2f}  (silently skipped {repaired_text} rows!)")
    print(f"  Reconciled Clean SUM: ${clean_sum:,.2f}  (matches DuckDB to the cent)")
    print(f"  Missing Dollar Gap  : ${gap:,.2f}")
    print("------------------------------------------------------------")
    for k, (cnt, tot) in sorted(cat_sheet.items(), key=lambda x: -x[1][1]):
        print(f"  {k:<18} : {cnt:>3} orders | ${tot:>10,.2f}")
    print("============================================================")

if __name__ == "__main__":
    main()
