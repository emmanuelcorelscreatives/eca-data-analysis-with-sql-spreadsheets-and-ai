# Lesson 24 (Project 2) Solution

Run `psql -d harbormart -f solution/project2_solution.sql`.

Both segments (`B2B` and `Consumer`) reconcile via `SUM(...) OVER ()` to HarborMart's exact `$45,095.24` net revenue and `$25,136.24` gross margin with `$0.00` variance.
