# Stage 2, Lesson 8 Mini-Challenge — Verified Solution

## Expected Control Totals
- **Total Orders:** `10`
- **Total Net Revenue:** `$710.00`
- **Total COGS (with `0` fallback for `SKU-OLD-7`):** `$309.00`
- **Total Gross Margin:** `$401.00`
- **Unmapped Exception Queue (`FILTER`):** `1` row (`FS-106`, `SKU-OLD-7`, `$36.00`)
- **Sorted Unique Categories:** `Apparel`, `Electronics`, `Home Goods`, `Office`
- **Reconciliation Variance:** `$0.00`

## Key Calc Formulas
- `sku_name`: `=XLOOKUP(C2, SKU_Master!$A$2:$A$5, SKU_Master!$B$2:$B$5, "UNMAPPED_SKU", 0)`
- `unit_cost`: `=XLOOKUP(C2, SKU_Master!$A$2:$A$5, SKU_Master!$E$2:$E$5, 0, 0)`
- `Regional Revenue`: `=SUMIFS($G$2:$G$11, $D$2:$D$11, A15)`
- `Sorted Categories`: `=SORT(UNIQUE($E$2:$E$11))`
- `Exception Queue`: `=FILTER($A$2:$H$11, $I$2:$I$11="UNMAPPED_SKU")`
