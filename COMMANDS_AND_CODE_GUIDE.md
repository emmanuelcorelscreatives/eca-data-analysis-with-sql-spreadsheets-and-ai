# Data Analysis with SQL, Spreadsheets & AI (2027) — Queries, Formulas & Line-by-Line Walkthrough Guide

> **How to use this guide:** Every PostgreSQL 19 query, DuckDB 2.0 LTS zero-ETL command, reconciliation check, and spreadsheet formula pattern below comes directly from the published rebuilt stages in this repository (Stages 1–6, Lessons 1–21) and is **100% copy-pasteable** — never retype SQL queries or formulas from video. Each section includes a **Line-by-Line "How It Actually Works"** breakdown explaining the exact failure-first trap and why the fix works. *(Note: Additional Stage 6+ lessons will be appended as they publish to the repository.)*

**Course Repository:** https://github.com/emmanuelcorelscreatives/eca-data-analysis-with-sql-spreadsheets-and-ai  
**Udemy Course ID:** `7410957`

---

## Stage 1 — Modern Analysis Workspace, Grain, SHA-256 Raw Controls & DuckDB Zero-ETL (Lessons 1–4)

### Copy-Pasteable Workspace & Verification Commands
```bash
# Standard 4-folder analyst layout (never edit raw/ directly!)
mkdir -p raw working sql outputs

# Lock raw files with SHA-256 checksums before analysis (Lesson 3 & 4)
sha256sum raw/*.csv > sql/raw_sha256.txt
sha256sum -c sql/raw_sha256.txt

# PostgreSQL 19 smoke test (HarborMart control total: 1,000 orders, $212,471.00)
psql -d harbormart -f sql/lesson03_smoke_test.sql

# DuckDB 2.0 LTS zero-ETL query directly over CSV + Parquet export
duckdb -c "
  SELECT channel, COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS revenue
  FROM read_csv_auto('raw/orders.csv')
  GROUP BY channel
  ORDER BY revenue DESC;
"
duckdb -c "COPY (SELECT COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS revenue FROM read_csv_auto('raw/orders.csv')) TO 'outputs/lesson03_control_total.parquet' (FORMAT PARQUET);"
```

### Line-by-Line: Why This Workspace Discipline Prevents Silent Errors
| Pattern | Why It Matters |
|---|---|
| `raw/` vs `working/` + `sha256sum -c` | Proves raw source files were never accidentally overwritten or auto-formatted by Excel/Calc (e.g., turning order IDs into dates or stripping leading zeros). |
| Control-Total Smoke Test | Recording row count (`1,000`) and grand total (`$212,471.00`) at Step 1 gives you a ground-truth checksum after every join, filter, or formula change. |
| `read_csv_auto('raw/orders.csv')` in DuckDB | Queries local CSV/Parquet files at analytical speed with zero database ingestion ceremony, making cross-engine parity checks against PostgreSQL effortless. |

---

## Stage 2 & Stage 3 — Spreadsheet Formulas, Lookups, Data Cleaning & Honest Charts (Lessons 5–12)

### Copy-Pasteable Spreadsheet Formula Patterns (Excel / LibreOffice Calc / Google Sheets)
```excel
# Safe exact-match lookup with explicit missing-key label (beats brittle VLOOKUP column numbers!)
=XLOOKUP(B2, SKU_Master!$A$2:$A$13, SKU_Master!$B$2:$B$13, "UNMAPPED_SKU", 0)

# Fallback for older spreadsheets: INDEX/MATCH with IFERROR
=IFERROR(INDEX(SKU_Master!$B$2:$B$13, MATCH(B2, SKU_Master!$A$2:$A$13, 0)), "UNMAPPED_SKU")

# Multi-condition revenue summary (never hand-sum filtered ranges)
=SUMIFS(Orders!$F$2:$F$235, Orders!$D$2:$D$235, "Online", Orders!$C$2:$C$235, "West")

# Reconciliation control check (must equal 0.00!)
=ROUND(SUM(Summary_Table_Revenue) - SUM(Orders!$F$2:$F$235), 2)
```

