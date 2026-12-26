-- Lesson 10 Mini-Challenge Solution (DuckDB 2.0.1 LTS)
WITH raw_ship AS (
  SELECT shipment_id, ship_date, region, mode, freight_cost AS raw_cost,
    TRY_CAST(REPLACE(REPLACE(freight_cost, '$', ''), ' USD', '') AS DOUBLE) AS clean_cost
  FROM read_csv('../challenge/warehouse_shipments_l10.csv', header=true, all_varchar=true)
)
SELECT COUNT(*) AS total_shipments,
  COUNT(*) FILTER (WHERE TRY_CAST(raw_cost AS DOUBLE) IS NULL) AS text_typed_rows,
  ROUND(SUM(clean_cost), 2) AS reconciled_freight_total,
  COUNT(DISTINCT region) AS distinct_regions
FROM raw_ship;

WITH clean_ship AS (
  SELECT region, mode,
    TRY_CAST(REPLACE(REPLACE(freight_cost, '$', ''), ' USD', '') AS DOUBLE) AS clean_cost
  FROM read_csv('../challenge/warehouse_shipments_l10.csv', header=true, all_varchar=true)
)
PIVOT clean_ship ON mode USING ROUND(SUM(clean_cost), 2) GROUP BY region ORDER BY region;
