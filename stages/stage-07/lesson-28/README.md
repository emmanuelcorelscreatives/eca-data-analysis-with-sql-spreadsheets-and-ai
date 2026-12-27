# Stage 7, Lesson 28 — Fair Period Comparisons, Correlation vs Causation & Communicating Uncertainty

Welcome to the Stage 7 finale lab for **Lesson 28** of *Data Analysis 2027: SQL, Spreadsheets & AI*.

## What You Will Prove Live in DuckDB 2.0 LTS
1. **Fair Period Comparisons (`sql/01_fair_period_comparisons.sql`):** Across 77 daily sales rows (Jan 2026: 31d / 14 weekend days; Feb 2026: 28d / 12 weekend days; Mar 2026: 18d partial / 7 weekend days), raw month totals show fake drops of **`-8.04%`** in February and **`-35.00%`** in March. Dividing by active days recovers positive daily run-rate growth (**`+1.81%`** Feb, **`+1.11%`** Mar), and weighting by a fixed `4/7` Weekday + `3/7` Weekend mix exposes the true underlying growth (**`+2.85%`** Feb, **`+2.89%`** Mar).
2. **Correlation vs Causation (`sql/02_correlation_vs_causation.sql`):** Across 120 daily rows, `CORR(iced_coffee_sales, sunscreen_sales)` is a deceptive **`+0.9495`**. Checking the confounder (`avg_temp_c`) reveals `r = +0.9652` with iced coffee and `r = +0.9724` with sunscreen. Stratifying by `temp_band` collapses the correlation to **`0.15`–`0.35`** inside every band.
3. **Communicating Uncertainty (`sql/03_uncertainty_and_confidence_intervals.sql`):** Across 4,080 promo A/B rows, `Pilot_Small` (`n = 40/arm`) shows a headline **`+7.50 pp`** lift whose 95% CI is **`[-11.08 pp, +26.08 pp]`** (`INCONCLUSIVE_CROSSES_ZERO`). `Scale_Large` (`n = 2,000/arm`) shows a smaller **`+4.00 pp`** lift whose 95% CI is **`[+1.44 pp, +6.56 pp]`** (`STATISTICALLY_CLEAR_WIN`).

## Quick Start
```bash
cd stages/stage-07/lesson-28
duckdb -no-agent -c ".read sql/01_fair_period_comparisons.sql"
duckdb -no-agent -c ".read sql/02_correlation_vs_causation.sql"
duckdb -no-agent -c ".read sql/03_uncertainty_and_confidence_intervals.sql"
duckdb -no-agent -c ".read solution/challenge_solution.sql"
python3 verify_lesson28.py
```
