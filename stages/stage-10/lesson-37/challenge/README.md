# Lesson 37 challenge: cancelled Web orders

Start from a reset lab, then run the lesson scripts through `sql/07_partial_index_postgres.sql` so the earlier indexes exist. Do not run the stale-statistics insert first.

The question: for cancelled Web orders, which plan does PostgreSQL choose, and does a composite index on `(status, channel)` change it?

1. `SET max_parallel_workers_per_gather = 0;`
2. `EXPLAIN (ANALYZE, BUFFERS)` for:

```sql
SELECT order_id, net_revenue
FROM orders
WHERE status = 'cancelled' AND channel = 'Web';
```

3. Create `orders_status_channel_idx` on `orders (status, channel)`.
4. Run `ANALYZE orders;` and explain the same query again.
5. Write down the node names, the estimated rows, the actual rows, and whether the channel test is an Index Cond or a Filter.

The solution is in `solution/`.
