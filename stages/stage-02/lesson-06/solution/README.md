# Stage 2, Lesson 6 Mini-Challenge — Reference Solution

`harbormart_clean_l06.xlsx` contains the verified 4-tab solution:
- `Raw_Export` — Untouched 250-row source export
- `Category_Map` — 7 normalized keys -> 4 canonical categories
- `Clean_Export` — Formula-driven text, category, ISO date, and numeric string cleaning
- `Reconciliation` — Control totals matching DuckDB 2.0.1 LTS to the exact cent:
  - Total rows: `250` (0 lost)
  - Valid ISO dates: `250 / 250`
  - Naive Raw SUM: `$80,008.50` (64 text rows skipped)
  - Reconciled Clean SUM: `$103,943.50` (`+$23,935.00` recovered)
  - Electronics: `63` orders (`$41,402.00`) | Home & Kitchen: `63` orders (`$25,755.00`) | Office Supplies: `62` orders (`$21,753.00`) | Apparel: `62` orders (`$15,033.50`)
