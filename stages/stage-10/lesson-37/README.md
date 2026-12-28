# Lesson 37: Reading PostgreSQL 19 EXPLAIN (ANALYZE, BUFFERS) Plans & Practical Indexing

**Stage 10: Query Performance, Reproducibility & End-to-End Capstone (2027)**

This lab runs on PostgreSQL 19.0. It builds 800,000 HarborMart orders and 20,000 customers, then reads real `EXPLAIN (ANALYZE, BUFFERS)` plans from the bottom up.

Parallel workers are turned off with `SET max_parallel_workers_per_gather = 0` so each plan stays a single readable tree.

## What You Will Learn
1. **Seq Scan** (`sql/01_seq_scan_baseline_postgres.sql`): returned orders are 4,000 of 800,000 rows. The scan reads the table and removes 796,000 rows by filter.
2. **Index Scan** (`sql/02_index_scan_postgres.sql`): a B-tree index on `status` finds the returned orders and then fetches those rows from the heap.
3. **Bitmap Heap Scan** (`sql/03_bitmap_heap_scan_postgres.sql`): `region = 'East'` matches 200,000 rows. The bitmap index scan collects them, and the heap scan visits pages in order.
4. **Index Only Scan** (`sql/04_index_only_scan_postgres.sql`): `INCLUDE (order_id, net_revenue)` plus `VACUUM` lets the query finish in the index, with Heap Fetches 0.
5. **Joins, sorts, and aggregates** (`sql/05_joins_postgres.sql`): Hash Join, Nested Loop (`loops=21`), Merge Join, Sort, and HashAggregate.
6. **Composite indexes** (`sql/06_composite_column_order_postgres.sql`): the leading column decides which predicate can start the index search.
7. **Partial index** (`sql/07_partial_index_postgres.sql`): `orders_returned_partial_idx` stores only returned orders and is 104 kB.
8. **ANALYZE and stale statistics** (`sql/08_stale_statistics_postgres.sql`): after 40,000 new returned orders, the estimate stays near the old 4,000 while the actual rows are 44,000. `ANALYZE` brings the estimate close to 44,000.
9. **When an index does not help** (`sql/09_when_index_does_not_help_postgres.sql`): `status = 'completed'` is almost every row, so the planner keeps a Seq Scan. `lower(region) = 'east'` cannot use the region index as an Index Cond.
10. **Write cost** (`sql/10_write_cost_postgres.sql`): inserting 200,000 rows is slower when three secondary indexes must be maintained, and the indexed table is larger.

Timings printed by `EXPLAIN` and `\timing` are real, and they change from run to run. Compare node names, estimated rows, actual rows, loops, and buffers.

## Quick Start
```bash
python3 verify_lesson37.py
```

Requires PostgreSQL 19 (`psql`, `createdb`, `dropdb`).

## Challenge
`challenge/` asks you to explain cancelled Web orders before and after a composite index on `(status, channel)`. The solution is in `solution/`.
