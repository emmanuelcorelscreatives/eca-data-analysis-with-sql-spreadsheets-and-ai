# Lesson 26 Mini-Challenge Solution

Run `duckdb -no-agent -c ".read solution/challenge_solution.sql"`.

Queries `pg.lesson26.orders` live over `READ_ONLY` `ATTACH`, returning all 5 HarborMart categories reconciled via window totals to `249` orders, `10` NULL-region orders, and `$45,095.24` revenue.
