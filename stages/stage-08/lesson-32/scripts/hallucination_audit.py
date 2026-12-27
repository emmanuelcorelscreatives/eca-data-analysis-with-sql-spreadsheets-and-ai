#!/usr/bin/env python3
"""Repeatable 3-Gate AI Hallucination Audit Runner (Catalog + Golden Tests + Narrative Audit)."""
import subprocess, sys
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent

print("=========================================================================")
print("  HARBORMART 3-GATE AI HALLUCINATION AUDIT SUITE (STAGE 8 · LESSON 32)")
print("=========================================================================")
for label, script in [
    ("GATE 1: Schema Catalog Validation (DuckDB DESCRIBE & PG19 information_schema)", "scripts/validate_sql_catalog.py"),
    ("GATE 2: Golden-Answer, Unit & Time-Period Regression Test", "scripts/run_golden_tests.py"),
    ("GATE 3: AI Narrative Claim, Unit & Ranking Audit", "scripts/audit_narrative_claims.py"),
]:
    print(f"\n>>> {label}")
    subprocess.run([sys.executable, str(LAB / script)], check=True)
print("\n3-GATE HALLUCINATION AUDIT COMPLETE!")
