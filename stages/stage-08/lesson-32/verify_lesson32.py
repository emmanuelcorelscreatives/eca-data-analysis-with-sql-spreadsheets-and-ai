#!/usr/bin/env python3
"""End-to-end verification suite for Data Analysis 2027 — Lesson 32 (Stage 8 Finale)."""
import subprocess, sys
from pathlib import Path

LAB = Path(__file__).resolve().parent

def run_step(label: str, cmd: list[str], expect_code: int = 0):
    print(f"\n--- {label} ---")
    res = subprocess.run(cmd, cwd=str(LAB), text=True, capture_output=True)
    if res.stdout:
        print(res.stdout.strip())
    if res.returncode != expect_code:
        print(res.stderr.strip(), file=sys.stderr)
        raise SystemExit(f"FAILED {label}: expected exit {expect_code}, got {res.returncode}")

run_step("1. Gate 1 Blocks Hallucinated SQL (expected exit 1)", [sys.executable, "scripts/validate_sql_catalog.py", "sql/ai_hallucinated_query.sql"], expect_code=1)
run_step("2. Gate 1 Clears Audited SQL (expected exit 0)", [sys.executable, "scripts/validate_sql_catalog.py", "sql/audited_q1_region_query.sql"], expect_code=0)
run_step("3. Gate 2 Golden-Answer, Unit & Period Test (DuckDB 2.0 LTS)", [sys.executable, "scripts/run_golden_tests.py"], expect_code=0)
run_step("4. Gate 3 Rejects Hallucinated Memo (expected exit 1)", [sys.executable, "scripts/audit_narrative_claims.py", "narratives/ai_hallucinated_memo.md"], expect_code=1)
run_step("5. Gate 3 Verifies Audited Memo (expected exit 0)", [sys.executable, "scripts/audit_narrative_claims.py", "narratives/audited_verified_memo.md"], expect_code=0)
run_step("6. Challenge Solution", [sys.executable, "solution/challenge_solution.py"], expect_code=0)

print("\nALL LESSON 32 CHECKS PASSED!")
