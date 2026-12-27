# Lesson 23 Mini-Challenge Solution

Run `psql -d harbormart -f solution/challenge_solution.sql`.

Expected `Online` channel monthly running total reconciles to `$17,823.76` across its active months, with `LAG()` returning `NULL` on the first month and exact month-over-month dollar deltas thereafter.
