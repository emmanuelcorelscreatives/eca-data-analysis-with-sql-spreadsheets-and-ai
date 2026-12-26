-- Lesson 7 Mini-Challenge Solution (DuckDB 2.0.1 LTS)
.mode box
WITH raw AS (
  SELECT row_number() OVER () AS rn, order_id, updated_at,
         NULLIF(TRIM(region),'') AS region,
         CAST(units AS INT) AS units,
         CAST(unit_price AS DECIMAL(10,2)) AS unit_price,
         COALESCE(TRY_CAST(NULLIF(TRIM(discount_pct),'') AS DECIMAL(6,4)), 0.00) AS disc,
         TRY_CAST(NULLIF(TRIM(net_amount),'') AS DECIMAL(12,2)) AS net_amount,
         status
  FROM read_csv('../challenge/harbormart_mini_challenge_l07.csv', all_varchar=true, header=true)
),
flagged AS (
  SELECT *, ROUND(units * unit_price * (1 - disc), 2) AS expected_net,
    CASE
      WHEN COUNT(*) OVER (PARTITION BY order_id, updated_at, status ORDER BY rn ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) > 1 THEN 'EXACT_DUP'
      WHEN updated_at < MAX(updated_at) OVER (PARTITION BY order_id) THEN 'NEAR_DUP_STALE'
      ELSE 'UNIQUE_LATEST'
    END AS dup_status
  FROM raw
),
triaged AS (
  SELECT *, COALESCE(region, 'Unknown') AS region_clean,
    CASE
      WHEN dup_status <> 'UNIQUE_LATEST' THEN dup_status
      WHEN net_amount IS NULL THEN 'QUARANTINE_MISSING_NET'
      WHEN ABS(net_amount - expected_net) > 0.02 THEN 'QUARANTINE_OUTLIER'
      ELSE 'CLEAN_KEEP'
    END AS disposition
  FROM flagged
)
SELECT disposition, COUNT(*) AS rows, ROUND(COALESCE(SUM(net_amount),0), 2) AS dollars
FROM triaged GROUP BY disposition ORDER BY disposition;
