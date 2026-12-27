# Lesson 21 Mini-Challenge Solution

Run `psql -d harbormart -f solution/challenge_solution.sql`.

Expected 2-row scorecard from `lesson21.v_orders_reconciled`:
- `Multi-Parcel Orders`: `24` orders | `$19,199.55` revenue | `$568.00` shipping
- `Single-Parcel Orders`: `225` orders | `$25,895.69` revenue | `$2,250.00` shipping
- Combined control totals: `249` orders | `$45,095.24` revenue | `$2,818.00` shipping (`$0.00` variance)
