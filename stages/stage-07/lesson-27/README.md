# Stage 7, Lesson 27 — Distributions, Mean vs Median, Segmentation & Simpson's Paradox

Welcome to the hands-on lab for **Lesson 27** of *Data Analysis 2027: SQL, Spreadsheets & AI*.

## What You Will Prove Live in DuckDB 2.0 LTS
1. **Why the Mean Misleads on Right-Skewed Data (`sql/01_distributions_mean_vs_median.sql`):** Across 300 HarborMart orders, just **15 Enterprise whale orders (5.0% of volume, 73.95% of revenue)** pull the headline Mean Order Value to **`$253.74`**, which is **`3.60x`** the true Median of **`$70.50`** (IQR **`$27.93`**, P25 **`$57.79`**, P75 **`$85.72`**).
2. **Segmentation & Tukey IQR Outlier Fencing (`sql/02_segmentation_and_outliers.sql`):** Grouping by `customer_segment` restores symmetric, trustworthy distributions (`Consumer`: Mean **`$69.58`** vs Median **`$69.40`**, ratio **`1.00x`**; `Enterprise`: Mean **`$3,752.90`** vs Median **`$3,480.50`**, ratio **`1.08x`**). Computing the Tukey IQR upper fence (`Q3 + 1.5 * IQR = $127.62`) isolates all 15 whales plus 1 high retail order.
3. **Simpson's Paradox & Mix-Adjusted Rates (`sql/03_simpsons_paradox_checkout.sql`):** Across 2,000 checkout A/B sessions, `New_Checkout` beats `Old_Checkout` by **`+5.00 pp`** on **Desktop** (`45.0%` vs `40.0%`) **AND** by **`+5.00 pp`** on **Mobile** (`20.0%` vs `15.0%`), yet appears to lose by **`-10.00 pp`** overall (`25.0%` vs `35.0%`) because `New_Checkout` received **80% Mobile traffic** vs **20% Mobile** for `Old_Checkout`. Standardizing both variants to the combined 50/50 traffic mix recovers the true **`+5.00 pp`** lift (`32.5%` vs `27.5%`).

## Quick Start
```bash
cd stages/stage-07/lesson-27
duckdb -no-agent -c ".read sql/01_distributions_mean_vs_median.sql"
duckdb -no-agent -c ".read sql/02_segmentation_and_outliers.sql"
duckdb -no-agent -c ".read sql/03_simpsons_paradox_checkout.sql"
duckdb -no-agent -c ".read solution/challenge_solution.sql"
python3 verify_lesson27.py
```

## Included Files
- `raw/harbormart_orders_l27.csv` — 300 HarborMart orders (285 Consumer + 15 Enterprise whales)
- `raw/harbormart_checkout_ab_l27.csv` — 2,000 checkout A/B test sessions (Desktop & Mobile)
- `sql/01_distributions_mean_vs_median.sql` — Mean vs Median, quartiles, IQR, P90/P95, and bucket shares
- `sql/02_segmentation_and_outliers.sql` — Segment-level distributions and Tukey IQR upper fence
- `sql/03_simpsons_paradox_checkout.sql` — Naive aggregate vs segmented rates vs mix-adjusted conversion
- `challenge/README.md` & `solution/challenge_solution.sql` — Channel skew audit & traffic-mix proof
- `verify_lesson27.py` — Automated verification script checking all exact control numbers
- `Lesson_27_Cheat_Sheet.pdf` — Printable one-page reference card
