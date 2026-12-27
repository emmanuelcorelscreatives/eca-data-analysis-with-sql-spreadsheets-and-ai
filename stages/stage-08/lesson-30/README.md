# Lesson 30: Generating & Auditing Spreadsheet Formulas, Power Query (`@get-data`) & `=PY()` Snippets

**Stage 8: Checked AI-Assisted Analysis in 2027**

## What You Will Learn
AI assistants can draft `SUMIFS`, `XLOOKUP`, Power Query M (`@get-data`), and Excel `=PY()` snippets in seconds—and silently introduce subtle bugs that produce clean-looking wrong totals. In this hands-on lab, you will:
1. Reproduce **4 real silent AI formula traps** inside a live HarborMart Q1 2027 workbook recalculated by LibreOffice Calc:
   - **Unanchored ranges** (`J2:J121` drifting when dragged down)
   - **Text-stored currency** (`"$189.00"`) and **untrimmed region names** (`" East "`) silently ignored by `SUMIFS`
   - **Unwrapped lookups** on retired SKUs (`SKU-999`) returning `#N/A`
   - **Off-by-one inclusive date boundaries** (`<= DATE(2027,1,31)`) silently dropping January 31 afternoon/evening timestamps
2. Fix every trap with `$`-locked ranges, `TRIM`, `VALUE(SUBSTITUTE(...))`, `IFERROR` + explicit `MISSING_SKU` quarantine, and half-open `< DATE(2027,2,1)` date logic.
3. Audit AI-generated **Power Query M (`@get-data`)** and **Excel `=PY()`** code line by line, and verify the exact equivalent pandas logic locally to `$0.00` variance.

## Quick Start
```bash
python3 verify_lesson30.py
```
