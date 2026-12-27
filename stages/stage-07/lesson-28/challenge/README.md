# Lesson 28 Mini-Challenge: Like-for-Like MTD Orders & Per-Arm 95% Confidence Intervals

## Your Task
Using DuckDB 2.0 LTS:
1. **Part A — Like-for-Like MTD (Days 1–18):** Query `raw/harbormart_daily_sales_l28.csv` with `WHERE day_of_month <= 18` to compare `mtd_days`, `mtd_orders`, `mtd_revenue`, and `mtd_avg_daily_rev` across Jan, Feb, and Mar 2026.
2. **Part B — Per-Arm 95% Confidence Intervals:** Query `raw/harbormart_promo_ab_l28.csv` grouped by `experiment_name, arm` to compute `n`, `rate_pct`, `half_width_pp` (`1.96 * SQRT(p*(1-p)/n)`), `ci95_low_pct`, and `ci95_high_pct`.

Compare your SQL with `solution/challenge_solution.sql`, then run `python3 verify_lesson28.py`.
