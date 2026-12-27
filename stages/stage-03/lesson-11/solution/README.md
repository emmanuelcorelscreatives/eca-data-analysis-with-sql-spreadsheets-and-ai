# Lesson 11 Mini-Challenge Solution

Run from stages/stage-03/lesson-11/:
    duckdb < solution/verify_challenge.sql

- **Q4 Weighted CSAT:** Shipping 92.84% vs Technical 90.82% — true relative difference is only **+2.22%** (+2.02 percentage points).
- **Truncated Y-axis at 90%:** visual heights 2.84 vs 0.82 make Shipping look **+246.34% taller** (a 3.46x bar!), producing a **Lie Factor of 110.8x**!
- **Monthly Tickets:** 2026-10 = 455, 2026-11 = 470, 2026-12 = 505, 2027-01 = 134 (PARTIAL_MTD). The apparent -73.5% drop is an apples-to-oranges partial-month trap; plot 2027-01 dashed with an explicit partial-period annotation.
