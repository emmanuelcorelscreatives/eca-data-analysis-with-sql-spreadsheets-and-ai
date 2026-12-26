-- Lesson 10: DuckDB 2.0.1 LTS PIVOT & GROUP BY Parity Audit
CREATE OR REPLACE TABLE q4_orders AS SELECT * FROM read_csv_auto('raw/harbormart_orders_q4_l10.csv');
CREATE OR REPLACE TABLE jan_orders AS SELECT * FROM read_csv_auto('raw/harbormart_jan_batch_l10.csv');
CREATE OR REPLACE TABLE all_orders AS SELECT * FROM q4_orders UNION ALL SELECT * FROM jan_orders;

SELECT 'Trap 1: Stale Q4 Range (234 rows)' AS audit_case,
  (SELECT COUNT(*) FROM q4_orders) AS pivot_rows,
  (SELECT ROUND(SUM(net_amount), 2) FROM q4_orders) AS pivot_total,
  (SELECT ROUND(SUM(net_amount), 2) FROM all_orders) AS source_total,
  ROUND((SELECT SUM(net_amount) FROM q4_orders) - (SELECT SUM(net_amount) FROM all_orders), 2) AS variance;

SELECT 'Trap 2: Hidden West Filter' AS audit_case,
  COUNT(*) AS visible_rows,
  ROUND(SUM(net_amount), 2) AS filtered_total,
  (SELECT ROUND(SUM(net_amount), 2) FROM all_orders) AS source_total,
  ROUND(SUM(net_amount) - (SELECT SUM(net_amount) FROM all_orders), 2) AS variance
FROM all_orders WHERE region <> 'West';

WITH dirty AS (
  SELECT order_id, region, net_amount::VARCHAR AS raw_net_amount
  FROM read_csv('raw/harbormart_text_typed_trap.csv', header=true, all_varchar=true)
)
SELECT 'Trap 3: Text-Typed net_amount' AS audit_case,
  COUNT(*) AS total_rows,
  COUNT(*) FILTER (WHERE TRY_CAST(raw_net_amount AS DOUBLE) IS NULL) AS text_typed_rows,
  ROUND(SUM(TRY_CAST(raw_net_amount AS DOUBLE)), 2) AS sum_if_text_ignored
FROM dirty;

SELECT COALESCE(region, 'TOTAL_RESULT') AS region, COUNT(*) AS orders,
  ROUND(SUM(net_amount), 2) AS revenue, ROUND(SUM(gross_margin), 2) AS gross_margin
FROM all_orders GROUP BY ROLLUP(region) ORDER BY region IS NULL, region;

PIVOT all_orders ON channel USING ROUND(SUM(net_amount), 2) GROUP BY region ORDER BY region;