### Line-by-Line: Why `XLOOKUP` + Explicit Control Totals Beat `VLOOKUP`
| Trap | How the Formula Prevents It |
|---|---|
| `VLOOKUP` column index breakage | Inserting a column shifts hardcoded index `3` silently. `XLOOKUP` / `INDEX-MATCH` references the return column directly so column insertions never corrupt results. |
| Approximate-match distortion | Omitting `0` / `FALSE` in `VLOOKUP` on unsorted SKU tables returns wrong prices silently; `XLOOKUP(..., 0)` enforces exact match only. |
| `#N/A` poisoning `SUM()` | A single unmapped `SKU-LEGACY-99` turns an entire `SUM` into `#N/A`. Supplying `"UNMAPPED_SKU"` keeps totals clean while surfacing unmapped rows in a dedicated QA bucket. |

---

## Stage 4 — PostgreSQL Text Cleaning, Timestamps, `DATE_TRUNC` & `EXTRACT` (Lessons 13–16)

### Copy-Pasteable Cleaning & Time-Bucketing SQL (`lesson16`)
```sql
SET search_path TO lesson16, public;

-- Clean messy casing, whitespace, blanks, and channel aliases in one pass
SELECT
    COALESCE(NULLIF(INITCAP(TRIM(region_raw)), ''), 'Unassigned') AS region_clean,
    CASE LOWER(TRIM(channel_raw))
        WHEN 'online'     THEN 'Online'
        WHEN 'store'      THEN 'Store'
        WHEN 'b2b_direct' THEN 'B2B_Direct'
        WHEN 'direct'     THEN 'B2B_Direct'
        ELSE INITCAP(TRIM(channel_raw))
    END AS channel_clean,
    DATE_TRUNC('month', order_ts)::date AS order_month,
    EXTRACT(ISODOW FROM order_ts)       AS iso_weekday,
    COUNT(*)                            AS orders,
    ROUND(SUM(net_amount), 2)           AS revenue
FROM lesson16.raw_order_feed
GROUP BY 1, 2, 3, 4
ORDER BY 3, 1, 2;
```

### Line-by-Line: How Each SQL Cleaning Function Works
| Expression | Why It Works This Way |
|---|---|
| `COALESCE(NULLIF(INITCAP(TRIM(region_raw)), ''), 'Unassigned')` | `TRIM` strips leading/trailing spaces (`' west '`), `INITCAP` normalizes casing (`'West'`), `NULLIF(..., '')` converts empty strings to `NULL`, and `COALESCE` maps both `NULL` and blank strings into one auditable `'Unassigned'` bucket instead of splitting one region across 4 rows. |
| `DATE_TRUNC('month', order_ts)::date` | Truncates every timestamp to the first day of its calendar month while keeping true chronological sorting (unlike formatting strings like `'Jan 2027'`, which sort alphabetically). |

---

## Stage 5 — `GROUP BY` Grain, Weighted Ratios, Safe Joins & Fixing 1:N Fan-Outs (Lessons 17–20)

### Copy-Pasteable Weighted Margin & ASP Query (`lesson18`)
```sql
SET search_path TO lesson18, public;

-- FAILURE-FIRST vs CORRECT: Never take AVG() of pre-computed ratios!
SELECT
    COALESCE(region, 'Unassigned')                                      AS region,
    COUNT(*)                                                            AS orders,
    SUM(units)                                                          AS units,
    ROUND(SUM(net_amount), 2)                                           AS revenue,
    ROUND(100.0 * AVG(gross_margin / NULLIF(net_amount, 0)), 2)         AS wrong_avg_of_ratios_pct,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2)    AS true_weighted_margin_pct,
    ROUND(SUM(net_amount) / NULLIF(SUM(units), 0), 2)                   AS true_weighted_asp
FROM lesson18.orders
GROUP BY 1
ORDER BY revenue DESC;
```

### Copy-Pasteable 1:N Fan-Out Fix with Pre-Aggregation CTE & Control-Total Check (`lesson20`)
```sql
-- Collapse multi-parcel shipments to 1 row per order_id BEFORE joining to orders!
WITH ship_per_order AS (
    SELECT
        order_id,
        COUNT(*)                  AS parcel_count,
        ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM lesson20.shipments
    GROUP BY order_id
)
SELECT
    COUNT(*)                                                                AS joined_rows,
    COUNT(DISTINCT o.order_id)                                              AS distinct_orders,
    ROUND(SUM(o.net_amount), 2)                                             AS reconciled_rev,
    ROUND(SUM(s.parcel_count), 0)                                           AS total_parcels,
    ROUND(SUM(s.total_shipping_cost), 2)                                    AS total_shipping_cost,
    ROUND(SUM(o.net_amount) - (SELECT SUM(net_amount) FROM lesson20.orders), 2) AS rev_variance
FROM lesson20.orders o
LEFT JOIN ship_per_order s ON o.order_id = s.order_id;
```

