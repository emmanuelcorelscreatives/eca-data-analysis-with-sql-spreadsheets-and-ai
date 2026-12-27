#!/usr/bin/env python3
"""Automated verification for Stage 8, Lesson 29:
Schema-Aware Prompting & Privacy-First Local AI Workflows.
"""
import json, subprocess, sys
from pathlib import Path

LAB = Path(__file__).resolve().parent

def query_json(sql: str):
    r = subprocess.run(
        ["duckdb", "-no-agent", "-json", "-c", sql],
        cwd=str(LAB), capture_output=True, text=True, check=True,
    )
    return json.loads(r.stdout)

# 1. Confirm raw CSV has PII leaks (exit 1) and redacted CSV + prompt are CLEAN (exit 0)
r_raw = subprocess.run([sys.executable, str(LAB / "scripts/scan_pii_leaks.py"), str(LAB / "raw/harbormart_customers_orders_l29.csv")], capture_output=True, text=True)
assert r_raw.returncode == 1, "Expected raw CSV to trigger PII leak gate"

r_clean = subprocess.run([
    sys.executable, str(LAB / "scripts/scan_pii_leaks.py"),
    str(LAB / "redacted/harbormart_orders_redacted_l29.csv"),
    str(LAB / "prompts/schema_aware_prompt.txt"),
], capture_output=True, text=True)
assert r_clean.returncode == 0, f"Expected CLEAN scan, got: {r_clean.stdout}"

# 2. Redaction control-total parity ($0.00 variance)
par = {r["source_dataset"]: r for r in query_json("""
    WITH raw_t AS (
        SELECT 'RAW' AS source_dataset, COUNT(*) AS orders, COUNT(DISTINCT customer_id) AS custs,
               ROUND(SUM(net_revenue), 2) AS rev, ROUND(SUM(gross_margin), 2) AS mar
        FROM read_csv('raw/harbormart_customers_orders_l29.csv', header=true, types={'net_revenue':'DECIMAL(10,2)','gross_margin':'DECIMAL(10,2)'})
    ),
    red_t AS (
        SELECT 'RED' AS source_dataset, COUNT(*) AS orders, COUNT(DISTINCT customer_token) AS custs,
               ROUND(SUM(net_revenue), 2) AS rev, ROUND(SUM(gross_margin), 2) AS mar
        FROM read_csv('redacted/harbormart_orders_redacted_l29.csv', header=true, types={'net_revenue':'DECIMAL(10,2)','gross_margin':'DECIMAL(10,2)'})
    )
    SELECT * FROM raw_t UNION ALL SELECT * FROM red_t
""")}
assert par["RAW"]["orders"] == par["RED"]["orders"] == 250
assert par["RAW"]["custs"] == par["RED"]["custs"] == 40
assert round(float(par["RAW"]["rev"]), 2) == round(float(par["RED"]["rev"]), 2) == 53322.25
assert round(float(par["RAW"]["mar"]), 2) == round(float(par["RED"]["mar"]), 2) == 25221.84

# 3. AI-generated SQL matches golden baseline row-for-row ($0.00 variance)
def run_sql_file_json(rel: str):
    lines = [ln for ln in (LAB / rel).read_text().splitlines() if not ln.strip().startswith(".mode") and not ln.strip().startswith("--")]
    return query_json("\n".join(lines))

ai_rows = run_sql_file_json("sql/ai_generated_region_summary.sql")
gold_rows = run_sql_file_json("sql/03_golden_answer_verification.sql")
assert ai_rows == gold_rows and len(ai_rows) == 4, f"AI SQL mismatch!\nAI={ai_rows}\nGOLD={gold_rows}"

print("ALL CHECKS PASSED: Lesson 29 PII gate (raw=250 leaks blocked, redacted/prompt=0 leaks), redaction parity (250 orders / 40 customers / $53,322.25 rev / $0.00 diff), and AI-generated SQL == golden baseline across all 4 regions verified!")
