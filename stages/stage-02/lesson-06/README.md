# Stage 2, Lesson 6: Profiling & Cleaning Messy Retail Exports (Text, Categories, Dates & Numeric Strings)

**Course:** Data Analysis 2027: SQL, Spreadsheets & AI  
**Instructor:** Emmanuel Corels (Emmanuel Corels Academy)

## What You Build in This Lesson
1. **Profile Before Cleaning (`raw/harbormart_messy_export.csv` & `.xlsx`):** Catch the silent `SUM()` failure where 64 text-formatted amounts (`"$1,245.50"`, `" 89.00 "`, `"120.00-"`) are ignored, dropping **$23,935.00** with zero error message.
2. **Keep Raw Untouched -> Clean Into a New Layer (`harbormart_clean_l06.xlsx`):**
   - Strip Unicode non-breaking spaces (`UNICHAR(160)`) before `CLEAN()` and `TRIM()`.
   - Standardize **20 raw category variants** into **4 canonical categories** using `Category_Map` + `INDEX/MATCH`.
   - Normalize **3 mixed date formats** (`YYYY-MM-DD`, `MM/DD/YYYY`, `DD-Mon-YYYY`) into real ISO `YYYY-MM-DD` dates.
   - Repair currency, comma, padded whitespace, and accounting trailing-minus (`"120.00-"` -> `-120.00`) numeric strings.
3. **Dual-Tool Control-Total Reconciliation (`sql/l06_duckdb_cleaning_audit.sql` & `verify_lesson06.py`):**
   - Proves **250 raw rows == 250 clean rows** (zero lost rows).
   - Reconciles **Naive Raw SUM ($80,008.50)** vs **Reconciled Clean SUM ($103,943.50)** and **$23,935.00 recovered gap** across LibreOffice Calc 26.8.3.1 and DuckDB 2.0.1 LTS down to the exact cent.

## Quick Verification
```bash
cd stages/stage-02/lesson-06
python3 verify_lesson06.py
duckdb < sql/l06_duckdb_cleaning_audit.sql
```

## Included Files
- `raw/harbormart_messy_export.csv` & `raw/harbormart_messy_export.xlsx` — Untouched messy retail export (250 rows)
- `harbormart_clean_l06.xlsx` — Completed workbook (`Raw_Export`, `Category_Map`, `Clean_Export`, `Reconciliation`)
- `sql/l06_duckdb_cleaning_audit.sql` — DuckDB 2.0.1 LTS profiling & cleaning audit
- `verify_lesson06.py` — Automated Calc-vs-DuckDB penny-exact reconciliation script
- `challenge/` & `solution/` — Stage 2 Lesson 6 mini-challenge and reference solution
- `Lesson_06_Cheat_Sheet.pdf` — 1-page quick-reference PDF cheat sheet