### Line-by-Line: Why These Two Patterns Prevent the Costliest SQL Bugs
| Pattern | Why It Works |
|---|---|
| `SUM(gross_margin) / NULLIF(SUM(net_amount), 0)` | `AVG(ratio)` weights a $10 order equally with a $10,000 order, distorting executive margin %. Ratio-of-sums computes the true dollar-weighted margin, while `NULLIF(..., 0)` prevents division-by-zero crashes. |
| `WITH ship_per_order AS (... GROUP BY order_id)` | Joining `orders` directly to a 1:N `shipments` table multiplies every multi-parcel order's `net_amount` by its parcel count (double-counting revenue!). Pre-aggregating to 1 row per `order_id` locks grain to 1:1. |
| `rev_variance` column (`SUM - base_table_SUM`) | Automated inline proof: `joined_rows == distinct_orders` and `rev_variance == 0.00` guarantees zero fan-out inflation. |

---

## Stage 6 — Multi-Step CTE Pipelines, `EXISTS`/`NOT EXISTS` & `UNION ALL` vs `UNION` (Lesson 21)

### Copy-Pasteable NULL-Safe `EXISTS` / `NOT EXISTS` & `FILTER` Patterns (`lesson21`)
```sql
-- 1. Linear multi-step CTE pipeline + PostgreSQL conditional FILTER
WITH ship_per_order AS (
    SELECT order_id, COUNT(*) AS parcel_count, ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM lesson21.shipments GROUP BY order_id
),
promo_per_sku AS (
    SELECT sku_id, COUNT(*) AS promo_count
    FROM lesson21.sku_promotions GROUP BY sku_id
),
enriched_orders AS (
    SELECT
        o.order_id, o.channel, o.net_amount,
        COALESCE(s.total_shipping_cost, 0) AS total_shipping_cost,
        COALESCE(p.promo_count, 0) > 0     AS is_promo_sku
    FROM lesson21.orders o
    LEFT JOIN ship_per_order s ON o.order_id = s.order_id
    LEFT JOIN promo_per_sku  p ON o.sku_id   = p.sku_id
)
SELECT
    COUNT(*)                              AS total_orders,
    ROUND(SUM(net_amount), 2)             AS total_rev,
    COUNT(*) FILTER (WHERE is_promo_sku)  AS promo_orders
FROM enriched_orders;

-- 2. NULL-safe anti-join (NEVER use NOT IN when the subquery column can contain NULL!)
SELECT COUNT(*) AS unmatched_region_orders, ROUND(SUM(o.net_amount), 2) AS unmatched_region_rev
FROM lesson21.orders o
WHERE NOT EXISTS (
    SELECT 1 FROM lesson21.regions r WHERE r.region = o.region
);
```

### Line-by-Line: Why `NOT EXISTS` and `UNION ALL` Save Analysts From Silent Data Loss
| SQL Construct | Critical Behavioral Difference |
|---|---|
| `NOT EXISTS` vs `NOT IN` | In SQL 3-valued logic, if a `NOT IN (subquery)` returns even **one** `NULL`, the entire predicate evaluates to `UNKNOWN` and silently returns **0 rows**. `NOT EXISTS` is 100% NULL-safe and never causes fan-out. |
| `UNION ALL` vs `UNION` | `UNION` performs an implicit `SELECT DISTINCT` across all returned columns — silently deleting legitimate orders that happen to share the exact same `(channel, net_amount)`! Always default to `UNION ALL` unless deduplication is explicitly required. |
| `COUNT(*) FILTER (WHERE is_promo_sku)` | Standard SQL conditional aggregation — cleaner and easier to read than nested `SUM(CASE WHEN ... THEN 1 ELSE 0 END)`. |
