-- Stage 7, Lesson 25: Why Columnar Parquet (ZSTD) Beats Row-Oriented CSV
-- Builds 50,000 synthetic HarborMart event rows into bench/ as CSV (4.8 MB) vs ZSTD Parquet (92 KB)

CREATE OR REPLACE TEMP TABLE bench_50k AS
SELECT
    i AS event_id,
    DATE '2026-10-01' + CAST(i % 180 AS INT) AS event_date,
    CASE i % 5 WHEN 0 THEN 'Electronics' WHEN 1 THEN 'Office' WHEN 2 THEN 'Home Goods' WHEN 3 THEN 'Apparel' ELSE 'Smart Home' END AS category,
    CASE i % 3 WHEN 0 THEN 'Online' WHEN 1 THEN 'Store' ELSE 'Wholesale' END AS channel,
    ROUND(25.0 + (i % 200) * 1.35, 2) AS net_amount,
    'payload_metadata_padding_for_row_width_' || CAST(i % 1000 AS VARCHAR) || '_harbormart_2027' AS extra_payload
FROM range(50000) t(i);

COPY bench_50k TO 'bench/harbormart_events_50k.csv' (HEADER, DELIMITER ',');
COPY bench_50k TO 'bench/harbormart_events_50k.parquet' (FORMAT PARQUET, COMPRESSION ZSTD);

-- Columnar projection pushdown: reads ONLY category and net_amount, skipping extra_payload completely!
SELECT
    category,
    COUNT(*) AS events,
    ROUND(SUM(net_amount), 2) AS total_amount
FROM read_parquet('bench/harbormart_events_50k.parquet')
GROUP BY category
ORDER BY total_amount DESC;
