# Lesson 32: Catching AI Hallucinations: Golden Tests, Fabricated Columns & Narrative Audits

**Stage 8 Finale: Checked AI-Assisted Analysis in 2027**

## What You Will Learn
AI models do not only make syntax errors—they confidently invent column names, hallucinate dollar totals, mix decimal vs percentage units by 100x, cite the wrong quarter, and reverse rankings in executive summaries. In this Stage 8 finale lab, you will build a repeatable **3-Gate Hallucination Audit Suite** backed by **DuckDB 2.0 LTS** and **PostgreSQL 19**:
1. **Gate 1 — Schema Catalog Validator (`scripts/validate_sql_catalog.py`):** Cross-checks AI SQL against real DuckDB `DESCRIBE` and PostgreSQL `information_schema.columns` BEFORE running it—blocking fabricated `harbormart_q1_summary`, `net_sales_usd`, and `profit_margin_pct`.
2. **Gate 2 — Automated Golden-Answer, Unit & Period Test (`scripts/run_golden_tests.py`):** Verifies every region's orders, revenue (`$59,750.85` total), gross margin (`$28,227.75`), percentage-point units (`47.24%`), and `2027-01-01..2027-03-31` boundaries against `golden/expected_q1_2027.json`.
3. **Gate 3 — AI Narrative Claim Auditor (`scripts/audit_narrative_claims.py`):** Parses every dollar figure, percentage, quarter label, and top-region claim from executive memos—catching all 4 seeded hallucinations in `ai_hallucinated_memo.md` and clearing `audited_verified_memo.md`.

> *Transparency note:* `ai_hallucinated_query.sql`, `ai_hallucinated_memo.md`, and `challenge_ai_channel_memo.md` are deliberately seeded examples (explicitly labeled as such) so every student reproduces the exact same audit assertions deterministically.

## Quick Start
```bash
python3 verify_lesson32.py
```
