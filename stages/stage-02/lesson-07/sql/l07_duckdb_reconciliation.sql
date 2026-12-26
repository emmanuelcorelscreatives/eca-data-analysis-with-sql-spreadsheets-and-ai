-- Data Analysis 2027 — Stage 2, Lesson 7
-- HarborMart Q4 Duplicates, Missing Values, Outliers & Reconciliation Controls
-- Engine: DuckDB 2.0.1 LTS
.mode box

CREATE OR REPLACE TEMP VIEW raw_orders AS
SELECT
  row_number() OVER () AS raw_row_num,
  order_id, order_date, updated_at, customer_id,
  NULLIF(TRIM(customer_segment), '') AS customer_segment,
  NULLIF(TRIM(region), '') AS region,
  category,
  CAST(units AS INTEGER) AS units,
  CAST(unit_price AS DECIMAL(10,2)) AS unit_price,
  TRY_CAST(NULLIF(TRIM(discount_pct), '') AS DECIMAL(6,4)) AS discount_pct,
  TRY_CAST(NULLIF(TRIM(net_amount), '') AS DECIMAL(12,2)) AS net_amount,
  status
FROM read_csv('raw/harbormart_orders_l07_raw.csv', all_varchar=true, header=true);

CREATE OR REPLACE TEMP VIEW dedup_flagged AS
SELECT
  *,
  CASE
    WHEN COUNT(*) OVER (
      PARTITION BY order_id, updated_at, status
      ORDER BY raw_row_num
      ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) > 1 THEN 'EXACT_DUP'
    WHEN updated_at < MAX(updated_at) OVER (PARTITION BY order_id) THEN 'NEAR_DUP_STALE'
    ELSE 'UNIQUE_LATEST'
  END AS dup_status
FROM raw_orders;

CREATE OR REPLACE TEMP VIEW iqr_bounds AS
WITH q AS (
  SELECT
    ROUND(PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY net_amount), 2) AS q1,
    ROUND(PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY net_amount), 2) AS q3
  FROM dedup_flagged
  WHERE dup_status = 'UNIQUE_LATEST' AND net_amount IS NOT NULL
)
SELECT q1, q3, ROUND(q3 + 1.5 * (q3 - q1), 2) AS upper_fence FROM q;

CREATE OR REPLACE TEMP VIEW audited AS
SELECT
  d.order_id, d.order_date, d.updated_at, d.customer_id,
  COALESCE(d.customer_segment, 'Unknown') AS customer_segment_clean,
  COALESCE(d.region, 'Unknown') AS region_clean,
  d.category, d.units, d.unit_price,
  COALESCE(d.discount_pct, 0.00) AS discount_clean,
  d.net_amount,
  ROUND(d.units * d.unit_price * (1 - COALESCE(d.discount_pct, 0.00)), 2) AS expected_net,
  d.dup_status, b.upper_fence,
  CASE
    WHEN d.dup_status <> 'UNIQUE_LATEST' THEN d.dup_status
    WHEN d.net_amount IS NULL THEN 'QUARANTINE_MISSING_NET'
    WHEN d.net_amount > b.upper_fence
         AND ABS(d.net_amount - ROUND(d.units * d.unit_price * (1 - COALESCE(d.discount_pct, 0.00)), 2)) > 0.02
      THEN 'QUARANTINE_OUTLIER'
    ELSE 'CLEAN_KEEP'
  END AS row_disposition,
  CASE
    WHEN d.dup_status = 'UNIQUE_LATEST'
         AND d.net_amount IS NOT NULL
         AND d.net_amount > b.upper_fence
         AND ABS(d.net_amount - ROUND(d.units * d.unit_price * (1 - COALESCE(d.discount_pct, 0.00)), 2)) <= 0.02
      THEN 'VERIFIED_BULK_KEEP'
    ELSE 'NORMAL'
  END AS outlier_status
FROM dedup_flagged d
CROSS JOIN iqr_bounds b;

SELECT '=== 1. IQR OUTLIER FENCE ===' AS section;
SELECT q1, q3, ROUND(q3 - q1, 2) AS iqr, upper_fence FROM iqr_bounds;

SELECT '=== 2. HIGH-VALUE OUTLIER TRIAGE (KEEP vs QUARANTINE) ===' AS section;
SELECT order_id, customer_segment_clean AS segment, units, unit_price, net_amount, expected_net, row_disposition, outlier_status
FROM audited
WHERE dup_status = 'UNIQUE_LATEST' AND net_amount > upper_fence
ORDER BY net_amount DESC;

SELECT '=== 3. ROW & DOLLAR RECONCILIATION BRIDGE ===' AS section;
SELECT row_disposition, COUNT(*) AS rows, ROUND(COALESCE(SUM(net_amount), 0), 2) AS net_dollars
FROM audited
GROUP BY row_disposition
ORDER BY CASE row_disposition
  WHEN 'CLEAN_KEEP' THEN 1 WHEN 'EXACT_DUP' THEN 2 WHEN 'NEAR_DUP_STALE' THEN 3
  WHEN 'QUARANTINE_MISSING_NET' THEN 4 WHEN 'QUARANTINE_OUTLIER' THEN 5 END;

SELECT '=== 4. FINAL CONTROL TOTALS (VARIANCE MUST BE 0.00) ===' AS section;
SELECT
  COUNT(*) AS raw_rows,
  ROUND(SUM(COALESCE(net_amount, 0)), 2) AS raw_dollars,
  SUM(CASE WHEN row_disposition = 'CLEAN_KEEP' THEN 1 ELSE 0 END) AS clean_rows,
  ROUND(SUM(CASE WHEN row_disposition = 'CLEAN_KEEP' THEN net_amount ELSE 0 END), 2) AS clean_dollars,
  ROUND(
    SUM(COALESCE(net_amount, 0))
    - SUM(CASE WHEN row_disposition IN ('EXACT_DUP','NEAR_DUP_STALE','QUARANTINE_OUTLIER') THEN net_amount ELSE 0 END)
    - SUM(CASE WHEN row_disposition = 'CLEAN_KEEP' THEN net_amount ELSE 0 END), 2
  ) AS bridge_variance
FROM audited;
