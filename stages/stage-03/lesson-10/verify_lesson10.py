#!/usr/bin/env python3
"""Verify Lesson 10 Pivot Table Audit & DuckDB 2.0.1 LTS Parity ($0.00 variance)."""
import json, subprocess, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
WORK = ROOT / "work"

def check_zip_contains(path: Path, substr: str, label: str):
    with zipfile.ZipFile(path) as z:
        matches = [n for n in z.namelist() if substr in n]
    assert matches, f"Missing {label} ({substr}) in {path}"
    return matches

def main():
    broken_ods = RAW / "harbormart_pivot_traps_broken.ods"
    broken_xlsx = RAW / "harbormart_pivot_traps_broken.xlsx"
    audited_ods = WORK / "harbormart_pivot_audited_l10.ods"
    audited_xlsx = WORK / "harbormart_pivot_audited_l10.xlsx"
    for p in [broken_ods, audited_ods]:
        with zipfile.ZipFile(p) as z:
            xml = z.read("content.xml").decode("utf-8")
        assert "table:data-pilot-table" in xml, f"No DataPilot in {p}"
    b_piv = check_zip_contains(broken_xlsx, "xl/pivotTables/pivotTable", "Excel PivotTable")
    a_piv = check_zip_contains(audited_xlsx, "xl/pivotTables/pivotTable", "Excel PivotTable")
    print(f"[PASS] Native DataPilot (.ods) & Excel PivotTables (.xlsx): broken={len(b_piv)}, audited={len(a_piv)}")

    q = f"""
    CREATE TABLE q4 AS SELECT * FROM read_csv_auto('{RAW / "harbormart_orders_q4_l10.csv"}');
    CREATE TABLE jan AS SELECT * FROM read_csv_auto('{RAW / "harbormart_jan_batch_l10.csv"}');
    CREATE TABLE all_orders AS SELECT * FROM q4 UNION ALL SELECT * FROM jan;
    SELECT
      (SELECT COUNT(*) FROM q4) AS q4_orders,
      (SELECT ROUND(SUM(net_amount), 2) FROM q4) AS q4_rev,
      (SELECT COUNT(*) FROM all_orders) AS all_orders,
      (SELECT ROUND(SUM(net_amount), 2) FROM all_orders) AS all_rev,
      (SELECT ROUND(SUM(net_amount), 2) FROM all_orders WHERE region <> 'West') AS no_west_rev,
      (SELECT COUNT(DISTINCT region) FROM all_orders) AS distinct_regions;
    """
    m = json.loads(subprocess.check_output(["duckdb", "-no-agent", "-json", "-c", q], text=True))[0]
    assert m["q4_orders"] == 234 and abs(m["q4_rev"] - 40495.24) < 0.005, m
    assert m["all_orders"] == 246 and abs(m["all_rev"] - 45095.24) < 0.005, m
    assert abs((m["q4_rev"] - m["all_rev"]) - (-4600.00)) < 0.005, m
    assert abs((m["no_west_rev"] - m["all_rev"]) - (-14177.40)) < 0.005, m
    assert m["distinct_regions"] == 6, m
    print("[PASS] Q4 Baseline: 234 orders = $40,495.24 | Full 246 orders = $45,095.24")
    print("[PASS] Trap 1 (Stale Range) variance = -$4,600.00 | Trap 2 (Hidden West) variance = -$14,177.40")

    dq = f"""
    WITH d AS (SELECT net_amount::VARCHAR AS s FROM read_csv('{RAW / "harbormart_text_typed_trap.csv"}', header=true, all_varchar=true))
    SELECT COUNT(*) AS n, COUNT(*) FILTER (WHERE TRY_CAST(s AS DOUBLE) IS NULL) AS text_rows,
           ROUND(SUM(TRY_CAST(s AS DOUBLE)), 2) AS clean_sum FROM d;
    """
    dm = json.loads(subprocess.check_output(["duckdb", "-no-agent", "-json", "-c", dq], text=True))[0]
    assert dm["n"] == 234 and dm["text_rows"] == 6, dm
    text_drop = round(40495.24 - dm["clean_sum"], 2)
    print(f"[PASS] Trap 3 (Text-Typed Numbers): {dm['text_rows']} text rows detected (drops -${text_drop:,.2f} if forced to SUM)")

    with zipfile.ZipFile(audited_ods) as z:
        root = ET.fromstring(z.read("content.xml"))
    ns = {"table": "urn:oasis:names:tc:opendocument:xmlns:table:1.0", "office": "urn:oasis:names:tc:opendocument:xmlns:office:1.0", "text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0"}
    piv_sheet = next(t for t in root.findall(".//table:table", ns) if t.attrib.get(f"{{{ns['table']}}}name") == "Pivot_Audit")
    rows = piv_sheet.findall("table:table-row", ns)
    ods_grand_total = float(rows[11].findall("table:table-cell", ns)[4].attrib[f"{{{ns['office']}}}value"])
    variance = round(ods_grand_total - m["all_rev"], 2)
    assert abs(variance) < 0.005, f"Variance {variance} != 0.00"

    pq = f"""
    CREATE TABLE all_orders AS
    SELECT * FROM read_csv_auto('{RAW / "harbormart_orders_q4_l10.csv"}')
    UNION ALL SELECT * FROM read_csv_auto('{RAW / "harbormart_jan_batch_l10.csv"}');
    PIVOT all_orders ON channel USING ROUND(SUM(net_amount), 2) GROUP BY region ORDER BY region;
    """
    duck_piv = {r["region"]: r for r in json.loads(subprocess.check_output(["duckdb", "-no-agent", "-json", "-c", pq], text=True))}
    for r_idx in range(5, 11):
        cells = rows[r_idx].findall("table:table-cell", ns)
        reg = cells[0].find("text:p", ns).text
        b2b = float(cells[1].attrib[f"{{{ns['office']}}}value"])
        onl = float(cells[2].attrib[f"{{{ns['office']}}}value"])
        sto = float(cells[3].attrib[f"{{{ns['office']}}}value"])
        dp = duck_piv[reg]
        assert abs(b2b - dp["B2B_Direct"]) < 0.005, (reg, b2b, dp["B2B_Direct"])
        assert abs(onl - dp["Online"]) < 0.005, (reg, onl, dp["Online"])
        assert abs(sto - dp["Store"]) < 0.005, (reg, sto, dp["Store"])

    print(f"[PASS] Audited Calc DataPilot Grand Total = ${ods_grand_total:,.2f} == DuckDB 2.0.1 LTS PIVOT = ${m['all_rev']:,.2f} (Variance = ${variance:.2f})")
    print("ALL LESSON 10 CHECKS PASSED ($0.00 VARIANCE)")

if __name__ == "__main__":
    main()
