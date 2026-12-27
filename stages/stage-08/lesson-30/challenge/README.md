# Lesson 30 Challenge: Catch & Fix a February Off-By-One + Channel Audit Trap

## Your Mission
Using `data/harbormart_orders_messy_l30.csv`, write a Python verification script (`solution/challenge_solution.py`) that:
1. Cleans `region` whitespace and strips `$` from text-stored `net_revenue_raw` values (asserting 0 NaNs).
2. Computes **February 2027** revenue using a **half-open date interval** (`>= 2027-02-01` and `< 2027-03-01`) and compares it against the broken inclusive `<= "2027-02-28"` filter to expose any silent timestamp drops.
3. Computes total revenue by `channel` (`Mobile`, `Store`, `Web`) and verifies that `Jan_2027 + Feb_2027 == Total_Revenue` to `$0.00` variance.
