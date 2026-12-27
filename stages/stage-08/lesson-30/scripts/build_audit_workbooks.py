#!/usr/bin/env python3
"""Build two real .xlsx workbooks (AI-broken vs Audited-fixed) and recalculate both via LibreOffice Calc headless."""
import csv, subprocess
from datetime import datetime
from pathlib import Path
import openpyxl
from openpyxl.styles import Font, PatternFill

LAB = Path(__file__).resolve().parent.parent
DATA = LAB / "data"
FORMULAS = LAB / "formulas"
FORMULAS.mkdir(parents=True, exist_ok=True)

with (DATA / "harbormart_orders_messy_l30.csv").open() as f:
    orders = list(csv.DictReader(f))
with (DATA / "harbormart_sku_prices_l30.csv").open() as f:
    skus = list(csv.DictReader(f))

REGIONS = ["East", "North", "South", "West"]

def populate_base_sheets(wb: openpyxl.Workbook, clean_inputs: bool):
    ws_ord = wb.active
    ws_ord.title = "Orders"
    headers = ["order_id", "order_timestamp", "region", "channel", "customer_key", "sku_id", "quantity", "unit_price", "discount_pct", "net_revenue_raw"]
    if clean_inputs:
        headers += ["region_clean", "net_revenue_clean", "unit_cost_lookup", "lookup_status"]
    ws_ord.append(headers)
    for cell in ws_ord[1]:
        cell.font = Font(bold=True)

    for idx, r in enumerate(orders, start=2):
        dt = datetime.strptime(r["order_timestamp"], "%Y-%m-%d %H:%M:%S")
        qty_val = None if r["quantity"] == "" else int(r["quantity"])
        up_val = float(r["unit_price"])
        disc_val = float(r["discount_pct"])
        rev_str = r["net_revenue_raw"]
        # Keep text-stored "$189.00" genuinely as text in column J so Excel/Calc sees the real trap!
        rev_val = rev_str if rev_str.startswith("$") else float(rev_str)

        row_vals = [r["order_id"], dt, r["region"], r["channel"], r["customer_key"], r["sku_id"], qty_val, up_val, disc_val, rev_val]
        if clean_inputs:
            # Audited helper formulas inside the spreadsheet itself:
            # K: TRIM(C2) fixes leading/trailing whitespace in region
            # L: VALUE(SUBSTITUTE(J2,"$","")) converts text-stored "$189.00" into numeric currency
            # M: IFERROR(INDEX(SKU_Catalog!$E$2:$E$16, MATCH(F2, SKU_Catalog!$A$2:$A$16, 0)), 0)
            # N: IF(ISNA(MATCH(F2, SKU_Catalog!$A$2:$A$16, 0)), "MISSING_SKU", "OK")
            row_vals += [
                f'=TRIM(C{idx})',
                f'=IF(ISNUMBER(J{idx}), J{idx}, VALUE(SUBSTITUTE(J{idx}, "$", "")))',
                f'=IFERROR(INDEX(SKU_Catalog!$E$2:$E$16, MATCH(F{idx}, SKU_Catalog!$A$2:$A$16, 0)), 0)',
                f'=IF(ISNA(MATCH(F{idx}, SKU_Catalog!$A$2:$A$16, 0)), "MISSING_SKU", "OK")',
            ]
        ws_ord.append(row_vals)
        ws_ord[f"B{idx}"].number_format = "yyyy-mm-dd hh:mm:ss"

    ws_sku = wb.create_sheet("SKU_Catalog")
    ws_sku.append(["sku_id", "category", "product_name", "list_price", "unit_cost"])
    for r in skus:
        ws_sku.append([r["sku_id"], r["category"], r["product_name"], float(r["list_price"]), float(r["unit_cost"])])

    return ws_ord, ws_sku

