# Stage 1 Finale, Lesson 4: Data Privacy, Raw-vs-Working Folders & First End-to-End Check

**Course:** Data Analysis 2027: SQL, Spreadsheets & AI  
**Instructor:** Emmanuel Corels (Emmanuel Corels Academy)

## What You Will Build
- A read-only `raw/` archive protected by `chmod 444` and a `SHA256SUMS` fingerprint.
- A de-identified `working/` copy: 16-character SHA-256 `customer_token`, email domain only, and no names, phones, street addresses, or payment tokens.
- Repeatable masking scripts for **PostgreSQL 19** (`sql/l04_setup_and_mask.sql`) and **DuckDB 2.0.1 LTS** (`sql/l04_duckdb_mask_and_export.sql`).
- One end-to-end check, `verify_stage1_e2e.sh`, that confirms the raw checksum is unchanged, `working/` and `outputs/` contain zero PII patterns, and PostgreSQL 19, DuckDB 2.0.1 LTS, and LibreOffice Calc agree on **1,000 orders** and **$212,471.00**.
- The Stage 1 Finale mini-challenge in `challenge/` with the verified solution in `solution/`.

## Quick Verification
```bash
cd stages/stage-01/lesson-04
bash verify_stage1_e2e.sh
bash solution/verify_challenge.sh
```

Expected:
- `END-TO-END CHECK PASSED: 0 PII leaks | 3/3 tools agree on 1000|212471.00`
- `CHALLENGE SOLUTION VERIFIED: 0 PII leaks | 5 unique returns | 378.50 control total`

## Files
- `Lesson_04_Cheat_Sheet.pdf` — 1-page Stage 1 Finale privacy, folder, and end-to-end checklist
- `raw/customers_raw.csv` — Synthetic HarborMart customer export with emails, phones, street addresses, and payment tokens
- `raw/orders.csv`, `raw/order_items.csv` — HarborMart order files used for the control total
- `working/customers_safe.csv` — Masked customer working file
- `working/orders_enriched.parquet` — Privacy-safe enriched orders
- `outputs/stage1_summary.csv` and `outputs/stage1_e2e_summary.xlsx` — Channel summary and Calc reconciliation workbook
- `challenge/` — Stage 1 Finale mini-challenge (`challenge/raw/returns_raw.csv`)
- `solution/` — Verified mini-challenge solution
