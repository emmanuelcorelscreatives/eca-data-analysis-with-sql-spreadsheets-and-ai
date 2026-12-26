# Stage 2, Lesson 7 Mini-Challenge: Audit & Reconcile an 8-Row Export

Open harbormart_mini_challenge_l07.csv (8 raw rows, $22,196.00 naive sum).

## Your Tasks
1. Flag the 1 exact duplicate (CH-901) and 1 stale near-duplicate (CH-902 pending).
2. Triage missing values: CH-903 blank discount_pct -> 0.00, blank region -> Unknown; CH-904 blank net_amount -> Quarantine.
3. Triage outliers with unit math: CH-905 ($17,500.00) -> Quarantine; CH-906 ($3,600.00) -> Keep.
4. Build a Row & Dollar Reconciliation Bridge proving Variance = 0 and $0.00.
