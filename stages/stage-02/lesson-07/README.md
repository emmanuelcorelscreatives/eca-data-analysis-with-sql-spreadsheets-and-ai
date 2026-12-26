# Stage 2, Lesson 7: Duplicates, Missing Values, Outliers & Reconciliation Controls

Part of **Data Analysis 2027: SQL, Spreadsheets & AI** by **Emmanuel Corels**.

Reconciles 260 raw HarborMart Q4 order rows ($66,461.72) down to 234 clean reporting rows ($40,495.24) with $0.00 variance across LibreOffice Calc 26.8.3.1 and DuckDB 2.0.1 LTS.

## Run Verification
    duckdb < sql/l07_duckdb_reconciliation.sql
    python3 verify_lesson07.py
