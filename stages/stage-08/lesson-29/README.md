# Stage 8, Lesson 29 — Schema-Aware Prompting & Privacy-First Local AI Workflows

Welcome to **Stage 8: Checked AI-Assisted Analysis in 2027**, Lesson 29 of *Data Analysis 2027: SQL, Spreadsheets & AI*.

## What You Will Build & Verify Live
1. **Schema-Only DDL Context (`sql/01_export_schema_only_ddl.sql`):** Extract exact column names, `DECIMAL(10,2)` types, date bounds, and non-PII categorical domains (`East, North, South, West`; `Mobile, Store, Web`; `Apparel, Electronics, Home, Office`) with **zero customer rows**.
2. **Deterministic PII Redaction & Leak Gate (`scripts/redact_harbormart_pii.py`, `scripts/scan_pii_leaks.py`, `sql/02_verify_redaction_parity.sql`):** Drop `customer_name`, `customer_email`, `customer_phone`, and `street_address`, replace `customer_id` with salted SHA-256 `ANON_...` tokens, prove **0 emails / 0 phones / 0 addresses** in both the redacted CSV and the prompt (vs **250 each** in raw), and verify **`250` orders, `40` distinct customers, `$53,322.25` revenue, `$25,221.84` margin, `$0.00` variance**.
3. **Endpoint-Agnostic Schema-Aware SQL AI + Golden Verification (`scripts/run_schema_aware_prompt.py`, `sql/03_golden_answer_verification.sql`):** Auto-detects a local Ollama server (`http://127.0.0.1:11434/v1`) first or uses any OpenAI-compatible zero-retention endpoint after passing the PII leak gate, then reconciles the AI's generated SQL (`sql/ai_generated_region_summary.sql`) row-for-row against the known-answer golden query (**`$0.00` variance** across all 4 regions).

## Quick Start
```bash
cd stages/stage-08/lesson-29
duckdb -no-agent -c ".read sql/01_export_schema_only_ddl.sql"
python3 scripts/redact_harbormart_pii.py
python3 scripts/scan_pii_leaks.py redacted/harbormart_orders_redacted_l29.csv prompts/schema_aware_prompt.txt
duckdb -no-agent -c ".read sql/02_verify_redaction_parity.sql"
duckdb -no-agent -c ".read sql/ai_generated_region_summary.sql"
duckdb -no-agent -c ".read sql/03_golden_answer_verification.sql"
python3 verify_lesson29.py
```
