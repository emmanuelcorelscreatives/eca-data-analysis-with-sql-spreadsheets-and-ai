-- Lesson 37: indexes speed reads and slow writes.
SET max_parallel_workers_per_gather = 0;

DROP TABLE IF EXISTS orders_write_plain;
DROP TABLE IF EXISTS orders_write_indexed;
CREATE TABLE orders_write_plain (LIKE orders INCLUDING DEFAULTS);
CREATE TABLE orders_write_indexed (LIKE orders INCLUDING DEFAULTS);
CREATE INDEX orders_write_indexed_status_idx ON orders_write_indexed (status);
CREATE INDEX orders_write_indexed_region_idx ON orders_write_indexed (region);
CREATE INDEX orders_write_indexed_date_idx ON orders_write_indexed (order_date);

\timing on
INSERT INTO orders_write_plain
SELECT * FROM orders WHERE order_id <= 200000;
INSERT INTO orders_write_indexed
SELECT * FROM orders WHERE order_id <= 200000;
\timing off

SELECT 'plain' AS table_name, pg_size_pretty(pg_total_relation_size('orders_write_plain')) AS total_size
UNION ALL
SELECT 'indexed', pg_size_pretty(pg_total_relation_size('orders_write_indexed'));
