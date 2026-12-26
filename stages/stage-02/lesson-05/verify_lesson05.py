#!/usr/bin/env python3
"""Lesson 5 cross-check: verify the HarborMart Calc workbook against DuckDB 2.0.1 LTS.

Run from stages/stage-02/lesson-05/:
    python3 verify_lesson05.py
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import csv
import io
import openpyxl

HERE = Path(__file__).resolve().parent
PARQUET = HERE / "working" / "orders_enriched.parquet"
CLEAN = HERE / "harbormart_orders_l05.xlsx"
BROKEN = HERE / "harbormart_orders_broken.xlsx"
TAX_RATE = 0.0825


def recalculated(path: Path, tmp: Path):
    """Let LibreOffice Calc recalculate formulas, then read cached values."""
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if soffice is None:
        return openpyxl.load_workbook(path, data_only=True)
    profile = tmp / "lo-profile"
    subprocess.run(
        [soffice, f"-env:UserInstallation=file://{profile}", "--headless", "--convert-to", "xlsx",
         "--outdir", str(tmp), str(path)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    return openpyxl.load_workbook(tmp / path.name, data_only=True)


def money(x):
    return f"{float(x):,.2f}"


def main() -> int:
    duck = shutil.which("duckdb")
    if duck is None:
        print("duckdb CLI not found on PATH")
        return 1
    ver = subprocess.run([duck, "--version"], capture_output=True, text=True).stdout.split()[0].lstrip("v")

    def q(sql):
        out = subprocess.run([duck, "-noheader", "-csv", "-c", sql], capture_output=True, text=True, check=True).stdout
        return list(csv.reader(io.StringIO(out)))

    print(f"DuckDB {ver} reading Stage 1 working export: working/orders_enriched.parquet")
    n, net = q(f"SELECT count(*), round(sum(order_total), 2) FROM '{PARQUET}'")[0]
    n = int(n)
    tax = round(float(net) * TAX_RATE, 2)
    gross = round(float(net) + tax, 2)
    web_n, web_net = q(f"SELECT count(*), round(sum(order_total), 2) FROM '{PARQUET}' WHERE channel = 'Web'")[0]
    web_n = int(web_n)
    source = {(a, b, round(float(c), 2)) for a, b, c in q(
        f"SELECT order_id, customer_token, order_total FROM '{PARQUET}'")}
    print(f"  DuckDB control total : {n} orders | net {money(net)}")
    print(f"  DuckDB tax @ 8.25%   : {money(tax)} | gross {money(gross)}")
    print(f"  DuckDB Web channel   : {web_n} orders | net {money(web_net)}")

    failures = []
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        wb = recalculated(CLEAN, tmp)
        ws = wb["Orders"]
        headers = [c.value for c in ws[1]][:8]
        expected_headers = ["order_id", "customer_token", "order_date", "channel", "segment",
                            "order_total", "tax_amount", "gross_total"]
        if headers != expected_headers:
            failures.append(f"clean header row mismatch: {headers}")
        sheet_rows = []
        blanks = 0
        for row in ws.iter_rows(min_row=2, max_row=ws.max_row, max_col=8, values_only=True):
            if all(v is None for v in row):
                blanks += 1
                continue
            sheet_rows.append(row)
        sheet_net = round(sum(float(r[5]) for r in sheet_rows), 2)
        sheet_tax = round(sum(float(r[6]) for r in sheet_rows), 2)
        sheet_gross = round(sum(float(r[7]) for r in sheet_rows), 2)
        pairs = {(r[0], r[1], round(float(r[5]), 2)) for r in sheet_rows}
        merged = len(ws.merged_cells.ranges)
        print("\nClean workbook: harbormart_orders_l05.xlsx (sheet Orders)")
        print(f"  rows {len(sheet_rows)} | blank rows {blanks} | merged cells {merged}")
        print(f"  net {money(sheet_net)} | tax {money(sheet_tax)} | gross {money(sheet_gross)}")
        print(f"  order_id + customer_token + order_total pairs matching DuckDB: {len(pairs & source)}/{len(source)}")
        sm = wb["Summary"]
        print(f"  Summary SUBTOTAL(9) net {money(sm['B5'].value)} | SUM net {money(sm['B6'].value)}")
        mx = wb["Pricing_Matrix"]
        matrix_ok = abs(float(mx["F9"].value) - 160.0) < 0.005 and abs(float(mx["C5"].value) - 47.5) < 0.005
        print(f"  Pricing_Matrix mixed references: F9 = {money(mx['F9'].value)} (expect 160.00) -> {'OK' if matrix_ok else 'MISMATCH'}")
        if len(sheet_rows) != n or blanks or merged:
            failures.append("clean workbook hygiene failed")
        if abs(sheet_net - float(net)) > 0.005 or abs(sheet_tax - tax) > 0.005 or abs(sheet_gross - gross) > 0.005:
            failures.append("clean workbook totals disagree with DuckDB")
        if pairs != source:
            failures.append("clean workbook record pairs disagree with DuckDB")
        if not matrix_ok:
            failures.append("pricing matrix mismatch")

        bw = recalculated(BROKEN, tmp)["Orders_Broken"]
        bad_pairs = 0
        zero_tax = 0
        value_err = 0
        b_rows = 0
        b_blank = 0
        for row in bw.iter_rows(min_row=4, max_row=bw.max_row, max_col=8, values_only=True):
            if all(v is None for v in row):
                b_blank += 1
                continue
            b_rows += 1
            if (row[0], row[1], round(float(row[5]), 2)) not in source:
                bad_pairs += 1
            if row[6] == 0:
                zero_tax += 1
            if isinstance(row[6], str) and row[6].startswith("#"):
                value_err += 1
        b_merged = len(bw.merged_cells.ranges)
        print("\nBroken workbook: harbormart_orders_broken.xlsx (sheet Orders_Broken)")
        print(f"  merged title cells {b_merged} | blank separator rows {b_blank + 1}")
        print(f"  rows whose order_total no longer belongs to that order_id: {bad_pairs}/{b_rows}")
        print(f"  tax_amount cells equal to 0 (relative J reference slid onto blanks): {zero_tax}")
        print(f"  tax_amount #VALUE! errors (relative J reference hit a text note): {value_err}")
        broken_flagged = bad_pairs > 0 and zero_tax > 0 and value_err > 0 and b_merged > 0
        print(f"  broken workbook flagged: {'YES' if broken_flagged else 'NO'}")
        if not broken_flagged:
            failures.append("broken workbook was not flagged")

    print()
    if failures:
        print("LESSON 5 CHECK FAILED: " + "; ".join(failures))
        return 1
    print(f"LESSON 5 CHECK PASSED: {n} orders | net {money(net)} | tax {money(tax)} | gross {money(gross)} "
          f"| spreadsheet = DuckDB {ver} LTS | broken workbook flagged")
    return 0


if __name__ == "__main__":
    sys.exit(main())
