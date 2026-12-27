# Lesson 34 Challenge: Audit the June 2027 Refresh

`challenge/june_2027_month3_refresh.csv` is the next monthly file. It has its own problems:

- the revenue column is named `net_amount`
- money uses a decimal comma and a dot thousands separator, for example `1.168,82`
- two late May rows
- two duplicate order IDs inside the file
- one blank `net_amount`

Build an exception table that explains every problem, keep rejected rows instead of dropping them silently, accept and flag the late rows, and reconcile accepted + rejected = raw rows.

Do not change the May result in `harbormart_orders`. Write `challenge/june_exceptions.csv` and `challenge/june_accepted.csv`.
