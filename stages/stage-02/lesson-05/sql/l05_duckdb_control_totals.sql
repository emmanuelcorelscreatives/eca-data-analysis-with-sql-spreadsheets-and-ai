-- Stage 2, Lesson 5: DuckDB 2.0.1 LTS control totals for the HarborMart spreadsheet cross-check.
-- Run from stages/stage-02/lesson-05/:
--   duckdb -c ".read sql/l05_duckdb_control_totals.sql"

SELECT
    count(*) AS orders,
    round(sum(order_total), 2) AS net,
    round(sum(order_total) * 0.0825, 2) AS tax,
    round(sum(order_total) * 1.0825, 2) AS gross
FROM 'working/orders_enriched.parquet';

SELECT
    channel,
    count(*) AS orders,
    round(sum(order_total), 2) AS net
FROM 'working/orders_enriched.parquet'
GROUP BY channel
ORDER BY channel;
