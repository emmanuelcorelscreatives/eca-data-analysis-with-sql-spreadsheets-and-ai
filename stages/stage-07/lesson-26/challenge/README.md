# Lesson 26 Mini-Challenge — Zero-ETL Category Audit Over Live PostgreSQL 19 ATTACH

Using DuckDB 2.0.1 LTS with `ATTACH 'dbname=harbormart host=/var/run/postgresql' AS pg (TYPE POSTGRES, READ_ONLY);`:
1. Query `pg.lesson26.orders` directly (zero CSV export).
2. Group by `category` and compute `orders`, `null_region_orders` using `COUNT(*) FILTER (WHERE region IS NULL)`, `net_rev`, and `gross_margin`.
3. Add window totals verifying `249` total orders, `10` total NULL-region orders, `$45,095.24` net revenue, and `$25,136.24` gross margin.
