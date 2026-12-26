# Stage 2, Lesson 6 Mini-Challenge: Clean & Reconcile the HarborMart Export

## Your Goal
Start from `harbormart_messy_export.xlsx` (or `harbormart_messy_export.csv`) and build a clean, auditable workbook without modifying a single cell on `Raw_Export`.

## Requirements
1. Profile `Raw_Export` with `COUNTA` vs `COUNT` to prove how many rows naive `SUM(F2:F251)` skips.
2. Create a `Category_Map` sheet mapping all normalized variants to the 4 canonical categories: `Electronics`, `Home & Kitchen`, `Office Supplies`, `Apparel`.
3. Create a `Clean_Export` sheet using formulas to:
   - Replace Unicode non-breaking spaces (`UNICHAR(160)`) and trim/clean `store_city_raw` and `sku_name_raw`.
   - Standardize `category_raw` via `INDEX/MATCH` against `Category_Map`.
   - Normalize all 3 mixed date formats to ISO `YYYY-MM-DD`.
   - Convert currency, comma, padded, and trailing-minus numeric strings into real numbers.
4. Build a `Reconciliation` sheet confirming:
   - **250 raw rows == 250 clean rows** (0 lost)
   - **Naive Raw SUM:** `$80,008.50`
   - **Reconciled Clean SUM:** `$103,943.50`
   - **Missing Dollar Gap Recovered:** `$23,935.00`

Compare your result with `../solution/harbormart_clean_l06.xlsx` or run `python3 ../verify_lesson06.py`.
