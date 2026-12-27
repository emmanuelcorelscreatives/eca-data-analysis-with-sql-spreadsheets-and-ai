#!/usr/bin/env python3
"""Lesson 33 Challenge Solution: clean channel summary export + refreshable channel workbook."""
import csv, subprocess, sys
from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font

LAB = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LAB / "scripts"))
from recalc_libreoffice import recalc

# 1. The broken export must fail the contract check.
res = subprocess.run([sys.executable, "scripts/check_export_contract.py", "challenge/broken_channel_export.csv"],
                     cwd=LAB, text=True, capture_output=True)
print(res.stdout.strip())
assert res.returncode == 1, "broken export should fail the contract"
print("Step 1 OK: broken channel export rejected by the contract check\n")

# 2. Clean channel summary export from the refreshed clean orders export.
subprocess.run(["duckdb", "-no-agent", "-c", """
COPY (
    SELECT channel,
           count(*)                                   AS orders,
           CAST(sum(net_revenue)  AS DECIMAL(12, 2))  AS net_revenue,
           CAST(sum(gross_margin) AS DECIMAL(12, 2))  AS gross_margin
    FROM 'exports/harbormart_orders_clean_duckdb.csv'
    GROUP BY channel
    ORDER BY channel
) TO 'exports/channel_summary_clean.csv' (FORMAT csv, HEADER, DELIMITER ',');
"""], cwd=LAB, check=True)
rows = list(csv.DictReader(open(LAB / "exports/channel_summary_clean.csv")))
print("Step 2 OK: exports/channel_summary_clean.csv")
for r in rows:
    print(f"   {r['channel']:7s} orders={r['orders']:>3s} net_revenue={r['net_revenue']:>9s} gross_margin={r['gross_margin']:>9s}")
sql_orders = sum(int(r["orders"]) for r in rows)
sql_rev = round(sum(float(r["net_revenue"]) for r in rows), 2)

# 3. Refreshable channel workbook with SUM formulas.
wb = Workbook()
ws = wb.active
ws.title = "channels"
ws.append(["channel", "orders", "net_revenue", "gross_margin"])
for c in ws[1]:
    c.font = Font(bold=True)
for r in rows:
    ws.append([r["channel"], int(r["orders"]), float(r["net_revenue"]), float(r["gross_margin"])])
last = ws.max_row
ws.append(["TOTAL", f"=SUM(B2:B{last})", f"=SUM(C2:C{last})", f"=SUM(D2:D{last})"])
ws.append([])
ws.append(["sql_orders", sql_orders])
ws.append(["sql_net_revenue", sql_rev])
out = LAB / "workbook" / "channel_summary_refreshable.xlsx"
wb.save(out)

# 4. Real recalculation with LibreOffice headless, then compare.
calc = load_workbook(recalc(out, LAB / "workbook" / "recalculated_channel"), data_only=True)["channels"]
tot_orders, tot_rev = calc[f"B{last+1}"].value, calc[f"C{last+1}"].value
print(f"\nStep 3-4: LibreOffice recalculated TOTAL orders={int(tot_orders)} net_revenue={float(tot_rev):.2f}")
ok = int(tot_orders) == 204 and abs(float(tot_rev) - 74830.05) < 0.005 and sql_orders == 204
print("Channel workbook totals match SQL control totals:", ok)
print("CHALLENGE PASSED!" if ok else "CHALLENGE FAILED")
sys.exit(0 if ok else 1)