# 1) AI-BROKEN WORKBOOK (demonstrates 4 real silent AI formula traps)
wb_bad = openpyxl.Workbook()
populate_base_sheets(wb_bad, clean_inputs=False)
ws_sum_bad = wb_bad.create_sheet("Audit_Summary")
ws_sum_bad.append(["Region", "AI_Revenue_Formula", "Trap_Note"])
# Trap 1 + Trap 2: Unanchored ranges (J2:J121 shifts to J3:J122... when dragged) + raw text revenue skipped + untrimmed region skipped!
for i, reg in enumerate(REGIONS, start=2):
    shift = i - 2
    ws_sum_bad.append([
        reg,
        f'=SUMIFS(Orders!J{2+shift}:J{121+shift}, Orders!C{2+shift}:C{121+shift}, A{i})',
        "Unanchored range + text-stored $ skipped + untrimmed spaces skipped"
    ])
ws_sum_bad.append(["Total_By_Region", "=SUM(B2:B5)", "Silently under-reports total revenue"])
# Trap 4: Off-by-one date boundary (<= DATE(2027,1,31) drops Jan 31 afternoon/evening timestamps!)
ws_sum_bad.append(["Jan_2027_Revenue", '=SUMIFS(Orders!J2:J121, Orders!B2:B121, ">="&DATE(2027,1,1), Orders!B2:B121, "<="&DATE(2027,1,31))', "Drops all Jan 31 rows with timestamps > 00:00:00"])
# Trap 3: Unprotected lookup on retired SKU-999 -> #N/A poisons SUM!
ws_sum_bad.append(["Sample_Retired_SKU_Cost", '=INDEX(SKU_Catalog!E2:E16, MATCH("SKU-999", SKU_Catalog!A2:A16, 0))', "Unwrapped lookup returns #N/A and breaks downstream totals"])

bad_raw = FORMULAS / "ai_broken_workbook_raw.xlsx"
wb_bad.save(bad_raw)

# 2) AUDITED-FIXED WORKBOOK (all 4 traps fixed + explicit reconciliation controls)
wb_good = openpyxl.Workbook()
populate_base_sheets(wb_good, clean_inputs=True)
ws_sum_good = wb_good.create_sheet("Audit_Summary")
ws_sum_good.append(["Region", "Audited_Revenue", "Check_Note"])
for i, reg in enumerate(REGIONS, start=2):
    ws_sum_good.append([
        reg,
        f'=SUMIFS(Orders!$L$2:$L$121, Orders!$K$2:$K$121, A{i})',
        "Absolute $ locks + TRIM region + VALUE($) cleaned revenue"
    ])
ws_sum_good.append(["Total_By_Region", "=SUM(B2:B5)", "Must match Control_Total_All_Orders to $0.00"])
ws_sum_good.append(["Jan_2027_Revenue", '=SUMIFS(Orders!$L$2:$L$121, Orders!$B$2:$B$121, ">="&DATE(2027,1,1), Orders!$B$2:$B$121, "<"&DATE(2027,2,1))', "Half-open < DATE(2027,2,1) captures all Jan 31 timestamps"])
ws_sum_good.append(["Missing_SKU_Count", '=COUNTIF(Orders!$N$2:$N$121, "MISSING_SKU")', "Quarantines retired SKUs instead of poisoning SUM with #N/A"])
ws_sum_good.append(["Blank_Qty_Count", '=COUNTBLANK(Orders!$G$2:$G$121)', "Flags blank quantities explicitly"])
ws_sum_good.append(["Control_Total_All_Orders", "=SUM(Orders!$L$2:$L$121)", "Full-table reconciliation total"])
ws_sum_good.append(["Reconciliation_Variance", "=B6-B10", "Must equal 0.00"])

good_raw = FORMULAS / "audited_fixed_workbook_raw.xlsx"
wb_good.save(good_raw)

# Recalculate both workbooks genuinely with LibreOffice Calc headless so cached values are 100% real
for src, dst_name in [(bad_raw, "ai_broken_workbook.xlsx"), (good_raw, "audited_fixed_workbook.xlsx")]:
    out_dir = FORMULAS / "calc_out"
    out_dir.mkdir(exist_ok=True)
    subprocess.run(
        ["soffice", "--headless", "--convert-to", "xlsx", "--outdir", str(out_dir), str(src)],
        check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE
    )
    (out_dir / src.name).replace(FORMULAS / dst_name)
    src.unlink()
    try:
        out_dir.rmdir()
    except OSError:
        pass

print("Built & LibreOffice-recalculated ai_broken_workbook.xlsx and audited_fixed_workbook.xlsx")
