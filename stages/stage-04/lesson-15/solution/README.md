# Lesson 15 Mini-Challenge Solution

Run `psql -d harbormart -f solution/challenge_solution.sql` from the `lesson-15` folder.

## Expected Output (249 Orders · $45,095.24 Control Total)
| margin_band | orders | revenue | order_share_pct |
|---|---:|---:|---:|
| High Margin (>= 60%) | 80 | 24,213.13 | 32.13 |
| Healthy (40-59.99%) | 96 | 14,883.03 | 38.55 |
| Watch (< 40%) | 70 | 5,999.08 | 28.11 |
| No Revenue | 3 | 0.00 | 1.20 |
