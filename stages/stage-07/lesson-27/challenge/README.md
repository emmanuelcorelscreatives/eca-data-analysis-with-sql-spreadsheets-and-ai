# Lesson 27 Mini-Challenge: Channel Skew Audit & Traffic-Mix Proof

## Your Task
Using DuckDB 2.0 LTS against `raw/harbormart_orders_l27.csv` and `raw/harbormart_checkout_ab_l27.csv`:

1. **Part A — Channel Skew Audit:** Group `harbormart_orders_l27.csv` by `channel` (`Web`, `Mobile`, `Store`) and compute:
   - `order_count`, `mean_order`, `median_order`, `mean_to_median_ratio`, `p90_order`, and `iqr`
   - Add a `skew_flag` column: `'WHALE_SKEWED'` when `mean_to_median_ratio > 1.50`, else `'BALANCED'`.
2. **Part B — Traffic-Mix Proof:** Group `harbormart_checkout_ab_l27.csv` by `variant` and calculate `desktop_sessions`, `mobile_sessions`, and `mobile_share_pct` to prove why the unsegmented checkout average reverses sign.

## Expected Findings
- `Web` (`5.75x` ratio) and `Store` (`3.47x` ratio) are `WHALE_SKEWED`; `Mobile` (`1.00x` ratio, Mean `$68.64` vs Median `$68.41`) is `BALANCED`.
- `Old_Checkout` received `20.0%` Mobile traffic vs `80.0%` Mobile traffic for `New_Checkout`.

Compare your query with `solution/challenge_solution.sql` when done.
