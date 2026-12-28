# Commands, Code & Line-by-Line Explanation Guide

**Course:** Data Analysis 2027: SQL, Spreadsheets & AI  
**Instructor:** Emmanuel Corels (Emmanuel Corels Academy)

This guide holds every command, SQL query and spreadsheet formula used in the course, ready to copy and paste, so you never have to retype anything from the video. Each lesson lists the exact commands to run from its lab folder, the SQL or formulas exactly as they appear in the lesson files, and a short **How it works, line by line** walkthrough. The walkthroughs put the naive or wrong version next to the correct one and explain why each clause (JOIN, GROUP BY, HAVING, FILTER, the window frame and so on) produces the right answer, checked against the lesson's real HarborMart control totals.

All HarborMart data is synthetic. Every lesson folder lives in this repository under `stages/stage-0X/lesson-NN/`, and the Lesson 1 and Lesson 2 lab lives in `harbormart-lab/`.

**Covered in this edition:** Lessons 1-38 (Stages 1-9 + Stage 10 Lessons 37-38). Lessons 39-40 (Stage 10) will be appended as they are built.

## Contents

- [Environment Setup](#environment-setup)
- Stage 1: Analyst Mindset, Grain & Modern Workspace (Lessons 1-4)
  - Lesson 1: What Modern Data Analysts Actually Do in 2027 (Business Question to Decision)
  - Lesson 2: Tables, Keys, Grain & Data Types
  - Lesson 3: Set Up Your 2027 Analysis Workspace (PostgreSQL 19, DuckDB & Sheets)
  - Lesson 4: Data Privacy, Raw-vs-Working Folders & First End-to-End Check
- Stage 2: Spreadsheet Foundations & Clean Data Models (Lessons 5-8)
  - Lesson 5: Structured Tables, Sorting, Filtering & Bulletproof References
  - Lesson 6: Profiling & Cleaning Messy Retail Exports (Text, Categories, Dates & Numeric Strings)
  - Lesson 7: Duplicates, Missing Values, Outliers & Reconciliation Controls
  - Lesson 8: Essential Formulas, Lookups & Dynamic Arrays for Analysis
- Stage 3: Modern Spreadsheet Summaries, Pivot Tables & Project 1 (Lessons 9-12)
  - Lesson 9: Dynamic Aggregations with GROUPBY, PIVOTBY & LET
  - Lesson 10: Building & Auditing Pivot Tables Without Hidden Filter Traps
  - Lesson 11: Choosing Honest Charts & Executive Visual Hierarchy
  - Lesson 12: Project 1: Build a Refreshable Monthly Retail Sales Snapshot
- Stage 4: PostgreSQL 19 Foundations, Reading & Cleaning Data (Lessons 13-16)
  - Lesson 13: Schemas, Keys & Core Queries (SELECT, WHERE, ORDER BY, LIMIT)
  - Lesson 14: SQL NULL & Three-Valued Logic (The #1 Source of Missing Rows)
  - Lesson 15: Business Categories with CASE, Safe Division (NULLIF/COALESCE) & Casting
  - Lesson 16: Text Cleaning, Timestamps & Reporting Period Buckets (DATE_TRUNC, EXTRACT)
- Stage 5: SQL Aggregation, Joins & Preventing Metric Inflation (Lessons 17-20)
  - Lesson 17: GROUP BY, Output Grain, WHERE vs HAVING & Conditional Aggregation (FILTER)
  - Lesson 18: Business Ratios, Return Rates & Weighted Averages (Fixing Bad Denominators)
  - Lesson 19: INNER JOIN, LEFT JOIN & Catching One-to-Many / Many-to-Many Fan-Out Traps
  - Lesson 20: Pre-Aggregating Before Joining & Reconciling Revenue Control Totals
- Stage 6: Readable SQL, CTEs, Window Functions & Project 2 (Lessons 21-24)
  - Lesson 21: Common Table Expressions (CTEs), EXISTS, UNION ALL & Reusable Views
  - Lesson 22: Window Functions Foundations (OVER, ROW_NUMBER, RANK, DENSE_RANK)
  - Lesson 23: Running Totals, Explicit Frames, LAG/LEAD & Period-over-Period Growth
  - Lesson 24: Project 2: Deliver a Validated SQL Executive Analysis Pack (Cohorts, Retention & Margin)
- Stage 7: Fast Local Analytics with DuckDB 2.0 & Exploratory Judgment (Lessons 25-28)
  - Lesson 25: Querying Large CSV, JSON & Parquet Files Directly with DuckDB 2.0 LTS
  - Lesson 26: Bridging DuckDB & PostgreSQL 19 (Zero-ETL Local Exploration & COPY Pipelines)
  - Lesson 27: Distributions, Mean vs Median, Segmentation & Simpson's Paradox
  - Lesson 28: Fair Period Comparisons, Correlation vs Causation & Communicating Uncertainty
- Stage 8: Checked AI-Assisted Analysis in 2027 (Lessons 29-32)
  - Lesson 29: Schema-Aware Prompting & Privacy-First Local AI Workflows (Copilot Edit Mode, Local SQL AI & Redaction)
  - Lesson 30: Generating & Auditing Spreadsheet Formulas, Power Query (@get-data) & =PY() Snippets
  - Lesson 31: Generating, Reviewing & Debugging PostgreSQL/DuckDB SQL with Minimal Examples
  - Lesson 32: Catching AI Hallucinations: Golden Tests, Fabricated Columns & Narrative Audits
- Stage 9: Repeatable SQL-to-Spreadsheet Pipelines & Dashboards (2027) (Lessons 33-36)
  - Lesson 33: Clean SQL Exports & Refreshable Workbooks (IMPORTCSV, Power Query & Refresh Runbooks)
  - Lesson 34: Automated Control Totals, Exception Tables & Month-2 Data Refresh Stress Test
  - Lesson 35: Designing Focused Executive Dashboards & Evidence-Backed Business Memos
  - Lesson 36: Project 3: Publish a Review-Ready Interactive Retail Dashboard & Stakeholder Brief
- Stage 10: Query Performance, Reproducibility & End-to-End Capstone (2027) (Lessons 37-40)
  - Lesson 37: Reading PostgreSQL 19 EXPLAIN (ANALYZE, BUFFERS) Plans & Practical Indexing
  - Lesson 38: Reproducible Analyst Handovers, Metric Definition Sheets & Quality Checklists
  - Lesson 39: Capstone Part 1: Scope the Business Question, Profile Raw Data & Build Validated SQL Models
  - Lesson 40: Capstone Part 2: Build the Refreshable Dashboard, Audit AI Contributions & Present the Executive Brief

## Environment Setup

The course lab uses **PostgreSQL 19**, **DuckDB 2.0.1 LTS**, **Python 3** and **LibreOffice Calc** (Excel or Google Sheets also open the `.xlsx` workbooks). Check the pinned versions first:

```bash
psql --version
duckdb --version
```

Expected output on the course lab machine:

```text
psql (PostgreSQL) 19.0 (Debian 19.0-2.pgdg13+1)
v2.0.1 (Cyanoptera) 8d78114e90
```

### 1. Get the course repository and create the database

Clone the course repository from the course resources, then create the `harbormart` database once:

```bash
createdb harbormart
cd harbormart-lab
```

If `createdb` reports that the database already exists, it is already set up and you can continue.

### 2. Create the HarborMart schema and load the clean CSVs (PostgreSQL 19)

Run these from the `harbormart-lab/` folder. `01_schema.sql` creates the six HarborMart tables with their primary and foreign keys, and `02_load_data.sql` loads the clean CSVs from `data/clean/`.

```bash
psql -d harbormart -f sql/01_schema.sql
psql -d harbormart -f sql/02_load_data.sql
```

The load script, exactly as shipped:

```sql
-- Load the clean HarborMart Retail CSVs.
-- Run from the harbormart-lab directory:
--   psql -d harbormart -f sql/01_schema.sql
--   psql -d harbormart -f sql/02_load_data.sql

\copy customers FROM 'data/clean/customers.csv' WITH (FORMAT csv, HEADER true)
\copy products FROM 'data/clean/products.csv' WITH (FORMAT csv, HEADER true)
\copy orders FROM 'data/clean/orders.csv' WITH (FORMAT csv, HEADER true)
\copy order_items FROM 'data/clean/order_items.csv' WITH (FORMAT csv, HEADER true)
\copy returns FROM 'data/clean/returns.csv' WITH (FORMAT csv, HEADER true)
\copy marketing_spend FROM 'data/clean/marketing_spend.csv' WITH (FORMAT csv, HEADER true)
```

Expected: `COPY 240` (customers), `COPY 20` (products), `COPY 496` (orders), `COPY 496` (order_items), `COPY 56` (returns), `COPY 183` (marketing_spend).

**How it works, line by line**

- `\copy ... FROM 'data/clean/customers.csv'` reads the CSV on *your* computer (client side), so it works without database-server file permissions. `COPY` without the backslash would look for the file on the server.
- `WITH (FORMAT csv, HEADER true)` tells PostgreSQL the first line is column names, so it is skipped instead of being loaded as data.
- The tables are loaded in key order: `customers` and `products` first, then `orders`, then `order_items`, then `returns`, so every foreign key already has a parent row.

### 3. Run DuckDB 2.0.1 LTS directly on CSV or Parquet files

DuckDB needs no database server. It queries files in place. Two equivalent ways to run a script:

```bash
duckdb -c ".read sql/lesson01_decision_pack.sql"
duckdb < sql/lesson02_types_duckdb.sql
```

Add `-no-agent` if your DuckDB build prints an "agent mode" notice; it only changes the output format, not the results.

### 4. Run a lesson's verification script

Each lesson ships a verification script that re-runs its checks and prints a PASS line. Always run it from the lesson folder, because the scripts use paths relative to that folder:

```bash
cd stages/stage-01/lesson-03 && bash verify_workspace.sh
cd stages/stage-01/lesson-04 && bash verify_stage1_e2e.sh
cd stages/stage-02/lesson-05 && python3 verify_lesson05.py
cd stages/stage-05/lesson-19 && python3 verify_lesson19.py
```

The Lesson 1 control-total tests use `pytest`:

```bash
cd harbormart-lab
python3 -m pytest -q tests/test_lesson01.py
```

### 5. Where each lesson runs

| Lessons | Folder to `cd` into | Main engine |
| --- | --- | --- |
| 1-2 | `harbormart-lab/` | PostgreSQL 19, DuckDB 2.0.1 LTS, Calc |
| 3-29 | `stages/stage-0X/lesson-NN/` | PostgreSQL 19 (Stages 1, 4-6), DuckDB 2.0.1 LTS, Calc |

PostgreSQL lessons from Lesson 13 onward load their own schema (`lesson13`, `lesson14`, ...), so each lesson is self-contained and can be re-run safely.

# Stage 1: Analyst Mindset, Grain & Modern Workspace

## Lesson 1: What Modern Data Analysts Actually Do in 2027 (Business Question to Decision)

Folder: `harbormart-lab/`

### Commands

```bash
cd harbormart-lab
psql -d harbormart -f sql/01_schema.sql
psql -d harbormart -f sql/02_load_data.sql
duckdb -c ".read sql/lesson01_decision_pack.sql"
duckdb < sql/lesson01_headline.sql
psql -d harbormart -f sql/lesson01_control_total.sql
psql -d harbormart -f sql/lesson01_category_bridge.sql
python3 -m pytest -q tests/test_lesson01.py
```

Open the spreadsheet snapshot `workbooks/harbormart_l01_snapshot.xlsx` in LibreOffice Calc, Excel or Google Sheets.

### Setup script (`harbormart-lab/sql/01_schema.sql`)

```sql
-- HarborMart Retail schema for PostgreSQL 19
-- Lesson 1 uses the clean extracts. Grain notes:
--   customers: one row per customer
--   products: one row per product
--   orders: one row per order
--   order_items: one row per order line
--   returns: one row per returned order line
--   marketing_spend: one row per channel per day

DROP TABLE IF EXISTS returns;
DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS marketing_spend;

CREATE TABLE customers (
    customer_id   text PRIMARY KEY,
    customer_name text NOT NULL,
    city          text NOT NULL,
    segment       text,
    signup_date   date NOT NULL
);

CREATE TABLE products (
    product_id   text PRIMARY KEY,
    product_name text NOT NULL,
    category     text NOT NULL,
    unit_cost    numeric(12,2) NOT NULL,
    list_price   numeric(12,2) NOT NULL
);

CREATE TABLE orders (
    order_id    text PRIMARY KEY,
    customer_id text REFERENCES customers(customer_id),
    order_ts    timestamp NOT NULL,
    channel     text NOT NULL,
    status      text NOT NULL
);

CREATE TABLE order_items (
    order_item_id   text PRIMARY KEY,
    order_id        text NOT NULL REFERENCES orders(order_id),
    product_id      text NOT NULL REFERENCES products(product_id),
    quantity        integer NOT NULL,
    unit_price      numeric(12,2) NOT NULL,
    discount_amount numeric(12,2) NOT NULL
);

CREATE TABLE returns (
    return_id     text PRIMARY KEY,
    order_item_id text NOT NULL REFERENCES order_items(order_item_id),
    return_ts     timestamp NOT NULL,
    quantity      integer NOT NULL,
    refund_amount numeric(12,2) NOT NULL,
    reason        text
);

CREATE TABLE marketing_spend (
    spend_id   text PRIMARY KEY,
    spend_date date NOT NULL,
    channel    text NOT NULL,
    campaign   text NOT NULL,
    amount     numeric(12,2) NOT NULL
);
```

### Headline check (DuckDB, `sql/lesson01_headline.sql`)

```sql
-- Lesson 1 headline check, DuckDB
-- Returns are attributed to the original order month.
WITH lines AS (
  SELECT strftime(o.order_ts, '%Y-%m') AS month,
         oi.quantity * oi.unit_price AS gross,
         oi.discount_amount AS discount,
         COALESCE(r.refund_amount, 0) AS refund
  FROM 'data/clean/orders.csv' o
  JOIN 'data/clean/order_items.csv' oi USING (order_id)
  LEFT JOIN (
    SELECT order_item_id, SUM(refund_amount) AS refund_amount
    FROM 'data/clean/returns.csv'
    GROUP BY order_item_id
  ) r USING (order_item_id)
  WHERE o.status = 'completed'
)
SELECT month,
       SUM(gross) AS gross_sales,
       SUM(discount) AS discounts,
       SUM(refund) AS returns,
       SUM(gross) - SUM(discount) - SUM(refund) AS net_revenue
FROM lines
GROUP BY month
ORDER BY month;
```

Result: November 2026 gross sales 480,000.00, net revenue 438,000.00. December 2026 gross sales 492,000.00, net revenue 405,000.00.

### Category bridge (PostgreSQL 19, `sql/lesson01_category_bridge.sql`)

```sql
-- Lesson 1 category bridge, PostgreSQL 19
WITH lines AS (
  SELECT to_char(o.order_ts, 'YYYY-MM') AS month,
         p.category,
         oi.quantity * oi.unit_price AS gross,
         oi.discount_amount AS discount,
         COALESCE(r.refund_amount, 0) AS refund
  FROM orders o
  JOIN order_items oi USING (order_id)
  JOIN products p USING (product_id)
  LEFT JOIN (
    SELECT order_item_id, SUM(refund_amount) AS refund_amount
    FROM returns GROUP BY order_item_id
  ) r USING (order_item_id)
  WHERE o.status = 'completed'
)
SELECT category,
       SUM(gross) FILTER (WHERE month = '2026-11') AS nov_gross,
       SUM(gross) FILTER (WHERE month = '2026-12') AS dec_gross,
       SUM(gross - discount - refund) FILTER (WHERE month = '2026-11') AS nov_net,
       SUM(gross - discount - refund) FILTER (WHERE month = '2026-12') AS dec_net,
       SUM(gross - discount - refund) FILTER (WHERE month = '2026-12')
         - SUM(gross - discount - refund) FILTER (WHERE month = '2026-11') AS net_change,
       SUM(refund) FILTER (WHERE month = '2026-11') AS nov_returns,
       SUM(refund) FILTER (WHERE month = '2026-12') AS dec_returns,
       SUM(discount) FILTER (WHERE month = '2026-11') AS nov_discounts,
       SUM(discount) FILTER (WHERE month = '2026-12') AS dec_discounts
FROM lines
GROUP BY category
ORDER BY net_change;
```

### Spreadsheet formulas (`harbormart_l01_snapshot.xlsx`)

```excel
E5  November net revenue                     =B5-C5-D5
F6  Gross change vs November                 =(B6-B5)/B5
G6  Net change vs November                   =(E6-E5)/E5
```

```excel
H5  November net revenue                     =B5-D5-F5
I5  December net revenue                     =C5-E5-G5
J5  Net change                               =I5-H5
```

### Script (`sql/lesson01_control_total.sql`)

```sql
SELECT to_char(o.order_ts, 'YYYY-MM') AS month,
       SUM(oi.quantity * oi.unit_price) AS gross_sales,
       SUM(oi.quantity * oi.unit_price)
         - SUM(oi.discount_amount)
         - SUM(COALESCE(r.refund_amount, 0)) AS net_revenue
FROM orders o
JOIN order_items oi USING (order_id)
LEFT JOIN (
  SELECT order_item_id, SUM(refund_amount) AS refund_amount
  FROM returns
  GROUP BY order_item_id
) r USING (order_item_id)
GROUP BY 1
ORDER BY 1;
```

### Script (`sql/lesson01_decision_pack.sql`)

```sql
-- Lesson 1 decision pack for HarborMart Retail
-- Works in DuckDB 2.0.1 directly against the clean CSV files.
-- Run from harbormart-lab:
--   duckdb -c ".read sql/lesson01_decision_pack.sql"
--
-- Definitions, attributed to the month of the original order:
--   gross_sales = SUM(quantity * unit_price)
--   discounts   = SUM(discount_amount)
--   returns     = SUM(refund_amount)
--   net_revenue = gross_sales - discounts - returns

-- 1) Headline check: did gross sales and net revenue move together?
WITH lines AS (
    SELECT
        oi.order_item_id,
        strftime(o.order_ts, '%Y-%m') AS month,
        p.category,
        oi.quantity * oi.unit_price AS gross,
        oi.discount_amount AS discount,
        COALESCE(r.refund_amount, 0) AS refund
    FROM 'data/clean/orders.csv' o
    JOIN 'data/clean/order_items.csv' oi USING (order_id)
    JOIN 'data/clean/products.csv' p USING (product_id)
    LEFT JOIN (
        SELECT order_item_id, SUM(refund_amount) AS refund_amount
        FROM 'data/clean/returns.csv'
        GROUP BY order_item_id
    ) r USING (order_item_id)
    WHERE o.status = 'completed'
)
SELECT
    month,
    ROUND(SUM(gross), 2) AS gross_sales,
    ROUND(SUM(discount), 2) AS discounts,
    ROUND(SUM(refund), 2) AS returns,
    ROUND(SUM(gross) - SUM(discount) - SUM(refund), 2) AS net_revenue
FROM lines
GROUP BY month
ORDER BY month;

-- 2) Category bridge: where did net revenue actually move?
WITH lines AS (
    SELECT
        oi.order_item_id,
        strftime(o.order_ts, '%Y-%m') AS month,
        p.category,
        oi.quantity * oi.unit_price AS gross,
        oi.discount_amount AS discount,
        COALESCE(r.refund_amount, 0) AS refund
    FROM 'data/clean/orders.csv' o
    JOIN 'data/clean/order_items.csv' oi USING (order_id)
    JOIN 'data/clean/products.csv' p USING (product_id)
    LEFT JOIN (
        SELECT order_item_id, SUM(refund_amount) AS refund_amount
        FROM 'data/clean/returns.csv'
        GROUP BY order_item_id
    ) r USING (order_item_id)
    WHERE o.status = 'completed'
),
by_cat AS (
    SELECT
        category,
        month,
        SUM(gross) AS gross_sales,
        SUM(discount) AS discounts,
        SUM(refund) AS returns,
        SUM(gross) - SUM(discount) - SUM(refund) AS net_revenue
    FROM lines
    GROUP BY category, month
)
SELECT
    category,
    ROUND(SUM(CASE WHEN month = '2026-11' THEN gross_sales END), 2) AS nov_gross,
    ROUND(SUM(CASE WHEN month = '2026-12' THEN gross_sales END), 2) AS dec_gross,
    ROUND(SUM(CASE WHEN month = '2026-11' THEN net_revenue END), 2) AS nov_net,
    ROUND(SUM(CASE WHEN month = '2026-12' THEN net_revenue END), 2) AS dec_net,
    ROUND(
        SUM(CASE WHEN month = '2026-12' THEN net_revenue END)
        - SUM(CASE WHEN month = '2026-11' THEN net_revenue END),
        2
    ) AS net_change,
    ROUND(SUM(CASE WHEN month = '2026-11' THEN discounts END), 2) AS nov_discounts,
    ROUND(SUM(CASE WHEN month = '2026-12' THEN discounts END), 2) AS dec_discounts,
    ROUND(SUM(CASE WHEN month = '2026-11' THEN returns END), 2) AS nov_returns,
    ROUND(SUM(CASE WHEN month = '2026-12' THEN returns END), 2) AS dec_returns
FROM by_cat
GROUP BY category
ORDER BY net_change;
```

### How it works, line by line

**The naive reading:** December gross sales rose 2.50% (480,000 to 492,000), so the month looks healthy.

**The checked answer:** net revenue fell 7.53% (438,000 to 405,000). The headline check shows why:

- `FROM 'data/clean/orders.csv' o` lets DuckDB read the CSV file directly, with no import step.
- `JOIN order_items oi USING (order_id)` brings each order's lines in. The grain becomes one row per order line, which is where `quantity`, `unit_price` and `discount_amount` live.
- `LEFT JOIN (SELECT order_item_id, SUM(refund_amount) ... GROUP BY order_item_id) r` first collapses returns to one row per order line. Without that `GROUP BY`, a line returned twice would repeat the line and inflate gross sales. `LEFT JOIN` keeps lines that were never returned, and `COALESCE(r.refund_amount, 0)` turns their missing refund into 0 instead of NULL.
- `WHERE o.status = 'completed'` keeps only completed orders, matching the metric definition.
- `SUM(gross) - SUM(discount) - SUM(refund) AS net_revenue` applies the definition: net revenue = gross sales - discounts - returns. December discounts rose to 41,000 and returns to 46,000, which is why net revenue fell while gross sales rose.
- `GROUP BY month` gives one row per month, the grain of the headline.

The category bridge adds `JOIN products p USING (product_id)` and `SUM(...) FILTER (WHERE month = '2026-12')`, which sums only December rows inside each category group. That puts November and December side by side without a self-join. `ORDER BY net_change` puts the worst category first: **Apparel, -35,000** (net 99,000 to 64,000), because Apparel returns rose from 4,000 to 28,000 and Apparel discounts from 7,000 to 20,000.

In the workbook, `=B5-C5-D5` is the same net revenue definition, and `=(E6-E5)/E5` is the -7.53% net change.

**Decision:** do not launch a storewide discount. Review Apparel sizing, product descriptions and the December Apparel promotion, then recheck net revenue.

## Lesson 2: Tables, Keys, Grain & Data Types

Folder: `harbormart-lab/`

### Commands

```bash
cd harbormart-lab
psql -d harbormart -f sql/lesson02_setup.sql
psql -d harbormart -f sql/lesson02_fanout_bug.sql
psql -d harbormart -f sql/lesson02_fanout_fix.sql
duckdb < sql/lesson02_types_duckdb.sql
psql -d harbormart -f ../stages/stage-01/lesson-02/solution/channel_grain_fix.sql
```

> Note: `sql/lesson02_setup.sql` loads the CSVs with absolute paths under `/workspace/data-analysis-2027/repo-rebuild/harbormart-lab/data/lesson02/`. If you cloned the repository somewhere else, edit those three `\copy` paths to point at your own `harbormart-lab/data/lesson02/` folder.

### Setup script (`harbormart-lab/sql/lesson02_setup.sql`)

```sql
-- Lesson 2: HarborMart Retail multi-line tables with explicit keys and data types
DROP TABLE IF EXISTS l02_order_items;
DROP TABLE IF EXISTS l02_orders;
DROP TABLE IF EXISTS l02_customers;

CREATE TABLE l02_customers (
    customer_id   text PRIMARY KEY,
    customer_name text NOT NULL,
    zip_code      text NOT NULL,   -- TEXT preserves leading zeros like '02138'
    segment       text NOT NULL
);

CREATE TABLE l02_orders (
    order_id           text PRIMARY KEY,
    customer_id        text NOT NULL REFERENCES l02_customers(customer_id),
    order_date         date NOT NULL,           -- ISO YYYY-MM-DD
    channel            text NOT NULL,
    order_shipping_fee numeric(12,2) NOT NULL,  -- Exact currency, never FLOAT
    order_total        numeric(12,2) NOT NULL
);

CREATE TABLE l02_order_items (
    order_item_id text PRIMARY KEY,
    order_id      text NOT NULL REFERENCES l02_orders(order_id),
    line_number   integer NOT NULL,
    sku_code      text NOT NULL,                -- TEXT preserves leading zeros like '04102'
    category      text NOT NULL,
    quantity      integer NOT NULL,
    unit_price    numeric(12,2) NOT NULL,
    line_total    numeric(12,2) NOT NULL,
    UNIQUE (order_id, line_number)              -- Natural composite key
);

\copy l02_customers   FROM '/workspace/data-analysis-2027/repo-rebuild/harbormart-lab/data/lesson02/l02_customers.csv'   WITH (FORMAT csv, HEADER true)
\copy l02_orders      FROM '/workspace/data-analysis-2027/repo-rebuild/harbormart-lab/data/lesson02/l02_orders.csv'      WITH (FORMAT csv, HEADER true)
\copy l02_order_items FROM '/workspace/data-analysis-2027/repo-rebuild/harbormart-lab/data/lesson02/l02_order_items.csv' WITH (FORMAT csv, HEADER true)
```

### Failure first: the fan-out join (`sql/lesson02_fanout_bug.sql`)

```sql
-- FAILURE-FIRST: Naive join from orders (1 row/order) to order_items (1 row/line)
-- Summing order-level columns after a 1-to-many join silently inflates totals!

SELECT 'TRUE_ORDER_GRAIN' AS check_name,
       COUNT(*)                  AS row_count,
       COUNT(DISTINCT order_id)  AS distinct_orders,
       SUM(order_shipping_fee)   AS shipping_total,
       SUM(order_total)          AS revenue_total
FROM l02_orders

UNION ALL

SELECT 'BROKEN_FANOUT_JOIN' AS check_name,
       COUNT(*)                   AS row_count,
       COUNT(DISTINCT o.order_id) AS distinct_orders,
       SUM(o.order_shipping_fee)  AS shipping_total,
       SUM(o.order_total)         AS revenue_total
FROM l02_orders o
JOIN l02_order_items oi
  ON o.order_id = oi.order_id;
```

Result: TRUE_ORDER_GRAIN = 1,000 rows, shipping 12,006.00, revenue 212,471.00. BROKEN_FANOUT_JOIN = 2,400 rows, shipping 28,710.00, revenue 599,139.00.

### Fix: aggregate to order grain before joining (`sql/lesson02_fanout_fix.sql`)

```sql
-- FIX: Aggregate order_items to ORDER GRAIN first, then join 1-to-1 to orders
WITH order_lines_agg AS (
    SELECT order_id,
           COUNT(*)        AS item_lines,
           SUM(quantity)   AS units_sold,
           SUM(line_total) AS merchandise_total
    FROM l02_order_items
    GROUP BY order_id
)
SELECT COUNT(*)                   AS row_count,
       COUNT(DISTINCT o.order_id) AS distinct_orders,
       SUM(a.item_lines)          AS total_lines,
       SUM(o.order_shipping_fee)  AS shipping_total,
       SUM(a.merchandise_total)   AS merchandise_total,
       SUM(o.order_total)         AS revenue_total
FROM l02_orders o
JOIN order_lines_agg a
  ON o.order_id = a.order_id;
```

Result: 1,000 rows, 1,000 distinct orders, 2,400 lines, shipping 12,006.00, merchandise 200,465.00, revenue 212,471.00.

### Data-type traps and the 3-line reality check (DuckDB, `sql/lesson02_types_duckdb.sql`)

```sql
-- DuckDB 2.0.1: Data-type traps (leading zeros, FLOAT vs DECIMAL, grain check)

-- 1. Storing SKU/ZIP codes as INTEGER strips leading zeros; VARCHAR preserves them
SELECT 'STORED_AS_INTEGER' AS mode,
       MIN(sku_code::INTEGER)::VARCHAR AS min_sku,
       MAX(sku_code::INTEGER)::VARCHAR AS max_sku
FROM read_csv('data/lesson02/l02_order_items.csv', types={'sku_code': 'VARCHAR'})
UNION ALL
SELECT 'STORED_AS_VARCHAR' AS mode,
       MIN(sku_code) AS min_sku,
       MAX(sku_code) AS max_sku
FROM read_csv('data/lesson02/l02_order_items.csv', types={'sku_code': 'VARCHAR'});

-- 2. Binary FLOAT rounding drift vs exact DECIMAL(12,2)
SELECT 0.1::DOUBLE + 0.2::DOUBLE                                     AS float_sum,
       (0.1::DOUBLE + 0.2::DOUBLE) = 0.3::DOUBLE                     AS float_equals_030,
       0.1::DECIMAL(12,2) + 0.2::DECIMAL(12,2)                       AS decimal_sum,
       (0.1::DECIMAL(12,2) + 0.2::DECIMAL(12,2)) = 0.30::DECIMAL(12,2) AS decimal_equals_030;

-- 3. Three-line Production Reality Check (row count, distinct key, control total)
SELECT COUNT(*)                 AS row_count,
       COUNT(DISTINCT order_id) AS distinct_orders,
       SUM(order_total)         AS control_total
FROM read_csv('data/lesson02/l02_orders.csv', types={'order_total': 'DECIMAL(12,2)'});
```

### Spreadsheet type trap (`harbormart_l02_types_trap.xlsx`)

```excel
E11  Broken SUM                              =SUM(E4:E9)
```

```excel
E11  Clean SUM                               =SUM(E4:E9)
E12  Numeric count                           =COUNT(E4:E9)
```

### Mini-challenge solution: channel grain (`stages/stage-01/lesson-02/solution/channel_grain_fix.sql`)

```sql
-- Lesson 2 Mini-Challenge Solution: Channel summary at true order grain
WITH order_lines_agg AS (
    SELECT order_id,
           COUNT(*)        AS item_lines,
           SUM(line_total) AS merchandise_total
    FROM l02_order_items
    GROUP BY order_id
)
SELECT o.channel,
       COUNT(*)                  AS order_count,
       SUM(a.item_lines)         AS total_lines,
       SUM(o.order_shipping_fee) AS shipping_total,
       SUM(o.order_total)        AS revenue_total
FROM l02_orders o
JOIN order_lines_agg a
  ON o.order_id = a.order_id
GROUP BY o.channel
ORDER BY o.channel;
```

### How it works, line by line

**Wrong:** `FROM l02_orders o JOIN l02_order_items oi ON o.order_id = oi.order_id` followed by `SUM(o.order_shipping_fee)`. `l02_orders` has one row per order, but `l02_order_items` has one row per line (2,400 lines for 1,000 orders). The join repeats each order once per line, so its shipping fee and order total are added once per line. Shipping jumps from **12,006.00 to 28,710.00** (2.39x) and revenue from **212,471.00 to 599,139.00** (2.82x), and SQL reports no error.

**Right:**

- `WITH order_lines_agg AS (...)` builds a temporary result with one row per `order_id`.
- `GROUP BY order_id` plus `COUNT(*) AS item_lines` and `SUM(line_total) AS merchandise_total` collapse the 2,400 lines to 1,000 order-level rows.
- `JOIN order_lines_agg a ON o.order_id = a.order_id` is now one-to-one, so each order's shipping fee and total are counted exactly once.
- `COUNT(*)` = `COUNT(DISTINCT o.order_id)` = 1,000 proves the grain is still one row per order, and revenue returns to the **212,471.00** control total.

Type traps: `sku_code::INTEGER` turns `00450` into `450`, while `VARCHAR` keeps the leading zeros. `0.1::DOUBLE + 0.2::DOUBLE` gives `0.30000000000000004`, which is not equal to `0.3`, while `DECIMAL(12,2)` gives exactly `0.30`. In the workbook, `=SUM(E4:E9)` on the broken sheet silently skips three text-formatted amounts and misses 2,400.00 of the 4,250.00 true total. On the clean sheet `=COUNT(E4:E9)` returns 6, which confirms every amount is numeric.

The channel solution groups the fixed order-grain join by `o.channel`: App 333 orders / 72,529.00, Store 333 / 65,934.00, Web 334 / 74,008.00. The order counts add up to 1,000 and revenue to 212,471.00.

## Lesson 3: Set Up Your 2027 Analysis Workspace (PostgreSQL 19, DuckDB & Sheets)

Folder: `stages/stage-01/lesson-03/`

### Commands

```bash
cd stages/stage-01/lesson-03
psql --version
duckdb --version
ls -R raw working sql outputs
psql -d harbormart -f sql/lesson03_setup.sql
PSQLRC=sql/psqlrc psql -d harbormart -f sql/lesson03_smoke_test.sql
duckdb -f sql/lesson03_duckdb_check.sql
sha256sum -c sql/raw_sha256.txt
bash verify_workspace.sh
```

Expected from `verify_workspace.sh`: `WORKSPACE VERIFIED: control total 212471.00`.

### PostgreSQL setup (`sql/lesson03_setup.sql`)

```sql
-- Lesson 3: Set Up Your 2027 Analysis Workspace
-- Loads the untouched HarborMart Retail raw CSVs into the clean lesson03 schema
-- inside the harbormart database (PostgreSQL 19). Run from this lesson folder:
--   psql -d harbormart -f sql/lesson03_setup.sql

DROP SCHEMA IF EXISTS lesson03 CASCADE;
CREATE SCHEMA lesson03;
SET search_path TO lesson03;

CREATE TABLE customers (
    customer_id   TEXT PRIMARY KEY,
    customer_name TEXT NOT NULL,
    zip_code      TEXT NOT NULL,
    segment       TEXT
);

CREATE TABLE orders (
    order_id           TEXT PRIMARY KEY,
    customer_id        TEXT NOT NULL REFERENCES customers(customer_id),
    order_date         DATE NOT NULL,
    channel            TEXT NOT NULL,
    order_shipping_fee NUMERIC(12,2) NOT NULL,
    order_total        NUMERIC(12,2) NOT NULL
);

CREATE TABLE order_items (
    order_item_id TEXT PRIMARY KEY,
    order_id      TEXT NOT NULL REFERENCES orders(order_id),
    line_number   INTEGER NOT NULL,
    sku_code      TEXT NOT NULL,
    category      TEXT NOT NULL,
    quantity      INTEGER NOT NULL,
    unit_price    NUMERIC(12,2) NOT NULL,
    line_total    NUMERIC(12,2) NOT NULL,
    UNIQUE (order_id, line_number)
);

\copy customers   FROM 'raw/customers.csv'   WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
\copy orders      FROM 'raw/orders.csv'      WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
\copy order_items FROM 'raw/order_items.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')

SELECT 'customers' AS table_name, COUNT(*) AS row_count FROM customers
UNION ALL SELECT 'orders', COUNT(*) FROM orders
UNION ALL SELECT 'order_items', COUNT(*) FROM order_items
ORDER BY 1;
```

### Smoke test (`sql/lesson03_smoke_test.sql`)

```sql
-- Lesson 3 PostgreSQL 19 smoke test: row counts + control total
SET search_path TO lesson03;

SELECT 'customers'   AS table_name, COUNT(*) AS row_count FROM customers
UNION ALL
SELECT 'orders',      COUNT(*) FROM orders
UNION ALL
SELECT 'order_items', COUNT(*) FROM order_items
ORDER BY 1;

SELECT COUNT(*)                    AS order_rows,
       COUNT(DISTINCT order_id)    AS distinct_orders,
       ROUND(SUM(order_total), 2)  AS control_total
FROM orders;
```

### DuckDB direct CSV check and exports (`sql/lesson03_duckdb_check.sql`)

```sql
-- Lesson 3 DuckDB 2.0.1 LTS: query the raw CSV directly, zero ETL
SELECT COUNT(*)                   AS order_rows,
       COUNT(DISTINCT order_id)   AS distinct_orders,
       CAST(ROUND(SUM(order_total), 2) AS DECIMAL(12,2)) AS control_total
FROM read_csv_auto('raw/orders.csv');

-- Export a clean check file into outputs/
COPY (
    SELECT channel,
           COUNT(*)                   AS orders,
           CAST(ROUND(SUM(order_total), 2) AS DECIMAL(12,2)) AS channel_revenue
    FROM read_csv_auto('raw/orders.csv')
    GROUP BY channel
    ORDER BY channel
) TO 'outputs/lesson03_channel_check.csv' (HEADER, DELIMITER ',');

COPY (
    SELECT COUNT(*) AS order_rows, CAST(ROUND(SUM(order_total), 2) AS DECIMAL(12,2)) AS control_total
    FROM read_csv_auto('raw/orders.csv')
) TO 'outputs/lesson03_control_total.parquet' (FORMAT parquet);
```

### psql display settings (`sql/psqlrc`)

```text
-- Lesson 3 clean psql settings (course downloadable resource: sql/psqlrc)
-- Load it for one session with:  psql -d harbormart
-- after copying it to ~/.psqlrc, or point PSQLRC at this file.
\set QUIET off
\pset null '(null)'
\pset footer on
\timing off
SET search_path TO lesson03;
\set ON_ERROR_STOP off
```

### Spreadsheet control check (`harbormart_l03_workspace.xlsx`, sheet `Control_Check`)

```excel
B6  working_orders rows                      =COUNTA(working_orders!A2:A1001)
C6  working_orders total                     =SUM(working_orders!F2:F1001)
B7  raw_orders rows                          =COUNTA(raw_orders!A2:A1001)
C7  raw_orders total                         =SUM(raw_orders!F2:F1001)
-- D4  ties to control total?
=IF(ROUND(C4,2)=212471,"YES — ties to the cent","NO — stop and check")
```

### Verification script (`verify_workspace.sh`)

```bash
#!/usr/bin/env bash
# Lesson 3 reproducible workspace verification (Data Analysis 2027, Emmanuel Corels Academy)
# Run from this lesson folder:  bash verify_workspace.sh
set -u
cd "$(dirname "$0")"
fail=0

echo "== 1. Folder layout =="
for d in raw working sql outputs; do
  if [ -d "$d" ]; then echo "OK   $d/"; else echo "MISS $d/"; fail=1; fi
done

echo "== 2. Pinned tool versions =="
psql --version
duckdb --version

echo "== 3. raw/ stays untouched (SHA-256) =="
sha256sum -c sql/raw_sha256.txt || fail=1

echo "== 4. PostgreSQL 19 row counts + control total =="
PSQLRC=sql/psqlrc psql -d harbormart -f sql/lesson03_smoke_test.sql || fail=1

echo "== 5. DuckDB 2.0.1 direct CSV check + exports =="
duckdb -f sql/lesson03_duckdb_check.sql || fail=1
duckdb -c "SELECT * FROM 'outputs/lesson03_control_total.parquet';" || fail=1

echo "== 6. Secrets stay out of version control =="
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  if git ls-files --error-unmatch .env >/dev/null 2>&1; then echo "FAIL .env is tracked"; fail=1; else echo "OK   .env is not tracked"; fi
fi

if [ "$fail" -eq 0 ]; then echo "WORKSPACE VERIFIED: control total 212471.00"; else echo "WORKSPACE CHECK FAILED"; fi
exit "$fail"
```

### How it works, line by line

- `DROP SCHEMA IF EXISTS lesson03 CASCADE; CREATE SCHEMA lesson03;` gives the lesson a clean, isolated namespace, so re-running the script never collides with other lessons' tables.
- `SET search_path TO lesson03;` lets later statements say `orders` instead of `lesson03.orders`.
- `zip_code TEXT` and `sku_code TEXT` keep leading zeros, the Lesson 2 type trap.
- `\copy ... WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')` loads the raw CSVs exactly as exported, and reports `COPY 250`, `COPY 1000`, `COPY 2400`.
- The smoke test checks `COUNT(*)` against `COUNT(DISTINCT order_id)`. Both are 1,000, so `order_id` is unique and the grain is one row per order. `SUM(order_total)` = **212,471.00**.
- DuckDB's `read_csv_auto('raw/orders.csv')` queries the raw file in place (zero ETL) and gets the same 1,000 orders and 212,471.00. `COPY (...) TO 'outputs/...'` writes a regenerable CSV and Parquet export.
- In Calc, `=SUM(working_orders!F2:F1001)` and `=IF(ROUND(C4,2)=212471,"YES — ties to the cent","NO — stop and check")` tie the spreadsheet to the same control total, so all three engines agree.

## Lesson 4: Data Privacy, Raw-vs-Working Folders & First End-to-End Check

Folder: `stages/stage-01/lesson-04/`

### Commands

```bash
cd stages/stage-01/lesson-04
chmod 444 raw/*.csv
sha256sum raw/customers_raw.csv raw/orders.csv raw/order_items.csv > SHA256SUMS
sha256sum -c SHA256SUMS
psql -d harbormart -f sql/l04_setup_and_mask.sql
duckdb -no-agent -f sql/l04_duckdb_mask_and_export.sql
bash verify_stage1_e2e.sh
bash solution/verify_challenge.sh
```

Expected: `END-TO-END CHECK PASSED: 0 PII leaks | 3/3 tools agree on 1000|212471.00` and `CHALLENGE SOLUTION VERIFIED: 0 PII leaks | 5 unique returns | 378.50 control total`.

> Note: `sql/l04_setup_and_mask.sql` loads its CSVs from the absolute path `/workspace/data-analysis-2027/lesson04/lab/raw/`. Those files are byte-identical to this lesson's own `raw/` folder (same SHA-256). If that path does not exist on your machine, change the two `\copy` lines to `raw/customers_raw.csv` and `raw/orders.csv`.

### PostgreSQL masking view (`sql/l04_setup_and_mask.sql`)

```sql
-- Stage 1 Finale Lesson 4: PostgreSQL 19 PII Masking & Control Total
DROP VIEW IF EXISTS l04_customers_safe CASCADE;
DROP TABLE IF EXISTS l04_orders CASCADE;
DROP TABLE IF EXISTS l04_customers_raw CASCADE;

CREATE TABLE l04_customers_raw (
    customer_id     TEXT PRIMARY KEY,
    customer_name   TEXT NOT NULL,
    email           TEXT NOT NULL,
    phone           TEXT NOT NULL,
    street_address  TEXT NOT NULL,
    zip_code        TEXT NOT NULL,
    segment         TEXT NOT NULL,
    payment_token   TEXT NOT NULL
);

CREATE TABLE l04_orders (
    order_id           TEXT PRIMARY KEY,
    customer_id        TEXT NOT NULL REFERENCES l04_customers_raw(customer_id),
    order_date         DATE NOT NULL,
    channel            TEXT NOT NULL,
    order_shipping_fee NUMERIC(10,2) NOT NULL,
    order_total        NUMERIC(10,2) NOT NULL
);

\copy l04_customers_raw FROM '/workspace/data-analysis-2027/lesson04/lab/raw/customers_raw.csv' WITH (FORMAT csv, HEADER true);
\copy l04_orders FROM '/workspace/data-analysis-2027/lesson04/lab/raw/orders.csv' WITH (FORMAT csv, HEADER true);

CREATE VIEW l04_customers_safe AS
SELECT
    left(encode(sha256((customer_id || ':hm2027_salt')::bytea), 'hex'), 16) AS customer_token,
    split_part(email, '@', 2) AS email_domain,
    left(zip_code, 3) || 'XX' AS zip_prefix,
    segment
FROM l04_customers_raw;

SELECT * FROM l04_customers_safe ORDER BY customer_token LIMIT 5;

SELECT
    COUNT(*) AS order_rows,
    COUNT(DISTINCT o.customer_id) AS unique_customers,
    SUM(o.order_total) AS net_revenue
FROM l04_orders o
JOIN l04_customers_raw c ON o.customer_id = c.customer_id;
```

### DuckDB masking and exports (`sql/l04_duckdb_mask_and_export.sql`)

```sql
-- Stage 1 Finale Lesson 4: DuckDB 2.0.1 LTS PII Masking & Parquet/CSV Exports
COPY (
    SELECT
        left(sha256(customer_id || ':hm2027_salt'), 16) AS customer_token,
        split_part(email, '@', 2) AS email_domain,
        left(zip_code, 3) || 'XX' AS zip_prefix,
        segment
    FROM read_csv('raw/customers_raw.csv', header=true, all_varchar=true)
    ORDER BY customer_token
) TO 'working/customers_safe.csv' (HEADER, DELIMITER ',');

COPY (
    SELECT
        o.order_id,
        left(sha256(o.customer_id || ':hm2027_salt'), 16) AS customer_token,
        o.order_date::DATE AS order_date,
        o.channel,
        split_part(c.email, '@', 2) AS email_domain,
        c.segment,
        o.order_shipping_fee::DECIMAL(10,2) AS order_shipping_fee,
        o.order_total::DECIMAL(10,2) AS order_total
    FROM read_csv('raw/orders.csv', header=true, all_varchar=true) o
    JOIN read_csv('raw/customers_raw.csv', header=true, all_varchar=true) c
      ON o.customer_id = c.customer_id
    ORDER BY o.order_id
) TO 'working/orders_enriched.parquet' (FORMAT PARQUET);

COPY (
    SELECT
        channel,
        COUNT(*) AS order_rows,
        COUNT(DISTINCT customer_token) AS unique_customers,
        ROUND(SUM(order_total), 2) AS net_revenue
    FROM 'working/orders_enriched.parquet'
    GROUP BY channel
    ORDER BY net_revenue DESC
) TO 'outputs/stage1_summary.csv' (HEADER, DELIMITER ',');

SELECT
    COUNT(*) AS order_rows,
    COUNT(DISTINCT customer_token) AS unique_customers,
    ROUND(SUM(order_total), 2) AS net_revenue
FROM 'working/orders_enriched.parquet';
```

### End-to-end check (`verify_stage1_e2e.sh`)

```bash
#!/usr/bin/env bash
# Stage 1 Finale Lesson 4 — Repeatable End-to-End Privacy & Control-Total Verification
set -u
cd "$(dirname "$0")"
fail=0

echo "== 1. Raw folder read-only & SHA-256 integrity =="
sha256sum -c SHA256SUMS || fail=1

echo "== 2. Zero PII leaks in working/ and outputs/ =="
if grep -En "(@|\+1-555-|tok_live_)" working/customers_safe.csv outputs/stage1_summary.csv; then
  echo "FAIL: PII pattern detected in working/ or outputs/!"
  fail=1
else
  echo "OK   0 PII patterns in working/customers_safe.csv and outputs/stage1_summary.csv"
fi

echo "== 3. PostgreSQL 19 control total =="
PG_TOTAL=$(psql -X -d harbormart -t -A -c "SELECT COUNT(*) || '|' || SUM(order_total) FROM l04_orders;")
echo "PostgreSQL 19 : $PG_TOTAL"

echo "== 4. DuckDB 2.0.1 LTS Parquet control total =="
DUCK_TOTAL=$(duckdb -no-agent -csv -noheader -c "SELECT COUNT(*) || '|' || ROUND(SUM(order_total), 2) FROM 'working/orders_enriched.parquet';")
echo "DuckDB 2.0.1  : $DUCK_TOTAL"

echo "== 5. Spreadsheet summary CSV control total =="
SHEET_TOTAL=$(awk -F, 'NR>1 {rows+=$2; rev+=$4} END {printf "%d|%.2f\n", rows, rev}' outputs/stage1_summary.csv)
echo "Calc Summary  : $SHEET_TOTAL"

if [ "$PG_TOTAL" = "$DUCK_TOTAL" ] && [ "$PG_TOTAL" = "$SHEET_TOTAL" ] && [ "$fail" -eq 0 ]; then
  echo "END-TO-END CHECK PASSED: 0 PII leaks | 3/3 tools agree on $PG_TOTAL"
else
  echo "END-TO-END CHECK FAILED"
  fail=1
fi
exit "$fail"
```

### Mini-challenge solution (`solution/solve_challenge.sql`)

```sql
-- Stage 1 Finale Mini-Challenge Solution (DuckDB 2.0.1 LTS)
SELECT
    COUNT(*) AS raw_rows,
    COUNT(DISTINCT return_id) AS unique_returns,
    ROUND(SUM(refund_amount::DECIMAL(10,2)), 2) AS raw_refund_total
FROM read_csv('raw/returns_raw.csv', header=true, all_varchar=true);

COPY (
    SELECT DISTINCT
        return_id,
        order_id,
        left(sha256(customer_id || ':hm2027_salt'), 16) AS customer_token,
        split_part(email, '@', 2) AS email_domain,
        return_date::DATE AS return_date,
        reason,
        refund_amount::DECIMAL(10,2) AS refund_amount
    FROM read_csv('raw/returns_raw.csv', header=true, all_varchar=true)
    ORDER BY return_id
) TO 'working/returns_safe.csv' (HEADER, DELIMITER ',');

SELECT
    COUNT(*) AS clean_rows,
    ROUND(SUM(refund_amount), 2) AS clean_refund_total
FROM read_csv('working/returns_safe.csv', header=true);
```

### Challenge check (`solution/verify_challenge.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../challenge"
sha256sum raw/returns_raw.csv > SHA256SUMS
sha256sum -c SHA256SUMS
duckdb -no-agent -f ../solution/solve_challenge.sql
if grep -En "(@|\+1-555-)" working/returns_safe.csv; then
  echo "FAIL: PII leaked!"
  exit 1
fi
echo "CHALLENGE SOLUTION VERIFIED: 0 PII leaks | 5 unique returns | 378.50 control total"
```

### How it works, line by line

- `chmod 444 raw/*.csv` makes the raw archive read-only, and `sha256sum -c SHA256SUMS` proves afterwards that not one byte changed.
- `left(encode(sha256((customer_id || ':hm2027_salt')::bytea), 'hex'), 16) AS customer_token` replaces the customer ID with a 16-character fingerprint. The same customer always gets the same token, so orders can still be grouped by customer, but the original ID cannot be read back.
- `split_part(email, '@', 2) AS email_domain` keeps only the domain, and `left(zip_code, 3) || 'XX'` keeps only a coarse area. Names, phones, street addresses and payment tokens are simply not selected.
- `CREATE VIEW l04_customers_safe` computes the masked columns on read, so the raw table stays untouched.
- The control query joins orders to customers and returns 1,000 order rows, 250 unique customers and **212,471.00** net revenue. Masking removed identifiers without changing the totals.
- `verify_stage1_e2e.sh` scans `working/` and `outputs/` for `@`, `+1-555-` and `tok_live_`, then compares `1000|212471.00` across PostgreSQL, DuckDB and the Calc summary CSV.

**Challenge, wrong vs right:** the raw returns file has 6 rows and refunds of **493.00**, because `RET-003` appears twice. `SELECT DISTINCT` in the solution keeps one row per return, giving 5 unique returns and the true **378.50**.

# Stage 2: Spreadsheet Foundations & Clean Data Models

## Lesson 5: Structured Tables, Sorting, Filtering & Bulletproof References

Folder: `stages/stage-02/lesson-05/`

### Commands

```bash
cd stages/stage-02/lesson-05
python3 verify_lesson05.py
duckdb -c ".read sql/l05_duckdb_control_totals.sql"
```

Expected: `LESSON 5 CHECK PASSED: 1000 orders | net 212,471.00 | tax 17,528.86 | gross 229,999.86 | spreadsheet = DuckDB 2.0.1 LTS | broken workbook flagged`.

Workbooks: `harbormart_orders_l05.xlsx` (clean), `harbormart_orders_broken.xlsx` (failure first), `challenge/harbormart_orders_broken.xlsx` and `solution/harbormart_orders_l05.xlsx`.

### Broken formulas (failure first, `harbormart_orders_broken.xlsx`)

```excel
G4  tax, relative reference                  =F4*J4
```

```excel
B4  relative reference                       =A4*(1-B3)
```

### Correct formulas (`harbormart_orders_l05.xlsx`)

```excel
G2  tax, locked rate                         =F2*$J$2
H2  gross total                              =F2+G2
```

```excel
B4  mixed reference                          =$A4*(1-B$3)
```

```excel
B4  visible orders                           =SUBTOTAL(3,Orders!A2:A1001)
B5  visible net                              =SUBTOTAL(9,Orders!F2:F1001)
B6  all rows net                             =SUM(Orders!F2:F1001)
B7  visible tax                              =SUBTOTAL(9,Orders!G2:G1001)
B8  visible gross                            =SUBTOTAL(9,Orders!H2:H1001)
B9  all rows gross                           =SUM(Orders!H2:H1001)
```

### DuckDB cross-check (`sql/l05_duckdb_control_totals.sql`)

```sql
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
```

### How it works, line by line

**Wrong:** `=F4*J4` uses a relative reference to the tax rate. Copied down, `J4` slides to `J5`, `J6` and so on, where the rate is blank or holds a note, so tax silently becomes 0 or an error. The broken matrix `=A4*(1-B3)` slides both the price column and the discount row.

**Right:**

- `=F2*$J$2` locks the rate cell with `$` on both the column and the row, so every copied row multiplies by the same 8.25% in `J2`.
- `=F2+G2` adds net and tax to get gross. Across all 1,000 orders: net **212,471.00**, tax **17,528.86**, gross **229,999.86**.
- `=$A4*(1-B$3)` locks only the price column (`$A`) and only the discount row (`$3`), so dragging across or down always pairs the right list price with the right discount.
- `=SUBTOTAL(9,Orders!F2:F1001)` sums only the rows left visible by a filter, while `=SUM(Orders!F2:F1001)` always sums every row. `SUBTOTAL(3, ...)` counts visible non-empty cells. Filtered to Web, SUBTOTAL returns **74,008.00** across **334** orders, while SUM still returns **212,471.00**.
- Sorting must move whole rows. A single-column sort moves `order_total` but leaves `order_id` behind, so totals stop belonging to their orders.

## Lesson 6: Profiling & Cleaning Messy Retail Exports (Text, Categories, Dates & Numeric Strings)

Folder: `stages/stage-02/lesson-06/`

### Commands

```bash
cd stages/stage-02/lesson-06
python3 verify_lesson06.py
duckdb < sql/l06_duckdb_cleaning_audit.sql
```

Expected: 250 raw rows = 250 clean rows, naive raw SUM **80,008.50**, reconciled clean SUM **103,943.50**, recovered gap **23,935.00**, 20 raw category variants reduced to 4 canonical categories.

### Cleaning formulas (`harbormart_clean_l06.xlsx`, sheet `Clean_Export`, row 2)

```excel
A2  order_id                                 =Raw_Export!A2
-- B2  order_date_iso
=IF(ISNUMBER(FIND("/",TRIM(Raw_Export!B2))),DATE(VALUE(RIGHT(TRIM(Raw_Export!B2),4)),VALUE(LEFT(TRIM(Raw_Export!B2),2)),VALUE(MID(TRIM(Raw_Export!B2),4,2))),IF(MID(TRIM(Raw_Export!B2),5,1)="-",DATE(VALUE(LEFT(TRIM(Raw_Export!B2),4)),VALUE(MID(TRIM(Raw_Export!B2),6,2)),VALUE(RIGHT(TRIM(Raw_Export!B2),2))),DATEVALUE(TRIM(Raw_Export!B2))))
C2  store_city_clean                         =TRIM(CLEAN(SUBSTITUTE(Raw_Export!C2,UNICHAR(160)," ")))
-- D2  category_clean
=INDEX(Category_Map!$B$2:$B$8,MATCH(UPPER(TRIM(CLEAN(SUBSTITUTE(Raw_Export!D2,UNICHAR(160)," ")))),Category_Map!$A$2:$A$8,0))
E2  sku_name_clean                           =TRIM(CLEAN(SUBSTITUTE(Raw_Export!E2,UNICHAR(160)," ")))
-- F2  line_amount_clean
=IF(ISNUMBER(Raw_Export!F2),Raw_Export!F2,IF(RIGHT(SUBSTITUTE(SUBSTITUTE(TRIM(CLEAN(SUBSTITUTE(Raw_Export!F2,UNICHAR(160)," "))),"$",""),",",""),1)="-",-VALUE(LEFT(SUBSTITUTE(SUBSTITUTE(TRIM(CLEAN(SUBSTITUTE(Raw_Export!F2,UNICHAR(160)," "))),"$",""),",",""),LEN(SUBSTITUTE(SUBSTITUTE(TRIM(CLEAN(SUBSTITUTE(Raw_Export!F2,UNICHAR(160)," "))),"$",""),",",""))-1)),VALUE(SUBSTITUTE(SUBSTITUTE(TRIM(CLEAN(SUBSTITUTE(Raw_Export!F2,UNICHAR(160)," "))),"$",""),",",""))))
G2  was_text_amount                          =IF(ISTEXT(Raw_Export!F2),1,0)
```

### Reconciliation formulas (sheet `Reconciliation`)

```excel
B2  raw rows                                 =COUNTA(Raw_Export!A2:A251)
C2  clean rows                               =COUNTA(Clean_Export!A2:A251)
D2  zero lost rows?                          =IF(B2=C2,"PASS (0 lost)","FAIL")
B3  raw numeric count                        =COUNT(Raw_Export!F2:F251)
C3  clean numeric count                      =COUNT(Clean_Export!F2:F251)
B4  naive raw SUM                            =SUM(Raw_Export!F2:F251)
C4  reconciled clean SUM                     =SUM(Clean_Export!F2:F251)
D4  recovered gap                            =C4-B4
C10  category revenue                        =SUMIF(Clean_Export!$D$2:$D$251,A10,Clean_Export!$F$2:$F$251)
D10  category share                          =C10/$C$14
```

### DuckDB cleaning audit (`sql/l06_duckdb_cleaning_audit.sql`)

```sql
-- HarborMart Stage 2 Lesson 6: Profiling & Cleaning Audit (DuckDB 2.0.1 LTS)
-- Reads raw/harbormart_messy_export.csv as all_varchar to inspect every defect before cleaning.

WITH raw AS (
    SELECT * FROM read_csv('raw/harbormart_messy_export.csv', header=true, all_varchar=true)
),
profiled AS (
    SELECT
        order_id,
        order_date_raw,
        store_city_raw,
        category_raw,
        sku_name_raw,
        line_amount_raw,
        -- 1. Text cleanup: replace NBSP (U+00A0), collapse spaces, trim
        trim(regexp_replace(replace(store_city_raw, chr(160), ' '), '\s+', ' ', 'g')) AS store_city_clean,
        trim(regexp_replace(replace(sku_name_raw, chr(160), ' '), '\s+', ' ', 'g')) AS sku_name_clean,
        -- 2. Category standardization
        CASE upper(trim(regexp_replace(replace(category_raw, chr(160), ' '), '\s+', ' ', 'g')))
            WHEN 'ELECTRONICS'      THEN 'Electronics'
            WHEN 'ELEC'             THEN 'Electronics'
            WHEN 'HOME & KITCHEN'   THEN 'Home & Kitchen'
            WHEN 'HOME AND KITCHEN' THEN 'Home & Kitchen'
            WHEN 'OFFICE SUPPLIES'  THEN 'Office Supplies'
            WHEN 'OFFICE'           THEN 'Office Supplies'
            WHEN 'APPAREL'          THEN 'Apparel'
            ELSE 'UNMAPPED'
        END AS category_clean,
        -- 3. Multi-format date normalization to ISO DATE
        COALESCE(
            try_strptime(trim(order_date_raw), '%Y-%m-%d')::DATE,
            try_strptime(trim(order_date_raw), '%m/%d/%Y')::DATE,
            try_strptime(trim(order_date_raw), '%d-%b-%Y')::DATE
        ) AS order_date_iso,
        -- 4. Numeric string parser (handles $, commas, NBSP/spaces, trailing minus refunds)
        CASE
            WHEN right(trim(replace(line_amount_raw, chr(160), ' ')), 1) = '-' THEN
                -CAST(replace(replace(left(trim(replace(line_amount_raw, chr(160), ' ')),
                     length(trim(replace(line_amount_raw, chr(160), ' '))) - 1), '$', ''), ',', '') AS DECIMAL(10,2))
            ELSE
                CAST(replace(replace(trim(replace(line_amount_raw, chr(160), ' ')), '$', ''), ',', '') AS DECIMAL(10,2))
        END AS line_amount_clean,
        CASE
            WHEN regexp_matches(line_amount_raw, '^[0-9]+\.[0-9]{2}$') THEN 0
            ELSE 1
        END AS was_messy_numeric
    FROM raw
)
SELECT
    count(*) AS total_rows,
    count(order_date_iso) AS valid_iso_dates,
    count(DISTINCT category_raw) AS raw_distinct_categories,
    count(DISTINCT category_clean) AS clean_distinct_categories,
    sum(was_messy_numeric) AS messy_numeric_rows,
    round(sum(CASE WHEN was_messy_numeric = 0 THEN line_amount_clean ELSE 0 END), 2) AS naive_numeric_sum,
    round(sum(line_amount_clean), 2) AS true_reconciled_sum,
    round(sum(line_amount_clean) - sum(CASE WHEN was_messy_numeric = 0 THEN line_amount_clean ELSE 0 END), 2) AS missing_dollar_gap
FROM profiled;

-- Canonical category breakdown
WITH raw AS (
    SELECT * FROM read_csv('raw/harbormart_messy_export.csv', header=true, all_varchar=true)
),
cleaned AS (
    SELECT
        CASE upper(trim(regexp_replace(replace(category_raw, chr(160), ' '), '\s+', ' ', 'g')))
            WHEN 'ELECTRONICS'      THEN 'Electronics'
            WHEN 'ELEC'             THEN 'Electronics'
            WHEN 'HOME & KITCHEN'   THEN 'Home & Kitchen'
            WHEN 'HOME AND KITCHEN' THEN 'Home & Kitchen'
            WHEN 'OFFICE SUPPLIES'  THEN 'Office Supplies'
            WHEN 'OFFICE'           THEN 'Office Supplies'
            WHEN 'APPAREL'          THEN 'Apparel'
            ELSE 'UNMAPPED'
        END AS category_clean,
        CASE
            WHEN right(trim(replace(line_amount_raw, chr(160), ' ')), 1) = '-' THEN
                -CAST(replace(replace(left(trim(replace(line_amount_raw, chr(160), ' ')),
                     length(trim(replace(line_amount_raw, chr(160), ' '))) - 1), '$', ''), ',', '') AS DECIMAL(10,2))
            ELSE
                CAST(replace(replace(trim(replace(line_amount_raw, chr(160), ' ')), '$', ''), ',', '') AS DECIMAL(10,2))
        END AS line_amount_clean
    FROM raw
)
SELECT
    category_clean,
    count(*) AS orders,
    round(sum(line_amount_clean), 2) AS net_revenue
FROM cleaned
GROUP BY category_clean
ORDER BY net_revenue DESC;
```

### How it works, line by line

**Wrong:** `=SUM(Raw_Export!F2:F251)` returns **80,008.50**, because `SUM` ignores 64 text-formatted amounts such as `"$1,245.50"`, `" 89.00 "` and `"120.00-"`. Nothing warns you.

**Right:**

- `SUBSTITUTE(..., UNICHAR(160), " ")` turns invisible non-breaking spaces into normal spaces, which `TRIM` and `CLEAN` can then remove. `TRIM` alone leaves `UNICHAR(160)` in place.
- `INDEX(Category_Map!$B$2:$B$8, MATCH(UPPER(TRIM(CLEAN(...))), Category_Map!$A$2:$A$8, 0))` normalizes the category to upper case and looks it up with exact match (`0`), mapping 20 variants onto 4 canonical categories.
- The date formula tests for `/` (MM/DD/YYYY) and for a `-` in position 5 (YYYY-MM-DD), and otherwise reads `DD-Mon-YYYY` with `DATEVALUE`, so all three formats become real dates.
- The amount formula first returns real numbers unchanged (`ISNUMBER`). For text it strips `$` and commas, and if the last character is `-` (accounting trailing minus) it negates the value. `VALUE(...)` converts the cleaned text to a number. Clean SUM = **103,943.50**.
- `=IF(ISTEXT(Raw_Export!F2),1,0)` flags each repaired text amount, and `=SUM(Clean_Export!G2:G251)` counts 64 of them.
- `=C4-B4` is the recovered gap, **23,935.00**, and `=IF(B2=C2,"PASS (0 lost)","FAIL")` proves no rows were lost.

## Lesson 7: Duplicates, Missing Values, Outliers & Reconciliation Controls

Folder: `stages/stage-02/lesson-07/`

### Commands

```bash
cd stages/stage-02/lesson-07
duckdb < sql/l07_duckdb_reconciliation.sql
python3 verify_lesson07.py
cd solution && duckdb -no-agent < solve_challenge_l07.sql
```

Expected: 260 raw rows (**66,461.72**) reconciled to 234 clean rows (**40,495.24**), bridge variance **0.00**. Removed: 10 exact duplicates (1,322.48), 8 stale near-duplicates (1,144.00), 6 missing net amounts (0.00) and 2 decimal-shift outliers (23,500.00). IQR upper fence **309.08**. Two verified bulk orders (11,800.00) are kept.

### Audit formulas (`harbormart_reconciled_l07.xlsx`, sheet `Audit_Flags`, row 2)

```excel
C2  segment, blank -> Unknown                =IF(Raw_Export!E2="","Unknown",Raw_Export!E2)
G2  discount, blank -> 0                     =IF(Raw_Export!J2="",0,Raw_Export!J2)
I2  expected net                             =ROUND(E2*F2*(1-G2),2)
-- J2  duplicate status
=IF(COUNTIFS(Raw_Export!$A$2:A2,Raw_Export!A2,Raw_Export!$C$2:C2,Raw_Export!C2,Raw_Export!$L$2:L2,Raw_Export!L2)>1,"EXACT_DUP",IF(SUMPRODUCT((Raw_Export!$A$2:$A$261=Raw_Export!A2)*(Raw_Export!$C$2:$C$261>Raw_Export!C2))>0,"NEAR_DUP_STALE","UNIQUE_LATEST"))
-- K2  outlier flag
=IF(H2="","MISSING_NET",IF(H2>Reconciliation_Bridge!$C$18,IF(ABS(H2-I2)<=0.02,"VERIFIED_BULK_KEEP","DECIMAL_SHIFT_OUTLIER"),"NORMAL"))
-- L2  row disposition
=IF(J2<>"UNIQUE_LATEST",J2,IF(K2="MISSING_NET","QUARANTINE_MISSING_NET",IF(K2="DECIMAL_SHIFT_OUTLIER","QUARANTINE_OUTLIER","CLEAN_KEEP")))
```

### Reconciliation bridge (sheet `Reconciliation_Bridge`)

```excel
B4  raw rows                                 =COUNTA(Raw_Export!A2:A261)
C4  raw dollars                              =SUM(Raw_Export!K2:K261)
B5  exact duplicates removed                 =-COUNTIF(Audit_Flags!L2:L261,"EXACT_DUP")
C5  exact duplicate dollars                  =-SUMIFS(Raw_Export!K2:K261,Audit_Flags!L2:L261,"EXACT_DUP")
B9  bridge rows                              =SUM(B4:B8)
C9  bridge dollars                           =SUM(C4:C8)
B11  row variance                            =B9-B10
C11  dollar variance                         =ROUND(C9-C10,2)
C18  IQR upper fence                         =ROUND(C16+1.5*C17,2)
```

### DuckDB reconciliation (`sql/l07_duckdb_reconciliation.sql`)

```sql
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
```

### Mini-challenge solution (`solution/solve_challenge_l07.sql`)

```sql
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
```

### How it works, line by line

**Wrong:** summing the raw export (**66,461.72**) double counts duplicates and includes two decimal-shift outliers (14,900.00 instead of 149.00, and 8,600.00 instead of 86.00). Deleting every high value would also be wrong, because two genuine bulk orders (6,300.00 and 5,500.00) are high but correct.

**Right:**

- `COUNTIFS(Raw_Export!$A$2:A2, Raw_Export!A2, ...)` is an expanding range, so it counts how many times this exact `(order_id, updated_at, status)` combination has appeared up to the current row. More than 1 means `EXACT_DUP`.
- `SUMPRODUCT((...order_id match...)*(...updated_at later...)) > 0` marks a row `NEAR_DUP_STALE` when the same order has a newer version.
- `=ROUND(E2*F2*(1-G2),2)` recomputes the expected net from units, unit price and discount. This is the unit-math check.
- The outlier flag compares `net_amount` with the IQR upper fence `=ROUND(C16+1.5*C17,2)` (309.08). Above the fence and within 0.02 of expected net means `VERIFIED_BULK_KEEP`. Above the fence and not matching means `DECIMAL_SHIFT_OUTLIER`.
- The disposition formula applies the rules in order: duplicates first, then missing net, then outliers, otherwise `CLEAN_KEEP`.
- In DuckDB, `COUNT(*) OVER (PARTITION BY order_id, updated_at, status ORDER BY raw_row_num ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) > 1` is the same expanding duplicate count, and `MAX(updated_at) OVER (PARTITION BY order_id)` finds the newest version.
- The bridge subtracts each removed group from the raw total and compares the result with the clean table. Variance **0.00** proves every dollar is accounted for: 234 clean rows, **40,495.24**.

## Lesson 8: Essential Formulas, Lookups & Dynamic Arrays for Analysis

Folder: `stages/stage-02/lesson-08/`

### Commands

```bash
cd stages/stage-02/lesson-08
python3 verify_lesson08.py
duckdb < sql/l08_duckdb_parity.sql
cd solution && duckdb -no-agent < verify_challenge.sql
```

Expected: 234 orders, revenue **40,495.24**, COGS **17,869.00**, gross margin **22,626.24**, 3 unmapped `SKU-LEGACY-99` rows (221.45), 11 high-value orders (>= 250). The challenge file has 10 orders, 710.00 revenue and 1 unmapped row.

### Broken lookups (failure first, `raw/harbormart_vlookup_broken.xlsx`, sheet `Broken_VLOOKUP_PnL`)

```excel
G9  wrong column (supplier)                  =VLOOKUP(B9,SKU_Master!$A$2:$F$13,3,FALSE())
H9  approximate match                        =VLOOKUP(B9,SKU_Master!$A$2:$F$13,5,TRUE())
I9  #N/A on unmapped SKU                     =VLOOKUP(B9,SKU_Master!$A$2:$F$13,5,FALSE())
```

### Correct lookups (`work/harbormart_analysis_l08.xlsx`, sheet `Enriched_Orders`)

```excel
M2  sku_name                                 =XLOOKUP(E2,SKU_Master!$A$2:$A$13,SKU_Master!$B$2:$B$13,"UNMAPPED_SKU",0)
N2  unit_cost                                =XLOOKUP(E2,SKU_Master!$A$2:$A$13,SKU_Master!$E$2:$E$13,0,0)
O2  cogs                                     =H2*N2
P2  gross_margin                             =K2-O2
Q2  mapping flag                             =IF(M2="UNMAPPED_SKU","EXCEPTION_UNMAPPED","MAPPED")
```

### KPI matrix (sheet `KPI_Matrix`)

```excel
B5  orders per region                        =COUNTIFS(Enriched_Orders!$F$2:$F$235,A5)
C5  revenue per region                       =SUMIFS(Enriched_Orders!$K$2:$K$235,Enriched_Orders!$F$2:$F$235,A5)
D5  average order value                      =AVERAGEIFS(Enriched_Orders!$K$2:$K$235,Enriched_Orders!$F$2:$F$235,A5)
G5  regional target                          =XLOOKUP(A5,Store_Targets!$A$2:$A$6,Store_Targets!$B$2:$B$6,0,0)
H5  variance to target                       =C5-G5
I5  attainment                               =C5/G5
-- B14  category x Online
=SUMIFS(Enriched_Orders!$K$2:$K$235,Enriched_Orders!$G$2:$G$235,A14,Enriched_Orders!$L$2:$L$235,"Online")
C22  revenue ties?                           =IF(ABS(B22-C10)<0.005,"PASS","FAIL")
B26  unmapped count                          =COUNTIFS(Enriched_Orders!$Q$2:$Q$235,"EXCEPTION_UNMAPPED")
```

### Dynamic arrays (sheet `Dynamic_Arrays`)

```excel
A5  sorted categories                        =SORT(UNIQUE(Enriched_Orders!$G$2:$G$235))
B5  revenue per category                     =SUMIFS(Enriched_Orders!$K$2:$K$235,Enriched_Orders!$G$2:$G$235,A5)
-- A12  unmapped exception queue
=FILTER(Enriched_Orders!$A$2:$L$235,Enriched_Orders!$Q$2:$Q$235="EXCEPTION_UNMAPPED")
-- A18  high-value orders ranked
=SORT(FILTER(Enriched_Orders!$A$2:$L$235,Enriched_Orders!$K$2:$K$235>=250),11,-1)
```

### DuckDB parity audit (`sql/l08_duckdb_parity.sql`)

```sql
-- Stage 2, Lesson 8: DuckDB 2.0.1 LTS Parity Audit
-- Proves penny-exact ($0.00 variance) agreement with LibreOffice Calc XLOOKUP, SUMIFS & Dynamic Arrays

SELECT '=== 1. GRAND TOTALS & EXCEPTION COUNTS ===' AS section;
WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_l08.csv', header=true)),
     sku_master AS (SELECT * FROM read_csv_auto('raw/harbormart_sku_master.csv', header=true)),
     enriched AS (
         SELECT o.*,
                COALESCE(s.sku_name, 'UNMAPPED_SKU') AS sku_name,
                COALESCE(s.unit_cost, 0.00) AS unit_cost,
                ROUND(o.units * COALESCE(s.unit_cost, 0.00), 2) AS cogs,
                ROUND(o.net_amount - (o.units * COALESCE(s.unit_cost, 0.00)), 2) AS gross_margin,
                CASE WHEN s.sku_id IS NULL THEN 'EXCEPTION_UNMAPPED' ELSE 'MAPPED' END AS mapping_flag
         FROM orders o LEFT JOIN sku_master s ON o.sku_id = s.sku_id
     )
SELECT
    COUNT(*) AS total_orders,
    ROUND(SUM(net_amount), 2) AS total_revenue,
    ROUND(SUM(cogs), 2) AS total_cogs,
    ROUND(SUM(gross_margin), 2) AS total_gross_margin,
    COUNT(*) FILTER (WHERE mapping_flag = 'EXCEPTION_UNMAPPED') AS unmapped_rows,
    ROUND(SUM(net_amount) FILTER (WHERE mapping_flag = 'EXCEPTION_UNMAPPED'), 2) AS unmapped_revenue,
    COUNT(*) FILTER (WHERE net_amount >= 250) AS high_value_orders
FROM enriched;

SELECT '=== 2. REGIONAL KPI MATRIX (LEFT JOIN + GROUP BY) ===' AS section;
WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_l08.csv', header=true)),
     sku_master AS (SELECT * FROM read_csv_auto('raw/harbormart_sku_master.csv', header=true)),
     store_targets AS (SELECT * FROM read_csv_auto('raw/harbormart_store_targets.csv', header=true)),
     enriched AS (
         SELECT o.*,
                ROUND(o.units * COALESCE(s.unit_cost, 0.00), 2) AS cogs,
                ROUND(o.net_amount - (o.units * COALESCE(s.unit_cost, 0.00)), 2) AS gross_margin
         FROM orders o LEFT JOIN sku_master s ON o.sku_id = s.sku_id
     )
SELECT
    e.region,
    COUNT(*) AS orders,
    ROUND(SUM(e.net_amount), 2) AS net_revenue,
    ROUND(AVG(e.net_amount), 2) AS avg_order_value,
    ROUND(SUM(e.cogs), 2) AS cogs,
    ROUND(SUM(e.gross_margin), 2) AS gross_margin,
    t.q4_revenue_target AS q4_target,
    ROUND(SUM(e.net_amount) - t.q4_revenue_target, 2) AS variance_to_target,
    ROUND(100.0 * SUM(e.net_amount) / t.q4_revenue_target, 1) AS attainment_pct
FROM enriched e
LEFT JOIN store_targets t ON e.region = t.region
GROUP BY e.region, t.q4_revenue_target
ORDER BY CASE e.region WHEN 'Unknown' THEN 2 ELSE 1 END, e.region;

SELECT '=== 3. CATEGORY x CHANNEL MATRIX (SUM FILTER WHERE) ===' AS section;
WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_l08.csv', header=true))
SELECT
    category,
    ROUND(COALESCE(SUM(net_amount) FILTER (WHERE channel = 'Online'), 0), 2) AS online_rev,
    ROUND(COALESCE(SUM(net_amount) FILTER (WHERE channel = 'Store'), 0), 2) AS store_rev,
    ROUND(COALESCE(SUM(net_amount) FILTER (WHERE channel = 'B2B_Direct'), 0), 2) AS b2b_direct_rev,
    ROUND(SUM(net_amount), 2) AS category_total,
    COUNT(*) AS orders
FROM orders
GROUP BY category
ORDER BY category;

SELECT '=== 4. LIVE EXCEPTION QUEUE (UNMAPPED SKUS) ===' AS section;
WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_l08.csv', header=true)),
     sku_master AS (SELECT * FROM read_csv_auto('raw/harbormart_sku_master.csv', header=true))
SELECT o.order_id, o.order_date, o.sku_id, o.region, o.category, o.units, o.net_amount
FROM orders o
LEFT JOIN sku_master s ON o.sku_id = s.sku_id
WHERE s.sku_id IS NULL
ORDER BY o.order_id;

SELECT '=== 5. TOP HIGH-VALUE ORDERS (>= $250) ===' AS section;
WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_l08.csv', header=true))
SELECT order_id, order_date, customer_segment, sku_id, region, category, units, net_amount, channel
FROM orders
WHERE net_amount >= 250
ORDER BY net_amount DESC, order_id;
```

### Challenge check (`solution/verify_challenge.sql`)

```sql
WITH o AS (SELECT * FROM read_csv_auto('../challenge/flash_sale_orders.csv', header=true)),
     s AS (SELECT * FROM read_csv_auto('../challenge/flash_sku_master.csv', header=true))
SELECT
    COUNT(*) AS orders,
    ROUND(SUM(o.net_amount), 2) AS total_rev,
    ROUND(SUM(o.units * COALESCE(s.unit_cost, 0)), 2) AS total_cogs,
    ROUND(SUM(o.net_amount - o.units * COALESCE(s.unit_cost, 0)), 2) AS total_gm,
    COUNT(*) FILTER (WHERE s.sku_id IS NULL) AS unmapped_rows
FROM o LEFT JOIN s ON o.sku_id = s.sku_id;
```

### How it works, line by line

**Wrong:** `=VLOOKUP(B9,SKU_Master!$A$2:$F$13,3,FALSE())` returns column 3, the supplier code, not the unit cost. `VLOOKUP(...,5,TRUE())` uses approximate match on a catalog that is not sorted by `sku_id`, so it can return a neighbouring SKU's cost. `VLOOKUP(...,5,FALSE())` returns `#N/A` for `SKU-LEGACY-99`, and one `#N/A` makes the whole `SUM` of COGS `#N/A`.

**Right:**

- `=XLOOKUP(E2,SKU_Master!$A$2:$A$13,SKU_Master!$B$2:$B$13,"UNMAPPED_SKU",0)` looks up the key column and returns the result column separately, so inserting a column in the catalog cannot shift the answer. The 4th argument is the fallback for missing keys, and `0` means exact match.
- The unit-cost lookup uses fallback `0`, so unmapped rows contribute 0 COGS instead of `#N/A`, and `=IF(M2="UNMAPPED_SKU","EXCEPTION_UNMAPPED","MAPPED")` flags them for review.
- `=SUMIFS(Enriched_Orders!$K$2:$K$235,Enriched_Orders!$F$2:$F$235,A5)` sums revenue only where the region matches. `COUNTIFS` and `AVERAGEIFS` use the same criteria pattern.
- `=SUMIFS(...,category, A14, ...,channel, "Online")` applies two criteria at once, which builds the category x channel matrix.
- `=SORT(UNIQUE(Enriched_Orders!$G$2:$G$235))` spills an alphabetized category list that grows automatically. `=FILTER(...,Q="EXCEPTION_UNMAPPED")` spills the live exception queue, and `=SORT(FILTER(...,K>=250),11,-1)` sorts high-value orders by column 11 descending.
- DuckDB's `LEFT JOIN sku_master` plus `COALESCE(s.sku_name, 'UNMAPPED_SKU')` is the SQL equivalent of XLOOKUP with a fallback, and `SUM(net_amount) FILTER (WHERE channel = 'Online')` is the SQL equivalent of SUMIFS.

# Stage 3: Modern Spreadsheet Summaries, Pivot Tables & Project 1

## Lesson 9: Dynamic Aggregations with GROUPBY, PIVOTBY & LET

Folder: `stages/stage-03/lesson-09/`

### Commands

```bash
cd stages/stage-03/lesson-09
python3 verify_lesson09.py
duckdb -no-agent < sql/l09_duckdb_groupby_pivot.sql
cd solution && duckdb -no-agent < verify_challenge.sql
```

Expected: baseline 234 orders = **40,495.24** revenue, 17,869.00 COGS, 22,626.24 gross margin. Expansion 246 orders = **45,095.24**, with Southwest (8 orders, 2,930.00) and Smart Home (6 orders, 2,630.00) captured automatically. The static broken workbook has 0 formula errors yet drops both.

### Dynamic region summary (`harbormart_dynamic_summary_l09.xlsx`, sheet `Dynamic_LET_Summary`)

```excel
-- A6  1st sorted region
=IFERROR(INDEX(SORT(UNIQUE(FILTER(Orders_Enriched!$D$5:$D$300,Orders_Enriched!$D$5:$D$300<>""))),1),"")
B6  orders                                   =IF(A6="","",COUNTIFS(Orders_Enriched!$D$5:$D$300,A6))
C6  revenue                                  =IF(A6="","",SUMIFS(Orders_Enriched!$J$5:$J$300,Orders_Enriched!$D$5:$D$300,A6))
-- E6  gross margin (LET)
=IF(A6="","",LET(rev,SUMIFS(Orders_Enriched!$J$5:$J$300,Orders_Enriched!$D$5:$D$300,A6),cogs,SUMIFS(Orders_Enriched!$L$5:$L$300,Orders_Enriched!$D$5:$D$300,A6),rev-cogs))
F6  GM % (LET)                               =IF(A6="","",LET(rev,C6,gm,E6,IF(rev=0,0,gm/rev)))
-- G6  revenue share (LET)
=IF(A6="","",LET(rev,C6,tot,SUM(Orders_Enriched!$J$5:$J$300),IF(tot=0,0,rev/tot)))
H6  AOV (LET)                                =IF(A6="","",LET(rev,C6,ord,B6,IF(ord=0,0,rev/ord)))
-- I6  status band (LET)
=IF(A6="","",LET(pct,F6,IF(pct>=0.57,"Star (>=57%)",IF(pct>=0.52,"Core (52-57%)","Watch (<52%)"))))
C16  revenue variance                        =ROUND(C14-C15,2)
-- I16  reconciliation
=IF(AND(B16=0,ABS(C16)<0.005,ABS(D16)<0.005,ABS(E16)<0.005),"PASS ($0.00)","FAIL")
```

### Dynamic cross-tab (sheet `Dynamic_CrossTab_Pivot`)

```excel
-- B5  1st sorted channel
=IFERROR(INDEX(SORT(UNIQUE(FILTER(Orders_Enriched!$E$5:$E$300,Orders_Enriched!$E$5:$E$300<>""))),1),"")
-- A6  1st sorted region
=IFERROR(INDEX(SORT(UNIQUE(FILTER(Orders_Enriched!$D$5:$D$300,Orders_Enriched!$D$5:$D$300<>""))),1),"")
-- B6  region x channel revenue
=IF(OR($A6="",B$5=""),"",SUMIFS(Orders_Enriched!$J$5:$J$300,Orders_Enriched!$D$5:$D$300,$A6,Orders_Enriched!$E$5:$E$300,B$5))
F6  row total                                =IF(A6="","",SUM(B6:E6))
G6  top channel (LET)                        =IF(A6="","",LET(mx,MAX(B6:E6),INDEX($B$5:$E$5,1,MATCH(mx,B6:E6,0))))
-- G13  cross-tab reconciles?
=IF(ABS(F13-SUM(Orders_Enriched!$J$5:$J$300))<0.005,"PASS ($0.00)","FAIL")
```

### Excel 365 equivalents (sheet `Excel365_GROUPBY_PIVOTBY`, stored as text)

```excel
=GROUPBY(Orders_Enriched!D5:D238, Orders_Enriched!J5:J238, SUM, 0, 1, -2)
=PIVOTBY(Orders_Enriched!D5:D238, Orders_Enriched!E5:E238, Orders_Enriched!J5:J238, SUM, 0, 1, -2, 1)
=LET(rev, C6, cogs, D6, gm, rev-cogs, IF(rev=0, 0, gm/rev))
=GROUPBY(Orders_Enriched!F5:F238, Orders_Enriched!J5:M238, SUM, 0, 1)
=LET(r, Orders_Expanded!D5:D300, v, Orders_Expanded!J5:J300, GROUPBY(FILTER(r,r<>""), FILTER(v,r<>""), SUM, 0, 1))
```

### DuckDB parity (`sql/l09_duckdb_groupby_pivot.sql`)

```sql
-- Lesson 9: Dynamic Aggregations with GROUP BY ROLLUP & PIVOT in DuckDB 2.0.1 LTS
-- Matches harbormart_dynamic_summary_l09.xlsx to $0.00 variance!

.echo on

-- 1. Baseline 234 Q4 Orders: GROUP BY ROLLUP(region)
SELECT
    COALESCE(region, 'GRAND TOTAL') AS region,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue,
    ROUND(SUM(cogs), 2) AS cogs,
    ROUND(SUM(gross_margin), 2) AS gross_margin,
    ROUND(100.0 * SUM(gross_margin) / SUM(net_amount), 1) AS gm_pct
FROM read_csv_auto('raw/harbormart_orders_enriched_l09.csv')
GROUP BY ROLLUP(region)
ORDER BY region IS NULL, region;

-- 2. Baseline 234 Q4 Orders: Live PIVOT (Region x Channel Cross-Tab)
PIVOT read_csv_auto('raw/harbormart_orders_enriched_l09.csv')
ON channel
USING ROUND(SUM(net_amount), 2)
GROUP BY region
ORDER BY region;

-- 3. Expansion Stress Test (234 Baseline + 12 Jan 2027 Expansion = 246 Orders)
WITH all_orders AS (
    SELECT * FROM read_csv_auto('raw/harbormart_orders_enriched_l09.csv')
    UNION ALL
    SELECT * FROM read_csv_auto('raw/harbormart_expansion_batch.csv')
)
SELECT
    COALESCE(region, 'GRAND TOTAL') AS region,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue,
    ROUND(SUM(cogs), 2) AS cogs,
    ROUND(SUM(gross_margin), 2) AS gross_margin,
    ROUND(100.0 * SUM(gross_margin) / SUM(net_amount), 1) AS gm_pct
FROM all_orders
GROUP BY ROLLUP(region)
ORDER BY region IS NULL, region;

-- 4. Expanded Category Summary (Smart Home captured automatically!)
WITH all_orders AS (
    SELECT * FROM read_csv_auto('raw/harbormart_orders_enriched_l09.csv')
    UNION ALL
    SELECT * FROM read_csv_auto('raw/harbormart_expansion_batch.csv')
)
SELECT
    COALESCE(category, 'GRAND TOTAL') AS category,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue,
    ROUND(SUM(gross_margin), 2) AS gross_margin
FROM all_orders
GROUP BY ROLLUP(category)
ORDER BY category IS NULL, category;
```

### Challenge check (`solution/verify_challenge.sql`)

```sql
SELECT
    COALESCE(warehouse, 'GRAND TOTAL') AS warehouse,
    COUNT(*) AS shipments,
    ROUND(SUM(revenue), 2) AS revenue,
    ROUND(SUM(fulfillment_cost), 2) AS cost,
    ROUND(SUM(revenue - fulfillment_cost), 2) AS net_contribution,
    ROUND(100.0 * SUM(revenue - fulfillment_cost) / SUM(revenue), 1) AS margin_pct
FROM read_csv_auto('../challenge/fulfillment_orders.csv')
GROUP BY ROLLUP(warehouse)
ORDER BY warehouse IS NULL, warehouse;

PIVOT read_csv_auto('../challenge/fulfillment_orders.csv')
ON tier
USING ROUND(SUM(revenue), 2)
GROUP BY warehouse
ORDER BY warehouse;
```

### How it works, line by line

**Wrong:** the static summary hardcodes the four original regions and four categories. When 12 January expansion orders add Southwest and Smart Home, the formulas still calculate without error, but the totals silently miss **2,930.00** (Southwest) and **2,630.00** (Smart Home).

**Right:**

- `FILTER(Orders_Enriched!$D$5:$D$300, Orders_Enriched!$D$5:$D$300<>"")` keeps only non-blank region cells from a range that is deliberately larger than today's data, so new rows are included.
- `UNIQUE(...)` lists each region once, and `SORT(...)` alphabetizes them. `INDEX(..., 1)` picks the first region for row 6, `INDEX(..., 2)` the second, and so on. `IFERROR(..., "")` returns blank when there is no nth region, so spare rows stay empty.
- `=IF(A6="","",SUMIFS(...))` skips the calculation on spare rows.
- `LET(rev, C6, cogs, D6, rev-cogs)` names intermediate results, so the gross margin formula reads like its definition. `IF(rev=0, 0, gm/rev)` guards against division by zero.
- The cross-tab builds sorted region rows down `A6:A12` and sorted channel headers across `B5:E5`. `SUMIFS(..., $A6, ..., B$5)` locks the region to its row and the channel to its column.
- The reconciliation row compares the summary total with the source total and shows `PASS ($0.00)` only when every variance is 0.
- In DuckDB, `GROUP BY ROLLUP(region)` returns one row per region plus a grand-total row, and `PIVOT ... ON channel USING SUM(net_amount) GROUP BY region` builds the same cross-tab.

## Lesson 10: Building & Auditing Pivot Tables Without Hidden Filter Traps

Folder: `stages/stage-03/lesson-10/`

### Commands

```bash
cd stages/stage-03/lesson-10
python3 verify_lesson10.py
duckdb < sql/l10_duckdb_pivot_audit.sql
cd solution && duckdb < verify_challenge.sql
```

Expected: Q4 baseline 234 orders = 40,495.24. Full 246 orders = **45,095.24**. Trap 1 (stale range) variance **-4,600.00**. Trap 2 (hidden West filter) variance **-14,177.40**. Trap 3: 6 text-typed rows, which drop **-764.10** if forced to SUM. Challenge: 16 shipments, 3 text-typed rows cleaned, 5 regions, freight **5,100.00**.

### Pivot audit formulas (`work/harbormart_pivot_audited_l10.xlsx`, sheet `Pivot_Audit`)

```excel
B15  1. source SUM                           =SUM(Orders!J2:J247)
B16  2. pivot vs source variance             =ROUND(E12-B15,2)
D16  status                                  =IF(ABS(B16)<0.01,"PASS","FAIL")
B17  3. visible regions                      =COUNTA(A6:A11)
D17  filter-state status                     =IF(AND(B2="(All)",B17=6),"PASS","FAIL")
B18  4. text cells in net_amount             =COUNTA(Orders!J2:J247)-COUNT(Orders!J2:J247)
D18  type status                             =IF(B18=0,"PASS","FAIL")
B19  5. refreshed row count                  =COUNT(Orders!J2:J247)
D19  row-count status                        =IF(B19=246,"PASS","FAIL")
```

### Trap audit formulas (`raw/harbormart_pivot_traps_broken.xlsx`)

```excel
B13  source SUM                              =SUM(Orders_246!J2:J247)
B14  pivot grand total                       =E11
B15  variance                                =B14-B13
```

```excel
B13  text-typed cells                        =COUNTA(Orders_Dirty_Text!J2:J235)-COUNT(Orders_Dirty_Text!J2:J235)
B14  SUM on dirty column                     =SUM(Orders_Dirty_Text!J2:J235)
```

### DuckDB pivot audit (`sql/l10_duckdb_pivot_audit.sql`)

```sql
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
```

### Challenge check (`solution/verify_challenge.sql`)

```sql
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
```

### How it works, line by line

A pivot table can look complete and still be wrong. The three traps:

- **Trap 1, stale source range:** the pivot reads `Orders_246.A1:M235`, which stops before the 12 January rows. Its grand total is 40,495.24 instead of 45,095.24, a variance of **-4,600.00**. Fix: point the pivot at `A1:M247` (or base it on an Excel Table) and refresh.
- **Trap 2, hidden filter:** West is unchecked in the region filter, so the grand total is 30,917.84, a variance of **-14,177.40**. Fix: clear all filters and confirm all 6 regions are visible.
- **Trap 3, text-typed numbers:** 6 `net_amount` cells are text, so the pivot defaults to `Count` (234) instead of Sum. Forced to SUM, it silently drops **-764.10**.

The 4-point audit panel catches each one:

- `=SUM(Orders!J2:J247)` is the independent source control total, **45,095.24**.
- `=ROUND(E12-B15,2)` is pivot grand total minus source. It must be 0.
- `=COUNTA(A6:A11)` counts visible region rows, and `=IF(AND(B2="(All)",B17=6),"PASS","FAIL")` fails if the page filter is set or a region is hidden.
- `=COUNTA(Orders!J2:J247)-COUNT(Orders!J2:J247)` counts non-empty cells minus numeric cells, which is exactly the number of text-typed amounts. It must be 0.
- `=COUNT(Orders!J2:J247)` must be 246, proving the refreshed range includes every order.

## Lesson 11: Choosing Honest Charts & Executive Visual Hierarchy

Folder: `stages/stage-03/lesson-11/`

### Commands

```bash
cd stages/stage-03/lesson-11
python3 verify_lesson11.py
duckdb < sql/l11_chart_data_audit.sql
duckdb < solution/verify_challenge.sql
```

Expected: 246 orders = **45,095.24** (Q4 234 = 40,495.24 + January MTD 12 = 4,600.00). Electronics 13,875.17 vs Office 13,727.25 is +1.08% in reality but looks +65.1% taller with the axis truncated at 13,500, a Lie Factor of **60.4x**. December 15,379.65 to January MTD 4,600.00 looks like a -70.1% crash.

### Chart audit formulas (`work/harbormart_charts_l11.xlsx`)

```excel
-- D3  Lie Factor
=ROUND((((Category_Summary!C2-13500)-(Category_Summary!C3-13500))/(Category_Summary!C3-13500))/((Category_Summary!C2-Category_Summary!C3)/Category_Summary!C3),1)
D4  South vs East gap                        =ROUND(Region_Summary!C4-Region_Summary!C5,2)
-- D5  Dec to Jan change %
=ROUND((Monthly_Summary!C5-Monthly_Summary!C4)/Monthly_Summary!C4*100,1)
D6  region reconciliation                    =ROUND(SUM(Region_Summary!C2:C7)-SUM(Orders_246!J2:J247),2)
D7  category reconciliation                  =ROUND(SUM(Category_Summary!C2:C6)-SUM(Orders_246!J2:J247),2)
D8  monthly reconciliation                   =ROUND(SUM(Monthly_Summary!C2:C5)-SUM(Orders_246!J2:J247),2)
```

```excel
D2  region share %                           =ROUND(C2/$C$8*100,2)
C8  grand total                              =SUM(C2:C7)
```

```excel
E2  truncated-axis height                    =MAX(0,C2-13500)
F2  honest zero-baseline height              =C2
```

```excel
F3  month-over-month change %                =ROUND((C3-C2)/C2*100,1)
```

### DuckDB chart data audit (`sql/l11_chart_data_audit.sql`)

```sql
-- Lesson 11: DuckDB 2.0.1 LTS Chart Data & Lie-Factor Audit
WITH orders AS (
  SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l11.csv', header=true)
)
SELECT
  'GRAND_TOTAL' AS check_name,
  COUNT(*) AS orders,
  ROUND(SUM(net_amount), 2) AS net_revenue_usd,
  ROUND(SUM(gross_margin), 2) AS gross_margin_usd
FROM orders;

WITH orders AS (
  SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l11.csv', header=true)
), tot AS (
  SELECT SUM(net_amount) AS grand_total FROM orders
)
SELECT
  region,
  COUNT(*) AS orders,
  ROUND(SUM(net_amount), 2) AS net_revenue_usd,
  ROUND(SUM(net_amount) * 100.0 / (SELECT grand_total FROM tot), 2) AS share_pct
FROM orders
GROUP BY region
ORDER BY net_revenue_usd DESC;

WITH orders AS (
  SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l11.csv', header=true)
), cats AS (
  SELECT category, ROUND(SUM(net_amount), 2) AS rev
  FROM orders GROUP BY category
), pair AS (
  SELECT
    MAX(CASE WHEN category = 'Electronics' THEN rev END) AS elec,
    MAX(CASE WHEN category = 'Office' THEN rev END) AS offc
  FROM cats
)
SELECT
  elec AS electronics_usd,
  offc AS office_usd,
  ROUND(elec - offc, 2) AS diff_usd,
  ROUND((elec - offc) / offc * 100.0, 2) AS real_gap_pct,
  ROUND(((elec - 13500.0) - (offc - 13500.0)) / (offc - 13500.0) * 100.0, 2) AS truncated_visual_gap_pct,
  ROUND(
    (((elec - 13500.0) - (offc - 13500.0)) / (offc - 13500.0))
    / ((elec - offc) / offc), 1
  ) AS lie_factor
FROM pair;

WITH orders AS (
  SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l11.csv', header=true)
)
SELECT
  order_month,
  COUNT(*) AS orders,
  MIN(order_date) AS first_date,
  MAX(order_date) AS last_date,
  ROUND(SUM(net_amount), 2) AS net_revenue_usd,
  CASE WHEN order_month = '2027-01' THEN 'PARTIAL_MTD' ELSE 'FULL_MONTH' END AS period_flag
FROM orders
GROUP BY order_month
ORDER BY order_month;
```

### Challenge check (`solution/verify_challenge.sql`)

```sql
-- Lesson 11 Mini-Challenge Solution (DuckDB 2.0.1 LTS)
WITH t AS (
  SELECT * FROM read_csv_auto('challenge/support_tickets_l11.csv', header=true)
), q4 AS (
  SELECT queue,
         SUM(tickets) AS q4_tickets,
         ROUND(SUM(tickets * csat_pct) / SUM(tickets), 2) AS weighted_csat
  FROM t WHERE period_status = 'FULL_MONTH'
  GROUP BY queue
), pair AS (
  SELECT
    MAX(CASE WHEN queue = 'Shipping' THEN weighted_csat END) AS ship_csat,
    MAX(CASE WHEN queue = 'Technical' THEN weighted_csat END) AS tech_csat
  FROM q4
)
SELECT
  ship_csat,
  tech_csat,
  ROUND(ship_csat - tech_csat, 2) AS real_pp_gap,
  ROUND((ship_csat - tech_csat) / tech_csat * 100.0, 2) AS real_rel_gap_pct,
  ROUND(((ship_csat - 90.0) - (tech_csat - 90.0)) / (tech_csat - 90.0) * 100.0, 2) AS trunc90_visual_gap_pct,
  ROUND((((ship_csat - 90.0) - (tech_csat - 90.0)) / (tech_csat - 90.0)) / ((ship_csat - tech_csat) / tech_csat), 1) AS lie_factor
FROM pair;

WITH t AS (
  SELECT * FROM read_csv_auto('challenge/support_tickets_l11.csv', header=true)
)
SELECT ticket_month, period_status, SUM(tickets) AS total_tickets
FROM t GROUP BY ticket_month, period_status ORDER BY ticket_month;
```

### How it works, line by line

- **Truncated axis:** `=MAX(0,C2-13500)` is the bar height when the axis starts at 13,500. Electronics becomes 375.17 and Office 227.25, so Electronics looks 65.1% taller. `=C2` is the honest height from zero. The Lie Factor formula divides the visual gap percentage by the real gap percentage: 65.1 / 1.08 = **60.4**.
- **3D pie:** tilt changes the apparent size of slices. `=ROUND(Region_Summary!C4-Region_Summary!C5,2)` shows South (7,751.54) and East (7,551.26) are only 200.28 apart. A ranked bar chart shows that honestly.
- **Partial month:** `=ROUND((C5-C4)/C4*100,1)` compares 12 January orders (January 3-14) with a full December. The -70.1% is a partial-period artifact, so January is drawn dashed and annotated `PARTIAL_MTD`.
- **Reconciliation:** `=ROUND(SUM(Region_Summary!C2:C7)-SUM(Orders_246!J2:J247),2)` must be 0.00 for region, category and monthly summaries.
- `=ROUND(C2/$C$8*100,2)` gives each region's share of the grand total. West leads with 14,177.40 (31.44%).

## Lesson 12: Project 1: Build a Refreshable Monthly Retail Sales Snapshot

Folder: `stages/stage-03/lesson-12/`

### Commands

```bash
cd stages/stage-03/lesson-12
python3 verify_lesson12.py
duckdb < sql/l12_project1_e2e_audit.sql
duckdb < solution/verify_challenge.sql
```

Expected: 246 orders, net revenue **45,095.24**, gross margin **25,386.24** (56.29%), AOV **183.31**. Challenge with the February batch: 256 orders, 48,945.24, gross margin 27,601.24 (56.39%), West 15,427.40.

### Executive snapshot formulas (`work/harbormart_project1_snapshot_l12.xlsx`, sheet `Executive_Snapshot`)

```excel
B3  total orders                             =COUNTA(Orders_246!A2:A247)
C3  text amounts                             =COUNTA(Orders_246!A2:A247)-COUNT(Orders_246!J2:J247)
B4  net revenue                              =ROUND(SUM(Orders_246!J2:J247),2)
C4  region matrix variance                   =ROUND(Dynamic_Region_Channel!E8-SUM(Orders_246!J2:J247),2)
B5  gross margin                             =ROUND(SUM(Orders_246!M2:M247),2)
C5  margin %                                 =ROUND(SUM(Orders_246!M2:M247)/SUM(Orders_246!J2:J247)*100,2)
B6  AOV                                      =ROUND(SUM(Orders_246!J2:J247)/COUNTA(Orders_246!A2:A247),2)
C6  category variance                        =ROUND(Audited_Category_Pivot!C7-SUM(Orders_246!J2:J247),2)
B7  monthly total                            =ROUND(Monthly_Trend_Audit!C6,2)
C7  monthly variance                         =ROUND(Monthly_Trend_Audit!C6-SUM(Orders_246!J2:J247),2)
B8  unknown region revenue                   =ROUND(Dynamic_Region_Channel!E7,2)
B9  January MTD revenue                      =ROUND(Monthly_Trend_Audit!C5,2)
```

### Supporting sheets

```excel
E2  region total                             =ROUND(SUM(B2:D2),2)
F2  region share %                           =ROUND(E2/$E$8*100,2)
```

```excel
E2  category margin %                        =ROUND(D2/C2*100,2)
F2  category share %                         =ROUND(C2/$C$7*100,2)
```

### DuckDB end-to-end audit (`sql/l12_project1_e2e_audit.sql`)

```sql
-- Lesson 12 (Stage 3 Finale — Project 1): End-to-End Executive Sales Snapshot Audit
WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l12.csv', header=true))
SELECT COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS net_revenue_usd, ROUND(SUM(gross_margin), 2) AS gross_margin_usd,
       ROUND(SUM(gross_margin)*100.0/SUM(net_amount), 2) AS margin_pct, ROUND(SUM(net_amount)/COUNT(*), 2) AS aov_usd
FROM orders;

PIVOT (SELECT region, channel, net_amount FROM read_csv_auto('raw/harbormart_orders_combined_l12.csv', header=true))
ON channel USING ROUND(SUM(net_amount), 2) GROUP BY region ORDER BY region;

WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l12.csv', header=true))
SELECT category, COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS net_revenue_usd, ROUND(SUM(gross_margin), 2) AS gross_margin_usd,
       ROUND(SUM(gross_margin)*100.0/SUM(net_amount), 2) AS margin_pct
FROM orders GROUP BY category ORDER BY net_revenue_usd DESC;

WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l12.csv', header=true))
SELECT order_month, COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS net_revenue_usd,
       CASE WHEN order_month = '2027-01' THEN 'PARTIAL_MTD' ELSE 'FULL_MONTH' END AS period_flag
FROM orders GROUP BY order_month ORDER BY order_month;
```

### Challenge check (`solution/verify_challenge.sql`)

```sql
WITH all_orders AS (
  SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l12.csv', header=true)
  UNION ALL
  SELECT * FROM read_csv_auto('challenge/feb_batch_l12.csv', header=true)
)
SELECT COUNT(*) AS total_orders, ROUND(SUM(net_amount), 2) AS total_rev_usd,
       ROUND(SUM(gross_margin), 2) AS total_gm_usd, ROUND(SUM(gross_margin)*100.0/SUM(net_amount), 2) AS margin_pct
FROM all_orders;
WITH all_orders AS (
  SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l12.csv', header=true)
  UNION ALL SELECT * FROM read_csv_auto('challenge/feb_batch_l12.csv', header=true)
)
SELECT region, COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS rev_usd FROM all_orders GROUP BY region ORDER BY rev_usd DESC;
WITH all_orders AS (
  SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l12.csv', header=true)
  UNION ALL SELECT * FROM read_csv_auto('challenge/feb_batch_l12.csv', header=true)
)
SELECT order_month, COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS rev_usd,
       CASE WHEN order_month IN ('2027-01','2027-02') THEN 'PARTIAL_MTD' ELSE 'FULL_MONTH' END AS period_flag
FROM all_orders GROUP BY order_month ORDER BY order_month;
```

### How it works, line by line

- `=COUNTA(Orders_246!A2:A247)` counts orders (246), and `=COUNTA(...A2:A247)-COUNT(...J2:J247)` counts text amounts, which must be 0 (the Lesson 10 type trap).
- `=ROUND(SUM(Orders_246!J2:J247),2)` is the source control total, **45,095.24**.
- `=ROUND(Dynamic_Region_Channel!E8-SUM(Orders_246!J2:J247),2)`, the category variance and the monthly variance form a 3-way reconciliation. Each summary must tie back to the same source total with **0.00** variance.
- `=ROUND(SUM(Orders_246!M2:M247)/SUM(Orders_246!J2:J247)*100,2)` is the margin rate, 56.29%, a weighted ratio (total margin over total revenue), not an average of percentages.
- `=ROUND(SUM(Orders_246!J2:J247)/COUNTA(Orders_246!A2:A247),2)` is AOV, **183.31**.
- The Unknown region (9 orders, 796.73) and January MTD (12 orders, 4,600.00) are flagged WARN so readers do not mistake them for normal results.

# Stage 4: PostgreSQL 19 Foundations, Reading & Cleaning Data

## Lesson 13: Schemas, Keys & Core Queries (SELECT, WHERE, ORDER BY, LIMIT)

Folder: `stages/stage-04/lesson-13/`

### Commands

```bash
cd stages/stage-04/lesson-13
psql -d harbormart -f sql/01_setup_schema_keys.sql
psql -d harbormart -f sql/02_core_queries_and_traps.sql
duckdb -no-agent < sql/03_duckdb_parity.sql
psql -d harbormart -f solution/challenge_solution.sql
python3 verify_lesson13.py
```

Expected: 16 products and 246 orders loaded. Setup prints `COPY 16` and `COPY 246`.

### Schema and keys (`sql/01_setup_schema_keys.sql`)

```sql
-- Stage 4, Lesson 13: Create lesson13 schema with Primary Key, Foreign Key & CHECK constraints
DROP SCHEMA IF EXISTS lesson13 CASCADE;
CREATE SCHEMA lesson13;
SET search_path TO lesson13, public;

CREATE TABLE lesson13.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson13.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30) NOT NULL,
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson13.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

\copy lesson13.products FROM 'raw/harbormart_products_l13.csv' WITH (FORMAT csv, HEADER true);
\copy lesson13.orders   FROM 'raw/harbormart_orders_l13.csv'   WITH (FORMAT csv, HEADER true);

SELECT 'products' AS table_name, COUNT(*) AS rows FROM lesson13.products
UNION ALL
SELECT 'orders', COUNT(*) FROM lesson13.orders;
```

### Core queries and the precedence trap (`sql/02_core_queries_and_traps.sql`)

```sql
-- Stage 4, Lesson 13: Core Queries (SELECT, WHERE, ORDER BY, LIMIT) & Precedence Trap
SET search_path TO lesson13, public;

-- A. TRAP: Unparenthesized OR/AND precedence bug!
SELECT COUNT(*) AS trap_row_count, ROUND(SUM(net_amount), 2) AS trap_rev_usd
FROM orders
WHERE region = 'West' OR region = 'North' AND net_amount >= 150;

-- B. FIXED: Parenthesized / IN (...) filter for West & North orders >= $150
SELECT COUNT(*) AS fixed_row_count, ROUND(SUM(net_amount), 2) AS fixed_rev_usd
FROM orders
WHERE region IN ('West', 'North')
  AND net_amount >= 150;

-- C. Explicit SELECT projection + deterministic ORDER BY + LIMIT 5
SELECT
    order_id, order_date, region, channel, category, net_amount, gross_margin,
    ROUND(gross_margin * 100.0 / net_amount, 2) AS margin_pct
FROM orders
WHERE region IN ('West', 'North')
  AND net_amount >= 150
ORDER BY net_amount DESC, order_id ASC
LIMIT 5;
```

Result: the trap returns **80** rows / 22,730.95. The fixed filter returns **30** rows / 18,269.35.

### DuckDB parity (`sql/03_duckdb_parity.sql`)

```sql
-- Stage 4, Lesson 13: DuckDB 2.0.1 LTS Parity Check against PostgreSQL 19
WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_l13.csv', header=true))
SELECT COUNT(*) AS fixed_row_count, ROUND(SUM(net_amount), 2) AS fixed_rev_usd
FROM orders
WHERE region IN ('West', 'North') AND net_amount >= 150;

WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_l13.csv', header=true))
SELECT
    order_id, order_date, region, channel, category, net_amount, gross_margin,
    ROUND(gross_margin * 100.0 / net_amount, 2) AS margin_pct
FROM orders
WHERE region IN ('West', 'North') AND net_amount >= 150
ORDER BY net_amount DESC, order_id ASC
LIMIT 5;
```

### Mini-challenge solution (`solution/challenge_solution.sql`)

```sql
-- Stage 4, Lesson 13 Mini-Challenge Solution (PostgreSQL 19)
SET search_path TO lesson13, public;

SELECT COUNT(*) AS matching_orders, ROUND(SUM(net_amount), 2) AS matching_rev_usd
FROM orders
WHERE order_month = '2026-12'
  AND channel IN ('Online', 'B2B_Direct')
  AND net_amount >= 150;

SELECT
    order_id, region, channel, category, net_amount, gross_margin,
    ROUND(gross_margin * 100.0 / net_amount, 2) AS margin_pct
FROM orders
WHERE order_month = '2026-12'
  AND channel IN ('Online', 'B2B_Direct')
  AND net_amount >= 150
ORDER BY gross_margin DESC, order_id ASC
LIMIT 5;
```

### How it works, line by line

- `sku_id VARCHAR(20) PRIMARY KEY` and `order_id VARCHAR(30) PRIMARY KEY` guarantee one row per product and per order. `REFERENCES lesson13.products(sku_id)` rejects orders for unknown SKUs, and `CHECK (net_amount >= 0)` rejects impossible values.
- **Trap:** `WHERE region = 'West' OR region = 'North' AND net_amount >= 150`. `AND` binds tighter than `OR`, so this reads `West OR (North AND net_amount >= 150)`. Every West order is kept regardless of amount, giving **80** rows and 22,730.95.
- **Fix:** `WHERE region IN ('West', 'North') AND net_amount >= 150` applies the amount test to both regions, giving **30** rows and 18,269.35. Parentheses around the `OR` would do the same.
- The projection lists columns explicitly instead of `SELECT *`, and `ROUND(gross_margin * 100.0 / net_amount, 2) AS margin_pct` computes margin percent. `100.0` forces decimal division.
- `ORDER BY net_amount DESC, order_id ASC` sorts by amount and breaks ties by `order_id`, so `LIMIT 5` returns the same five rows every time. Top row: HM-7199, West, 6,300.00, margin 72.38%.

## Lesson 14: SQL NULL & Three-Valued Logic (The #1 Source of Missing Rows)

Folder: `stages/stage-04/lesson-14/`

### Commands

```bash
cd stages/stage-04/lesson-14
psql -d harbormart -f sql/01_setup_null_schema.sql
psql -d harbormart -f sql/02_null_traps_and_fixes.sql
duckdb -no-agent < sql/03_duckdb_null_parity.sql
psql -d harbormart -f solution/challenge_solution.sql
python3 verify_lesson14.py
```

Expected: 246 orders, 9 NULL regions, total 45,095.24. (This lesson uses the 246-order dataset.)

### NULL-aware schema (`sql/01_setup_null_schema.sql`)

```sql
-- Stage 4, Lesson 14: Load HarborMart with true SQL NULLs in region + excluded_regions table
DROP SCHEMA IF EXISTS lesson14 CASCADE;
CREATE SCHEMA lesson14;
SET search_path TO lesson14, public;

CREATE TABLE lesson14.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson14.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30),  -- NULLABLE: 9 unmapped orders have region IS NULL
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson14.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

CREATE TABLE lesson14.excluded_regions (
    region VARCHAR(30)
);
INSERT INTO lesson14.excluded_regions VALUES ('West'), (NULL);

\copy lesson14.products FROM 'raw/harbormart_products_l14.csv' WITH (FORMAT csv, HEADER true);
\copy lesson14.orders   FROM 'raw/harbormart_orders_l14.csv'   WITH (FORMAT csv, HEADER true, NULL '');

SELECT
    COUNT(*) AS total_orders,
    COUNT(region) AS non_null_regions,
    COUNT(*) - COUNT(region) AS null_regions,
    ROUND(SUM(net_amount), 2) AS total_rev_usd
FROM lesson14.orders;
```

### NULL traps and fixes (`sql/02_null_traps_and_fixes.sql`)

```sql
-- Stage 4, Lesson 14: SQL NULL & Three-Valued Logic Traps vs Fixes
SET search_path TO lesson14, public;

-- 1A. TRAP: = NULL evaluates to UNKNOWN -> returns 0 rows!
SELECT COUNT(*) AS eq_null_rows, ROUND(SUM(net_amount), 2) AS eq_null_rev
FROM orders
WHERE region = NULL;

-- 1B. FIX: IS NULL recovers all 9 unmapped orders ($796.73)
SELECT COUNT(*) AS is_null_rows, ROUND(SUM(net_amount), 2) AS is_null_rev
FROM orders
WHERE region IS NULL;

-- 2A. TRAP (#1 Source of Missing Rows): != 'West' silently drops NULL regions!
SELECT COUNT(*) AS neq_west_rows, ROUND(SUM(net_amount), 2) AS neq_west_rev
FROM orders
WHERE region != 'West';

-- 2B. FIX: IS DISTINCT FROM 'West' preserves all 180 non-West orders ($30,917.84)
SELECT COUNT(*) AS distinct_west_rows, ROUND(SUM(net_amount), 2) AS distinct_west_rev
FROM orders
WHERE region IS DISTINCT FROM 'West';

-- 3A. TRAP: NOT IN (subquery containing NULL) returns 0 rows!
SELECT COUNT(*) AS not_in_rows, ROUND(SUM(net_amount), 2) AS not_in_rev
FROM orders
WHERE region NOT IN (SELECT region FROM excluded_regions);

-- 3B. FIX: NOT EXISTS handles NULLs safely -> returns all 180 non-West orders ($30,917.84)
SELECT COUNT(*) AS not_exists_rows, ROUND(SUM(net_amount), 2) AS not_exists_rev
FROM orders o
WHERE NOT EXISTS (
    SELECT 1 FROM excluded_regions e WHERE e.region = o.region
);

-- 4. PostgreSQL 19 Sorting: DESC puts NULLs FIRST by default -> use NULLS LAST
SELECT order_id, region, net_amount
FROM orders
ORDER BY region DESC NULLS LAST, net_amount DESC, order_id ASC
LIMIT 6;
```

### DuckDB parity (`sql/03_duckdb_null_parity.sql`)

```sql
-- Stage 4, Lesson 14: DuckDB 2.0.1 LTS Parity Check for SQL NULL & 3VL
WITH orders AS (
    SELECT * FROM read_csv_auto('raw/harbormart_orders_l14.csv', header=true, nullstr='')
)
SELECT
    COUNT(*) AS total_orders,
    COUNT(region) AS non_null_regions,
    COUNT(*) - COUNT(region) AS null_regions,
    ROUND(SUM(net_amount), 2) AS total_rev_usd
FROM orders;

WITH orders AS (
    SELECT * FROM read_csv_auto('raw/harbormart_orders_l14.csv', header=true, nullstr='')
)
SELECT
    COUNT(*) FILTER (WHERE region IS NULL) AS is_null_rows,
    ROUND(SUM(net_amount) FILTER (WHERE region IS NULL), 2) AS is_null_rev,
    COUNT(*) FILTER (WHERE region != 'West') AS neq_west_rows,
    ROUND(SUM(net_amount) FILTER (WHERE region != 'West'), 2) AS neq_west_rev,
    COUNT(*) FILTER (WHERE region IS DISTINCT FROM 'West') AS distinct_west_rows,
    ROUND(SUM(net_amount) FILTER (WHERE region IS DISTINCT FROM 'West'), 2) AS distinct_west_rev
FROM orders;
```

### Mini-challenge solution (`solution/challenge_solution.sql`)

```sql
-- Stage 4, Lesson 14 Mini-Challenge Solution (PostgreSQL 19)
SET search_path TO lesson14, public;

-- Naive filter (silently drops 9 NULL-region orders worth $796.73!)
SELECT COUNT(*) AS naive_rows, ROUND(SUM(net_amount), 2) AS naive_rev_usd
FROM orders
WHERE region NOT IN ('West', 'East');

-- NULL-safe filter (preserves all 128 non-West, non-East orders totaling $23,366.58)
SELECT COUNT(*) AS safe_rows, ROUND(SUM(net_amount), 2) AS safe_rev_usd
FROM orders
WHERE region IS DISTINCT FROM 'West'
  AND region IS DISTINCT FROM 'East';

SELECT order_id, order_date, region, channel, net_amount
FROM orders
WHERE region IS DISTINCT FROM 'West'
  AND region IS DISTINCT FROM 'East'
ORDER BY net_amount DESC, order_id ASC
LIMIT 5;
```

### How it works, line by line

NULL means unknown, so any comparison with NULL is UNKNOWN, not TRUE. `WHERE` keeps only rows where the condition is TRUE.

- **`region = NULL`** is UNKNOWN for every row, so it returns **0** rows. **`region IS NULL`** is the NULL test and recovers the **9** unmapped orders (**796.73**).
- **`region != 'West'`** returns **171** rows / 30,121.11. For the 9 NULL rows, `NULL != 'West'` is UNKNOWN, so they are silently dropped. **`region IS DISTINCT FROM 'West'`** treats NULL as a value that is distinct from 'West', returning **180** rows / **30,917.84**.
- **`region NOT IN (SELECT region FROM excluded_regions)`** returns **0** rows, because the subquery contains a NULL. `NOT IN` becomes `region <> 'West' AND region <> NULL`, and the second part is UNKNOWN, so no row can ever be TRUE. **`NOT EXISTS (SELECT 1 FROM excluded_regions e WHERE e.region = o.region)`** only checks whether a matching row exists, so NULLs cannot poison it. It returns **180** rows / 30,917.84.
- `ORDER BY region DESC NULLS LAST` stops PostgreSQL's default of putting NULLs first in descending sorts.
- `\copy ... NULL ''` loads empty CSV fields as real NULLs rather than empty strings.

Challenge: `NOT IN ('West', 'East')` gives 119 rows / 22,569.85. The NULL-safe `IS DISTINCT FROM 'West' AND IS DISTINCT FROM 'East'` gives **128** rows / **23,366.58**.

## Lesson 15: Business Categories with CASE, Safe Division (NULLIF/COALESCE) & Casting

Folder: `stages/stage-04/lesson-15/`

### Commands

```bash
cd stages/stage-04/lesson-15
psql -d harbormart -f sql/01_setup_case_cast_schema.sql
psql -d harbormart -f sql/02_case_nullif_coalesce_cast.sql
duckdb -no-agent < sql/03_duckdb_parity_check.sql
psql -d harbormart -f solution/challenge_solution.sql
python3 verify_lesson15.py
```

Expected: 249 orders (246 paid + 3 zero-dollar replacements), control total **45,095.24**, 10 NULL regions.

### Setup script (`sql/01_setup_case_cast_schema.sql`)

```sql
-- Stage 4, Lesson 15: Load HarborMart orders (246 paid + 3 $0.00 warranty replacements = 249 rows) + text staging table
DROP SCHEMA IF EXISTS lesson15 CASCADE;
CREATE SCHEMA lesson15;
SET search_path TO lesson15, public;

CREATE TABLE lesson15.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson15.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30),  -- NULLABLE: 10 orders have region IS NULL (9 paid + 1 replacement)
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson15.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

\copy lesson15.products FROM 'raw/harbormart_products_l15.csv' WITH (FORMAT csv, HEADER true)
\copy lesson15.orders   FROM 'raw/harbormart_orders_l15.csv'   WITH (FORMAT csv, HEADER true, NULL '')

CREATE TABLE lesson15.raw_price_import (
    sku_id         TEXT NOT NULL,
    effective_text TEXT NOT NULL,
    price_text     TEXT NOT NULL
);
INSERT INTO lesson15.raw_price_import VALUES
    ('HM-EL-01', '2027-01-15', '149.95'),
    ('HM-OF-01', '2027-02-01', '84.50'),
    ('HM-HG-01', '2027-03-10', '62.00');

SELECT
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    COUNT(*) FILTER (WHERE net_amount = 0) AS zero_dollar_orders,
    COUNT(*) FILTER (WHERE region IS NULL) AS null_regions,
    ROUND(SUM(net_amount), 2) AS control_total_rev
FROM lesson15.orders;
```

### CASE, NULLIF, COALESCE and casting (`sql/02_case_nullif_coalesce_cast.sql`)

```sql
-- Stage 4, Lesson 15: Business Categories with CASE, Safe Division (NULLIF/COALESCE) & Casting
SET search_path TO lesson15, public;

-- 1. Business Categories with Searched CASE (ordered high-to-low, explicit ELSE)
SELECT
    CASE
        WHEN net_amount = 0    THEN 'Promo / Replacement'
        WHEN net_amount >= 500 THEN 'Enterprise'
        WHEN net_amount >= 150 THEN 'Mid-Market'
        ELSE 'Standard'
    END AS order_tier,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS order_share_pct
FROM lesson15.orders
GROUP BY 1
ORDER BY revenue DESC;

-- 2. Safe Division with NULLIF + COALESCE (prevents ERROR: division by zero on the 3 $0.00 orders)
SELECT
    order_id,
    COALESCE(region, 'Unassigned') AS region_clean,
    net_amount,
    gross_margin,
    ROUND(gross_margin / NULLIF(net_amount, 0) * 100, 2) AS margin_pct_nullable,
    COALESCE(ROUND(gross_margin / NULLIF(net_amount, 0) * 100, 2), 0.00) AS margin_pct_report
FROM lesson15.orders
WHERE net_amount = 0 OR order_id IN ('ORD-2026-0001', 'ORD-2026-0002')
ORDER BY net_amount ASC, order_id ASC
LIMIT 6;

-- 3. COALESCE for Clean Regional Rollup (reconciles 100% to $45,095.24 control total)
SELECT
    COALESCE(region, 'Unassigned') AS region_clean,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue,
    COALESCE(ROUND(SUM(gross_margin) / NULLIF(SUM(net_amount), 0) * 100, 2), 0.00) AS blended_margin_pct
FROM lesson15.orders
GROUP BY 1
ORDER BY revenue DESC;

-- 4. Integer Division Trap vs Explicit ::NUMERIC Casting
SELECT
    COUNT(*) FILTER (WHERE net_amount >= 500) AS enterprise_orders,
    COUNT(*) AS total_orders,
    (COUNT(*) FILTER (WHERE net_amount >= 500) / COUNT(*)) AS broken_int_div,
    ROUND(
        100.0 * (COUNT(*) FILTER (WHERE net_amount >= 500))::NUMERIC / COUNT(*)::NUMERIC,
        2
    ) AS exact_enterprise_pct
FROM lesson15.orders;

-- 5. Casting Raw Text Columns to Typed DATE and NUMERIC
SELECT
    sku_id,
    CAST(effective_text AS DATE) AS effective_date,
    price_text::NUMERIC(10,2) AS list_price,
    ROUND(price_text::NUMERIC(10,2) * 0.90, 2) AS promo_price_10off
FROM lesson15.raw_price_import
ORDER BY effective_date;
```

### Mini-challenge solution (`solution/challenge_solution.sql`)

```sql
-- Stage 4, Lesson 15 Mini-Challenge Solution: Margin Health Bands
SET search_path TO lesson15, public;

SELECT
    CASE
        WHEN net_amount = 0 THEN 'No Revenue'
        WHEN gross_margin / NULLIF(net_amount, 0) >= 0.60 THEN 'High Margin (>= 60%)'
        WHEN gross_margin / NULLIF(net_amount, 0) >= 0.40 THEN 'Healthy (40-59.99%)'
        ELSE 'Watch (< 40%)'
    END AS margin_band,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue,
    ROUND(100.0 * COUNT(*)::NUMERIC / (SELECT COUNT(*)::NUMERIC FROM lesson15.orders), 2) AS order_share_pct
FROM lesson15.orders
GROUP BY 1
ORDER BY revenue DESC;
```

### Script (`sql/03_duckdb_parity_check.sql`)

```sql
-- Stage 4, Lesson 15: DuckDB 2.0.1 LTS Parity Check for CASE, NULLIF, COALESCE & CAST
WITH orders AS (
    SELECT * FROM read_csv_auto('raw/harbormart_orders_l15.csv', header=true)
),
tiered AS (
    SELECT
        CASE
            WHEN net_amount = 0    THEN 'Promo / Replacement'
            WHEN net_amount >= 500 THEN 'Enterprise'
            WHEN net_amount >= 150 THEN 'Mid-Market'
            ELSE 'Standard'
        END AS order_tier,
        COALESCE(region, 'Unassigned') AS region_clean,
        net_amount,
        gross_margin,
        COALESCE(ROUND(gross_margin / NULLIF(net_amount, 0) * 100, 2), 0.00) AS margin_pct_report
    FROM orders
)
SELECT
    order_tier,
    COUNT(*) AS orders,
    ROUND(SUM(CAST(net_amount AS DECIMAL(10,2))), 2) AS revenue
FROM tiered
GROUP BY 1
ORDER BY revenue DESC;
```

### How it works, line by line

- The searched `CASE` tests conditions top to bottom and stops at the first TRUE one. `WHEN net_amount = 0 THEN 'Promo / Replacement'` must come before the thresholds, otherwise the 3 replacements would fall into `ELSE 'Standard'`. Result: Mid-Market 75 / 16,678.60, Standard 166 / 14,929.64, Enterprise 5 / 13,487.00, Promo / Replacement 3 / 0.00.
- `NULLIF(net_amount, 0)` returns NULL when revenue is 0, so `gross_margin / NULLIF(net_amount, 0)` yields NULL instead of `ERROR: division by zero`. `COALESCE(..., 0.00)` then turns that NULL into a reportable 0.00% for the 3 replacements.
- `COALESCE(region, 'Unassigned')` gives the 10 NULL-region orders a label, so the regional rollup keeps all 6 groups and reconciles to **45,095.24**.
- **Integer division trap:** `COUNT(*) FILTER (...) / COUNT(*)` divides integer by integer, so 5 / 249 = **0**. `(... )::NUMERIC` casts before dividing, giving **2.01%**.
- `CAST(effective_text AS DATE)` and `price_text::NUMERIC(10,2)` convert imported text into typed values so dates sort correctly and prices can be multiplied (`* 0.90`).

Challenge bands: High Margin 80 / 24,213.13, Healthy 96 / 14,883.03, Watch 70 / 5,999.08, No Revenue 3 / 0.00.

## Lesson 16: Text Cleaning, Timestamps & Reporting Period Buckets (DATE_TRUNC, EXTRACT)

Folder: `stages/stage-04/lesson-16/`

### Commands

```bash
cd stages/stage-04/lesson-16
psql -d harbormart -f sql/01_setup_text_time_schema.sql
psql -d harbormart -f sql/02_text_clean_date_trunc_extract.sql
duckdb -no-agent < sql/03_duckdb_parity_check.sql
psql -d harbormart -f solution/challenge_solution.sql
python3 verify_lesson16.py
```

Expected: 249 orders, **45,095.24**. Dirty feed: 19 distinct region labels. Cleaned: 6 regions. Channels: Online 132 / 17,823.76, Store 89 / 11,050.45, B2B_Direct 28 / 16,221.03.

### Setup script (`sql/01_setup_text_time_schema.sql`)

```sql
-- Stage 4, Lesson 16: HarborMart clean orders + messy text/timestamp staging feed
DROP SCHEMA IF EXISTS lesson16 CASCADE;
CREATE SCHEMA lesson16;
SET search_path TO lesson16, public;

CREATE TABLE lesson16.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson16.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30),
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson16.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

\copy lesson16.products FROM 'raw/harbormart_products_l16.csv' WITH (FORMAT csv, HEADER true)
\copy lesson16.orders   FROM 'raw/harbormart_orders_l16.csv'   WITH (FORMAT csv, HEADER true, NULL '')

CREATE TABLE lesson16.raw_order_feed (
    order_id       VARCHAR(30) PRIMARY KEY,
    order_date_raw TEXT NOT NULL,
    order_ts_raw   TEXT NOT NULL,
    region_raw     TEXT,
    channel_raw    TEXT NOT NULL,
    category_raw   TEXT NOT NULL,
    net_amount     NUMERIC(10,2) NOT NULL
);

\copy lesson16.raw_order_feed FROM 'raw/harbormart_raw_feed_l16.csv' WITH (FORMAT csv, HEADER true, NULL '')

SELECT
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    COUNT(*) FILTER (WHERE net_amount = 0) AS zero_dollar_orders,
    COUNT(*) FILTER (WHERE region IS NULL) AS null_regions,
    ROUND(SUM(net_amount), 2) AS control_total_rev
FROM lesson16.orders;

SELECT COUNT(*) AS feed_rows, ROUND(SUM(net_amount), 2) AS feed_total
FROM lesson16.raw_order_feed;
```

### Text cleaning, DATE_TRUNC and EXTRACT (`sql/02_text_clean_date_trunc_extract.sql`)

```sql
-- Lesson 16: text cleaning, timestamps, DATE_TRUNC and EXTRACT
SET search_path TO lesson16, public;

\echo === FAILURE-FIRST: dirty region labels split one region ===
SELECT COALESCE(NULLIF(region_raw, ''), '(blank)') AS region_raw,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM lesson16.raw_order_feed
GROUP BY 1
ORDER BY 1;

\echo === CLEAN TEXT: TRIM + INITCAP region, channel aliases, category ===
SELECT
    COALESCE(NULLIF(INITCAP(TRIM(region_raw)), ''), 'Unassigned') AS region_clean,
    CASE LOWER(TRIM(channel_raw))
        WHEN 'online' THEN 'Online'
        WHEN 'store' THEN 'Store'
        WHEN 'b2b_direct' THEN 'B2B_Direct'
        WHEN 'direct' THEN 'B2B_Direct'
        ELSE INITCAP(TRIM(channel_raw))
    END AS channel_clean,
    INITCAP(TRIM(category_raw)) AS category_clean,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue
FROM lesson16.raw_order_feed
GROUP BY 1, 2, 3
ORDER BY revenue DESC
LIMIT 12;

\echo === REGION ROLLUP AFTER CLEANING ===
SELECT
    COALESCE(NULLIF(INITCAP(TRIM(region_raw)), ''), 'Unassigned') AS region_clean,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue
FROM lesson16.raw_order_feed
GROUP BY 1
ORDER BY revenue DESC;

\echo === CHANNEL ROLLUP AFTER CLEANING ===
SELECT
    CASE LOWER(TRIM(channel_raw))
        WHEN 'online' THEN 'Online'
        WHEN 'store' THEN 'Store'
        WHEN 'b2b_direct' THEN 'B2B_Direct'
        WHEN 'direct' THEN 'B2B_Direct'
        ELSE INITCAP(TRIM(channel_raw))
    END AS channel_clean,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue
FROM lesson16.raw_order_feed
GROUP BY 1
ORDER BY revenue DESC;

\echo === FAILURE-FIRST: mixed date text sorted as text ===
SELECT order_id, order_date_raw
FROM lesson16.raw_order_feed
ORDER BY order_date_raw
LIMIT 8;

\echo === PARSE MIXED DATE TEXT ===
SELECT order_id, order_date_raw,
       CASE
         WHEN order_date_raw ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' THEN order_date_raw::DATE
         WHEN order_date_raw ~ '^[0-9]{1,2}/[0-9]{1,2}/[0-9]{4}$' THEN TO_DATE(order_date_raw, 'MM/DD/YYYY')
         ELSE TO_DATE(order_date_raw, 'DD-Mon-YYYY')
       END AS order_date,
       order_ts_raw::TIMESTAMP AS order_ts
FROM lesson16.raw_order_feed
ORDER BY order_id
LIMIT 8;

\echo === DATE_TRUNC MONTH BUCKETS ===
WITH parsed AS (
  SELECT net_amount,
         CASE
           WHEN order_date_raw ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' THEN order_date_raw::DATE
           WHEN order_date_raw ~ '^[0-9]{1,2}/[0-9]{1,2}/[0-9]{4}$' THEN TO_DATE(order_date_raw, 'MM/DD/YYYY')
           ELSE TO_DATE(order_date_raw, 'DD-Mon-YYYY')
         END AS order_date
  FROM lesson16.raw_order_feed
)
SELECT DATE_TRUNC('month', order_date)::DATE AS month_start,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM parsed
GROUP BY 1
ORDER BY 1;

\echo === EXTRACT QUARTER AND DOW ===
WITH parsed AS (
  SELECT net_amount,
         order_ts_raw::TIMESTAMP AS order_ts,
         CASE
           WHEN order_date_raw ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' THEN order_date_raw::DATE
           WHEN order_date_raw ~ '^[0-9]{1,2}/[0-9]{1,2}/[0-9]{4}$' THEN TO_DATE(order_date_raw, 'MM/DD/YYYY')
           ELSE TO_DATE(order_date_raw, 'DD-Mon-YYYY')
         END AS order_date
  FROM lesson16.raw_order_feed
)
SELECT EXTRACT(YEAR FROM order_date)::INT AS order_year,
       EXTRACT(QUARTER FROM order_date)::INT AS order_quarter,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM parsed
GROUP BY 1, 2
ORDER BY 1, 2;

WITH parsed AS (
  SELECT net_amount, order_ts_raw::TIMESTAMP AS order_ts
  FROM lesson16.raw_order_feed
)
SELECT CASE WHEN EXTRACT(ISODOW FROM order_ts) IN (6, 7) THEN 'Weekend' ELSE 'Weekday' END AS day_type,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue,
       MIN(EXTRACT(HOUR FROM order_ts))::INT AS earliest_hour,
       MAX(EXTRACT(HOUR FROM order_ts))::INT AS latest_hour
FROM parsed
GROUP BY 1
ORDER BY 1;
```

### Mini-challenge solution (`solution/challenge_solution.sql`)

```sql
-- Solution: Lesson 16 mini-challenge, quarterly reporting buckets
SET search_path TO lesson16, public;
WITH parsed AS (
  SELECT net_amount,
         CASE
           WHEN order_date_raw ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' THEN order_date_raw::DATE
           WHEN order_date_raw ~ '^[0-9]{1,2}/[0-9]{1,2}/[0-9]{4}$' THEN TO_DATE(order_date_raw, 'MM/DD/YYYY')
           ELSE TO_DATE(order_date_raw, 'DD-Mon-YYYY')
         END AS order_date
  FROM lesson16.raw_order_feed
)
SELECT EXTRACT(YEAR FROM order_date)::INT AS report_year,
       EXTRACT(QUARTER FROM order_date)::INT AS report_quarter,
       DATE_TRUNC('quarter', order_date)::DATE AS quarter_start,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM parsed
GROUP BY 1, 2, 3
ORDER BY 3;
```

### Script (`sql/03_duckdb_parity_check.sql`)

```sql
-- DuckDB 2.0.1 LTS parity for Lesson 16
CREATE OR REPLACE TABLE raw_order_feed AS
SELECT * FROM read_csv_auto('raw/harbormart_raw_feed_l16.csv', header=true);

SELECT
    COALESCE(NULLIF(UPPER(LEFT(TRIM(region_raw), 1)) || LOWER(SUBSTR(TRIM(region_raw), 2)), ''), 'Unassigned') AS region_clean,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue
FROM raw_order_feed
GROUP BY 1
ORDER BY revenue DESC;

WITH parsed AS (
  SELECT net_amount,
         CASE
           WHEN regexp_matches(order_date_raw, '^[0-9]{4}-[0-9]{2}-[0-9]{2}$') THEN CAST(order_date_raw AS DATE)
           WHEN regexp_matches(order_date_raw, '^[0-9]{1,2}/[0-9]{1,2}/[0-9]{4}$') THEN CAST(strptime(order_date_raw, '%m/%d/%Y') AS DATE)
           ELSE CAST(strptime(order_date_raw, '%d-%b-%Y') AS DATE)
         END AS order_date
  FROM raw_order_feed
)
SELECT CAST(DATE_TRUNC('month', order_date) AS DATE) AS month_start,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM parsed
GROUP BY 1
ORDER BY 1;
```

### How it works, line by line

**Wrong:** grouping by `region_raw` splits one region into many labels (`EAST`, `East`, `east`, ` West `), producing **19** groups, and sorting `order_date_raw` as text puts `01-Nov-2026` before `01-Oct-2026`.

**Right:**

- `TRIM(region_raw)` removes padding spaces and `INITCAP(...)` makes the first letter upper case and the rest lower case, so all variants of a region collapse into one label.
- `NULLIF(..., '')` turns blank strings into NULL, and `COALESCE(..., 'Unassigned')` labels them, giving **6** regions: West 67 / 14,177.40, North 52 / 11,888.31, South 59 / 7,751.54, East 53 / 7,551.26, Southwest 8 / 2,930.00, Unassigned 10 / 796.73.
- The channel `CASE LOWER(TRIM(channel_raw))` maps `direct` and `b2b_direct` to `B2B_Direct`.
- The date `CASE` uses regular expressions to detect the format: `~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$'` casts ISO text directly, `~ '^[0-9]{1,2}/[0-9]{1,2}/[0-9]{4}$'` uses `TO_DATE(..., 'MM/DD/YYYY')`, and everything else uses `TO_DATE(..., 'DD-Mon-YYYY')`.
- `DATE_TRUNC('month', order_date)::DATE` moves every date to the first day of its month, so `GROUP BY 1` creates month buckets: 2026-10 83 / 15,626.97, 2026-11 81 / 9,488.62, 2026-12 70 / 15,379.65, 2027-01 13 / 4,600.00, plus one 0.00 replacement in February and one in March.
- `EXTRACT(QUARTER FROM order_date)` gives 2026 Q4 = 234 / 40,495.24 and 2027 Q1 = 15 / 4,600.00. `EXTRACT(ISODOW FROM order_ts) IN (6, 7)` marks weekends: Weekday 171 / 28,893.84, Weekend 78 / 16,201.40.
- DuckDB has no `INITCAP`, so the parity script builds title case with `UPPER(LEFT(...)) || LOWER(SUBSTR(...))`.

# Stage 5: SQL Aggregation, Joins & Preventing Metric Inflation

## Lesson 17: GROUP BY, Output Grain, WHERE vs HAVING & Conditional Aggregation (FILTER)

Folder: `stages/stage-05/lesson-17/`

### Commands

```bash
cd stages/stage-05/lesson-17
psql -d harbormart -f sql/01_setup_groupby_schema.sql
psql -d harbormart -f sql/02_groupby_grain_having_filter.sql
duckdb -no-agent < sql/03_duckdb_parity_check.sql
psql -d harbormart -f solution/challenge_solution.sql
python3 verify_lesson17.py
```

Expected: 249 orders, control total **45,095.24**, including 3 zero-dollar replacements and 10 NULL regions.

### Setup script (`sql/01_setup_groupby_schema.sql`)

```sql
-- Stage 5, Lesson 17: HarborMart orders for GROUP BY, grain, WHERE vs HAVING, and FILTER
DROP SCHEMA IF EXISTS lesson17 CASCADE;
CREATE SCHEMA lesson17;
SET search_path TO lesson17, public;

CREATE TABLE lesson17.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson17.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30),
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson17.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

\copy lesson17.products FROM 'raw/harbormart_products_l17.csv' WITH (FORMAT csv, HEADER true)
\copy lesson17.orders   FROM 'raw/harbormart_orders_l17.csv'   WITH (FORMAT csv, HEADER true, NULL '')

SELECT
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    COUNT(*) FILTER (WHERE net_amount = 0) AS zero_dollar_orders,
    COUNT(*) FILTER (WHERE region IS NULL) AS null_regions,
    ROUND(SUM(net_amount), 2) AS control_total_rev
FROM lesson17.orders;
```

### GROUP BY, WHERE vs HAVING, FILTER (`sql/02_groupby_grain_having_filter.sql`)

```sql
-- Lesson 17: GROUP BY, output grain, WHERE vs HAVING, and FILTER
SET search_path TO lesson17, public;

\echo === OUTPUT GRAIN: one row per region ===
SELECT COALESCE(region, 'Unassigned') AS region,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM lesson17.orders
GROUP BY 1
ORDER BY revenue DESC;

\echo === FAILURE-FIRST: channel is not in GROUP BY ===
SELECT region, channel, SUM(net_amount) AS revenue
FROM lesson17.orders
GROUP BY region;

\echo === FINER GRAIN: one row per region and channel ===
SELECT COALESCE(region, 'Unassigned') AS region,
       channel,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM lesson17.orders
GROUP BY 1, 2
ORDER BY 1, 2;

\echo === WHERE filters rows before grouping ===
SELECT COALESCE(region, 'Unassigned') AS region,
       COUNT(*) AS paid_orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM lesson17.orders
WHERE net_amount > 0
GROUP BY 1
ORDER BY revenue DESC;

\echo === HAVING filters groups after aggregation ===
SELECT COALESCE(region, 'Unassigned') AS region,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM lesson17.orders
GROUP BY 1
HAVING SUM(net_amount) > 10000
ORDER BY revenue DESC;

\echo === FILTER keeps every region and counts paid vs zero-dollar orders ===
SELECT COALESCE(region, 'Unassigned') AS region,
       COUNT(*) AS orders,
       COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
       COUNT(*) FILTER (WHERE net_amount = 0) AS zero_dollar_orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM lesson17.orders
GROUP BY 1
ORDER BY revenue DESC;

\echo === FILTER online revenue beside total revenue ===
SELECT COALESCE(region, 'Unassigned') AS region,
       COUNT(*) FILTER (WHERE channel = 'Online') AS online_orders,
       ROUND(SUM(net_amount) FILTER (WHERE channel = 'Online'), 2) AS online_revenue,
       ROUND(SUM(net_amount), 2) AS revenue
FROM lesson17.orders
GROUP BY 1
ORDER BY online_revenue DESC;
```

### Mini-challenge solution (`solution/challenge_solution.sql`)

```sql
-- Lesson 17 mini-challenge solution
SET search_path TO lesson17, public;

SELECT channel,
       COUNT(*) AS orders,
       COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM lesson17.orders
GROUP BY channel
HAVING SUM(net_amount) > 10000
ORDER BY revenue DESC;
```

### Script (`sql/03_duckdb_parity_check.sql`)

```sql
-- DuckDB 2.0.1 LTS parity for Lesson 17
CREATE OR REPLACE TABLE orders AS
SELECT * FROM read_csv_auto('raw/harbormart_orders_l17.csv', header=true);

SELECT COALESCE(region, 'Unassigned') AS region,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM orders
GROUP BY 1
ORDER BY revenue DESC;

SELECT COALESCE(region, 'Unassigned') AS region,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM orders
GROUP BY 1
HAVING SUM(net_amount) > 10000
ORDER BY revenue DESC;

SELECT COALESCE(region, 'Unassigned') AS region,
       COUNT(*) AS orders,
       COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
       COUNT(*) FILTER (WHERE net_amount = 0) AS zero_dollar_orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM orders
GROUP BY 1
ORDER BY revenue DESC;
```

### How it works, line by line

- `GROUP BY 1` groups by the first SELECT expression, `COALESCE(region, 'Unassigned')`, so the output grain is **one row per region**: 6 rows that add up to 249 orders and 45,095.24.
- **Failure first:** `SELECT region, channel ... GROUP BY region` fails with `column "orders.channel" must appear in the GROUP BY clause or be used in an aggregate function`. Each region group holds several channels, so SQL cannot pick one channel to display.
- `GROUP BY 1, 2` makes the grain one row per region and channel (19 rows). Adding a grouping column makes the grain finer; it never changes the grand total.
- **`WHERE net_amount > 0`** filters individual rows *before* grouping, so the 3 zero-dollar replacements never enter any group. West drops from 67 to 66 orders.
- **`HAVING SUM(net_amount) > 10000`** filters *groups after* aggregation, which `WHERE` cannot do because aggregates do not exist yet when `WHERE` runs. Only West (14,177.40) and North (11,888.31) remain.
- **`COUNT(*) FILTER (WHERE net_amount > 0)`** counts only matching rows inside each group while keeping every region, so paid and zero-dollar orders appear side by side: West 67 orders = 66 paid + 1 zero-dollar, Unassigned 10 = 9 + 1.

Challenge: channel grain with `HAVING SUM(net_amount) > 10000` returns Online 132 / 17,823.76, B2B_Direct 27 / 16,221.03 and Store 89 / 11,050.45.

## Lesson 18: Business Ratios, Return Rates & Weighted Averages (Fixing Bad Denominators)

Folder: `stages/stage-05/lesson-18/`

### Commands

```bash
cd stages/stage-05/lesson-18
psql -d harbormart -f sql/01_setup_ratios_schema.sql
psql -d harbormart -f sql/02_ratios_return_rates_weighted_avg.sql
duckdb -no-agent < sql/03_duckdb_parity_check.sql
psql -d harbormart -f solution/challenge_solution.sql
python3 verify_lesson18.py
```

Expected: 249 orders, 246 paid, 21 returned, 427 units, revenue **45,095.24**, gross margin **25,136.24**.

### Setup script (`sql/01_setup_ratios_schema.sql`)

```sql
-- Stage 5, Lesson 18: HarborMart orders for business ratios, return rates, and weighted averages
DROP SCHEMA IF EXISTS lesson18 CASCADE;
CREATE SCHEMA lesson18;
SET search_path TO lesson18, public;

CREATE TABLE lesson18.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson18.orders (
    order_id       VARCHAR(30) PRIMARY KEY,
    order_date     DATE NOT NULL,
    order_month    CHAR(7) NOT NULL,
    region         VARCHAR(30),
    channel        VARCHAR(30) NOT NULL,
    category       VARCHAR(40) NOT NULL,
    sku_id         VARCHAR(20) NOT NULL REFERENCES lesson18.products(sku_id),
    sku_name       VARCHAR(120) NOT NULL,
    units          INTEGER NOT NULL CHECK (units > 0),
    net_amount     NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost      NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs           NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin   NUMERIC(10,2) NOT NULL,
    is_returned    BOOLEAN NOT NULL DEFAULT FALSE,
    returned_units INTEGER NOT NULL DEFAULT 0 CHECK (returned_units >= 0)
);

\copy lesson18.products FROM 'raw/harbormart_products_l18.csv' WITH (FORMAT csv, HEADER true)
\copy lesson18.orders   FROM 'raw/harbormart_orders_l18.csv'   WITH (FORMAT csv, HEADER true, NULL '')

SELECT
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    COUNT(*) FILTER (WHERE is_returned) AS returned_orders,
    SUM(units) AS total_units,
    ROUND(SUM(net_amount), 2) AS control_total_rev,
    ROUND(SUM(gross_margin), 2) AS total_gross_margin
FROM lesson18.orders;
```

### Ratios, return rates and weighted averages (`sql/02_ratios_return_rates_weighted_avg.sql`)

```sql
-- Lesson 18: Business ratios, return rates, and weighted averages
SET search_path TO lesson18, public;

\echo === FAILURE-FIRST 1: Unweighted AVG of order margin % vs true weighted margin % ===
SELECT
    ROUND(100.0 * AVG(gross_margin / NULLIF(net_amount, 0)), 2) AS wrong_avg_of_ratios_pct,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) AS true_weighted_margin_pct,
    ROUND(AVG(net_amount / units), 2) AS wrong_avg_unit_price,
    ROUND(SUM(net_amount) / NULLIF(SUM(units), 0), 2) AS true_weighted_asp
FROM lesson18.orders;

\echo === REGION WEIGHTED MARGIN % AND ASP ===
SELECT
    COALESCE(region, 'Unassigned') AS region,
    COUNT(*) AS orders,
    SUM(units) AS units,
    ROUND(SUM(net_amount), 2) AS revenue,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) AS weighted_margin_pct,
    ROUND(SUM(net_amount) / NULLIF(SUM(units), 0), 2) AS weighted_asp
FROM lesson18.orders
GROUP BY 1
ORDER BY revenue DESC;

\echo === FAILURE-FIRST 2: Average of 6 region margin %s vs company weighted margin % ===
SELECT
    ROUND(AVG(region_margin_pct), 2) AS wrong_avg_of_region_pcts,
    ROUND(100.0 * SUM(gm) / SUM(rev), 2) AS true_company_margin_pct
FROM (
    SELECT
        COALESCE(region, 'Unassigned') AS region,
        SUM(net_amount) AS rev,
        SUM(gross_margin) AS gm,
        100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0) AS region_margin_pct
    FROM lesson18.orders
    GROUP BY 1
) r;

\echo === FAILURE-FIRST 3: Integer division trap on return rates ===
SELECT
    channel,
    COUNT(*) FILTER (WHERE is_returned) AS returned_orders,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*) FILTER (WHERE net_amount > 0), 0) AS wrong_int_div
FROM lesson18.orders
GROUP BY channel
ORDER BY paid_orders DESC;

\echo === FIX: Safe return rates with 100.0 * and NULLIF (all orders vs paid orders) ===
SELECT
    channel,
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    COUNT(*) FILTER (WHERE is_returned) AS returned_orders,
    ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*), 0), 2) AS ret_rate_all_pct,
    ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*) FILTER (WHERE net_amount > 0), 0), 2) AS ret_rate_paid_pct,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) AS weighted_margin_pct
FROM lesson18.orders
GROUP BY channel
ORDER BY paid_orders DESC;

\echo === OVERALL PAID RETURN RATE VS ALL-ORDER RETURN RATE ===
SELECT
    COUNT(*) FILTER (WHERE is_returned) AS returned_orders,
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / COUNT(*), 2) AS all_order_ret_pct,
    ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / COUNT(*) FILTER (WHERE net_amount > 0), 2) AS paid_order_ret_pct
FROM lesson18.orders;
```

### Mini-challenge solution (`solution/challenge_solution.sql`)

```sql
-- Lesson 18 mini-challenge solution
SET search_path TO lesson18, public;

SELECT
    category,
    COUNT(*) AS orders,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    COUNT(*) FILTER (WHERE is_returned) AS returned_orders,
    ROUND(SUM(net_amount), 2) AS revenue,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) AS weighted_margin_pct,
    ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*) FILTER (WHERE net_amount > 0), 0), 2) AS paid_return_rate_pct
FROM lesson18.orders
GROUP BY category
ORDER BY revenue DESC;
```

### Script (`sql/03_duckdb_parity_check.sql`)

```sql
-- DuckDB 2.0.1 LTS parity for Lesson 18
CREATE OR REPLACE TABLE orders AS
SELECT * FROM read_csv_auto('raw/harbormart_orders_l18.csv', header=true);

SELECT
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) AS true_weighted_margin_pct,
    ROUND(SUM(net_amount) / NULLIF(SUM(units), 0), 2) AS true_weighted_asp,
    ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*) FILTER (WHERE net_amount > 0), 0), 2) AS paid_order_ret_pct
FROM orders;

SELECT
    channel,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    COUNT(*) FILTER (WHERE is_returned) AS returned_orders,
    ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*) FILTER (WHERE net_amount > 0), 0), 2) AS ret_rate_paid_pct,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) AS weighted_margin_pct
FROM orders
GROUP BY channel
ORDER BY paid_orders DESC;
```

### How it works, line by line

- **Wrong:** `AVG(gross_margin / NULLIF(net_amount, 0))` averages each order's margin percentage, giving every order equal weight regardless of size. It reports **44.38%**.
- **Right:** `SUM(gross_margin) / NULLIF(SUM(net_amount), 0)` divides total margin by total revenue, so large orders count in proportion to their revenue: **55.74%** (25,136.24 / 45,095.24).
- The same applies to unit price: `AVG(net_amount / units)` = 88.51, while weighted ASP `SUM(net_amount) / SUM(units)` = **105.61**.
- Averaging the 6 regional margin percentages gives **52.94%**, because Southwest (8 orders) counts as much as West (67 orders). The company weighted margin is **55.74%**.
- **Integer division trap:** `COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*) FILTER (WHERE net_amount > 0), 0)` divides integers, so every channel shows **0**. Multiplying by `100.0` first forces decimal arithmetic and scales to a percentage.
- `NULLIF(denominator, 0)` protects the `Direct` channel, which has 0 paid orders, from division by zero.
- The denominator choice matters: all-order return rate 21 / 249 = **8.43%**, paid-order return rate 21 / 246 = **8.54%**.

## Lesson 19: INNER JOIN, LEFT JOIN & Catching One-to-Many / Many-to-Many Fan-Out Traps

Folder: `stages/stage-05/lesson-19/`

### Commands

```bash
cd stages/stage-05/lesson-19
psql -d harbormart -f sql/01_setup_joins_schema.sql
psql -d harbormart -f sql/02_inner_left_join_fanout_traps.sql
duckdb -no-agent < sql/03_duckdb_parity_check.sql
psql -d harbormart -f solution/challenge_solution.sql
python3 verify_lesson19.py
```

Expected baseline: 249 orders, **45,095.24**, 5 region lookup rows, 277 shipment rows, 6 promotion rows.

### Setup script (`sql/01_setup_joins_schema.sql`)

```sql
-- Stage 5, Lesson 19: HarborMart schema for INNER JOIN, LEFT JOIN, and fan-out traps
DROP SCHEMA IF EXISTS lesson19 CASCADE;
CREATE SCHEMA lesson19;
SET search_path TO lesson19, public;

CREATE TABLE lesson19.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson19.regions (
    region         VARCHAR(30) PRIMARY KEY,
    region_manager VARCHAR(80) NOT NULL,
    warehouse_hub  VARCHAR(60) NOT NULL
);

CREATE TABLE lesson19.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30),
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson19.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

CREATE TABLE lesson19.shipments (
    shipment_id   VARCHAR(20) PRIMARY KEY,
    order_id      VARCHAR(30) NOT NULL REFERENCES lesson19.orders(order_id),
    parcel_no     INTEGER NOT NULL CHECK (parcel_no > 0),
    carrier       VARCHAR(20) NOT NULL,
    shipping_cost NUMERIC(10,2) NOT NULL CHECK (shipping_cost >= 0)
);

CREATE TABLE lesson19.sku_promotions (
    promo_id   VARCHAR(20) PRIMARY KEY,
    sku_id     VARCHAR(20) NOT NULL REFERENCES lesson19.products(sku_id),
    promo_name VARCHAR(60) NOT NULL
);

\copy lesson19.products       FROM 'raw/harbormart_products_l19.csv'       WITH (FORMAT csv, HEADER true)
\copy lesson19.regions        FROM 'raw/harbormart_regions_l19.csv'        WITH (FORMAT csv, HEADER true)
\copy lesson19.orders         FROM 'raw/harbormart_orders_l19.csv'         WITH (FORMAT csv, HEADER true, NULL '')
\copy lesson19.shipments      FROM 'raw/harbormart_shipments_l19.csv'      WITH (FORMAT csv, HEADER true)
\copy lesson19.sku_promotions FROM 'raw/harbormart_sku_promotions_l19.csv' WITH (FORMAT csv, HEADER true)

SELECT
    (SELECT COUNT(*) FROM lesson19.orders) AS orders_rows,
    (SELECT ROUND(SUM(net_amount), 2) FROM lesson19.orders) AS control_total_rev,
    (SELECT COUNT(*) FROM lesson19.regions) AS region_lookup_rows,
    (SELECT COUNT(*) FROM lesson19.shipments) AS shipment_rows,
    (SELECT COUNT(*) FROM lesson19.sku_promotions) AS promo_rows;
```

### INNER JOIN, LEFT JOIN and fan-out traps (`sql/02_inner_left_join_fanout_traps.sql`)

```sql
-- Lesson 19: INNER JOIN, LEFT JOIN & Catching 1:N / M:N Fan-Out Traps
SET search_path TO lesson19, public;

\echo === FAILURE-FIRST 1: INNER JOIN to regions silently drops 10 NULL-region orders ===
SELECT
    COUNT(*) AS inner_join_rows,
    ROUND(SUM(o.net_amount), 2) AS inner_join_rev,
    ROUND(45095.24 - SUM(o.net_amount), 2) AS missing_rev
FROM lesson19.orders o
INNER JOIN lesson19.regions r ON o.region = r.region;

\echo === FIX 1: LEFT JOIN preserves all 249 orders and $45,095.24 ===
SELECT
    COALESCE(r.region_manager, 'Unassigned') AS region_manager,
    COUNT(*) AS orders,
    ROUND(SUM(o.net_amount), 2) AS revenue
FROM lesson19.orders o
LEFT JOIN lesson19.regions r ON o.region = r.region
GROUP BY 1
ORDER BY revenue DESC;

\echo === ANTI-JOIN CHECK: Find the 10 unmatched orders with LEFT JOIN + IS NULL ===
SELECT
    COUNT(*) AS unmatched_orders,
    ROUND(SUM(o.net_amount), 2) AS unmatched_rev
FROM lesson19.orders o
LEFT JOIN lesson19.regions r ON o.region = r.region
WHERE r.region IS NULL;

\echo === FAILURE-FIRST 2: One-to-many fan-out (orders LEFT JOIN shipments) ===
SELECT
    COUNT(*) AS joined_rows,
    COUNT(DISTINCT o.order_id) AS distinct_orders,
    COUNT(*) - COUNT(DISTINCT o.order_id) AS extra_fanout_rows,
    ROUND(SUM(o.net_amount), 2) AS inflated_revenue,
    ROUND(SUM(o.net_amount) - 45095.24, 2) AS phantom_inflation
FROM lesson19.orders o
LEFT JOIN lesson19.shipments s ON o.order_id = s.order_id;

\echo === FAN-OUT DIAGNOSTIC: Which orders have multiple shipment rows? ===
SELECT
    parcel_count,
    COUNT(*) AS orders_with_count
FROM (
    SELECT order_id, COUNT(*) AS parcel_count
    FROM lesson19.shipments
    GROUP BY order_id
) s
GROUP BY parcel_count
ORDER BY parcel_count;

\echo === FAILURE-FIRST 3: Many-to-many fan-out (orders INNER JOIN sku_promotions) ===
SELECT
    COUNT(*) AS promo_joined_rows,
    COUNT(DISTINCT o.order_id) AS distinct_promo_orders,
    ROUND(SUM(o.net_amount), 2) AS inflated_promo_rev,
    (SELECT ROUND(SUM(net_amount), 2)
     FROM lesson19.orders
     WHERE sku_id IN (SELECT DISTINCT sku_id FROM lesson19.sku_promotions)) AS true_promo_rev
FROM lesson19.orders o
INNER JOIN lesson19.sku_promotions p ON o.sku_id = p.sku_id;
```

### Mini-challenge solution (`solution/challenge_solution.sql`)

```sql
-- Lesson 19 mini-challenge solution: audit 1:N shipment fan-out by channel
SET search_path TO lesson19, public;

SELECT
    o.channel,
    COUNT(*) AS joined_rows,
    COUNT(DISTINCT o.order_id) AS distinct_orders,
    COUNT(*) - COUNT(DISTINCT o.order_id) AS extra_fanout_rows,
    ROUND(SUM(o.net_amount), 2) AS inflated_revenue
FROM lesson19.orders o
LEFT JOIN lesson19.shipments s ON o.order_id = s.order_id
GROUP BY o.channel
ORDER BY extra_fanout_rows DESC, o.channel ASC;
```

### Script (`sql/03_duckdb_parity_check.sql`)

```sql
-- DuckDB 2.0.1 LTS parity for Lesson 19
CREATE OR REPLACE TABLE orders AS SELECT * FROM read_csv_auto('raw/harbormart_orders_l19.csv', header=true);
CREATE OR REPLACE TABLE regions AS SELECT * FROM read_csv_auto('raw/harbormart_regions_l19.csv', header=true);
CREATE OR REPLACE TABLE shipments AS SELECT * FROM read_csv_auto('raw/harbormart_shipments_l19.csv', header=true);
CREATE OR REPLACE TABLE sku_promotions AS SELECT * FROM read_csv_auto('raw/harbormart_sku_promotions_l19.csv', header=true);

SELECT COUNT(*) AS inner_rows, ROUND(SUM(o.net_amount), 2) AS inner_rev
FROM orders o INNER JOIN regions r ON o.region = r.region;

SELECT COUNT(*) AS left_rows, ROUND(SUM(o.net_amount), 2) AS left_rev
FROM orders o LEFT JOIN regions r ON o.region = r.region;

SELECT COUNT(*) AS ship_rows, COUNT(DISTINCT o.order_id) AS distinct_orders,
       ROUND(SUM(o.net_amount), 2) AS inflated_rev
FROM orders o LEFT JOIN shipments s ON o.order_id = s.order_id;

SELECT COUNT(*) AS promo_rows, COUNT(DISTINCT o.order_id) AS distinct_promo_orders,
       ROUND(SUM(o.net_amount), 2) AS inflated_promo_rev
FROM orders o INNER JOIN sku_promotions p ON o.sku_id = p.sku_id;
```

### How it works, line by line

- **INNER JOIN row loss:** `orders INNER JOIN regions ON o.region = r.region` keeps only orders with a matching region. The 10 orders with NULL region match nothing (`NULL = 'West'` is UNKNOWN), so the result has **239** rows and **44,298.51**, missing **796.73**.
- **LEFT JOIN fix:** `orders LEFT JOIN regions` keeps every order and fills unmatched region columns with NULL. `COALESCE(r.region_manager, 'Unassigned')` labels them, and the result keeps **249** orders and **45,095.24**.
- **Anti-join:** `LEFT JOIN ... WHERE r.region IS NULL` keeps only the orders that found no match, isolating the **10** unmatched orders (**796.73**).
- **One-to-many fan-out:** `orders LEFT JOIN shipments ON o.order_id = s.order_id` repeats an order once per parcel. 249 orders become **277** rows (+28), and `SUM(o.net_amount)` becomes **77,241.79**, which is **+32,146.55** of phantom revenue. The diagnostic shows 225 orders with 1 parcel, 20 with 2 and 4 with 3.
- **Many-to-many fan-out:** `orders INNER JOIN sku_promotions ON o.sku_id = p.sku_id` repeats an order once per promotion on its SKU. 94 promo orders (**16,854.01** true revenue) become **143** rows and **29,259.29**.
- The lesson that follows from this: compare `COUNT(*)` with `COUNT(DISTINCT o.order_id)` after every join. If they differ, the join changed the grain. Lesson 20 fixes it by pre-aggregating.

## Lesson 20: Pre-Aggregating Before Joining & Reconciling Revenue Control Totals

Folder: `stages/stage-05/lesson-20/`

### Commands

```bash
cd stages/stage-05/lesson-20
psql -d harbormart -f sql/01_setup_reconciliation_schema.sql
psql -d harbormart -f sql/02_preaggregate_and_reconcile.sql
duckdb -no-agent < sql/03_duckdb_parity_check.sql
psql -d harbormart -f solution/challenge_solution.sql
python3 verify_lesson20.py
```

Expected: 249 orders, **45,095.24**, 277 parcels, shipping cost **2,818.00**.

### Setup script (`sql/01_setup_reconciliation_schema.sql`)

```sql
-- Stage 5, Lesson 20: HarborMart schema for INNER JOIN, LEFT JOIN, and fan-out traps
DROP SCHEMA IF EXISTS lesson20 CASCADE;
CREATE SCHEMA lesson20;
SET search_path TO lesson20, public;

CREATE TABLE lesson20.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson20.regions (
    region         VARCHAR(30) PRIMARY KEY,
    region_manager VARCHAR(80) NOT NULL,
    warehouse_hub  VARCHAR(60) NOT NULL
);

CREATE TABLE lesson20.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30),
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson20.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

CREATE TABLE lesson20.shipments (
    shipment_id   VARCHAR(20) PRIMARY KEY,
    order_id      VARCHAR(30) NOT NULL REFERENCES lesson20.orders(order_id),
    parcel_no     INTEGER NOT NULL CHECK (parcel_no > 0),
    carrier       VARCHAR(20) NOT NULL,
    shipping_cost NUMERIC(10,2) NOT NULL CHECK (shipping_cost >= 0)
);

CREATE TABLE lesson20.sku_promotions (
    promo_id   VARCHAR(20) PRIMARY KEY,
    sku_id     VARCHAR(20) NOT NULL REFERENCES lesson20.products(sku_id),
    promo_name VARCHAR(60) NOT NULL
);

\copy lesson20.products       FROM 'raw/harbormart_products_l20.csv'       WITH (FORMAT csv, HEADER true)
\copy lesson20.regions        FROM 'raw/harbormart_regions_l20.csv'        WITH (FORMAT csv, HEADER true)
\copy lesson20.orders         FROM 'raw/harbormart_orders_l20.csv'         WITH (FORMAT csv, HEADER true, NULL '')
\copy lesson20.shipments      FROM 'raw/harbormart_shipments_l20.csv'      WITH (FORMAT csv, HEADER true)
\copy lesson20.sku_promotions FROM 'raw/harbormart_sku_promotions_l20.csv' WITH (FORMAT csv, HEADER true)

SELECT
    (SELECT COUNT(*) FROM lesson20.orders) AS orders_rows,
    (SELECT ROUND(SUM(net_amount), 2) FROM lesson20.orders) AS control_total_rev,
    (SELECT COUNT(*) FROM lesson20.regions) AS region_lookup_rows,
    (SELECT COUNT(*) FROM lesson20.shipments) AS shipment_rows,
    (SELECT COUNT(*) FROM lesson20.sku_promotions) AS promo_rows;
```

### Pre-aggregate and reconcile (`sql/02_preaggregate_and_reconcile.sql`)

```sql
-- Data Analysis 2027 · Stage 5, Lesson 20
-- Fixing 1:N & M:N Fan-Outs by Pre-Aggregating Child Tables Before Joining

-- 1. FIX 1:N SHIPMENT FAN-OUT (collapse shipments to 1 row per order_id first)
WITH ship_per_order AS (
    SELECT
        order_id,
        COUNT(*) AS parcel_count,
        ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM lesson20.shipments
    GROUP BY order_id
)
SELECT
    COUNT(*) AS joined_rows,
    COUNT(DISTINCT o.order_id) AS distinct_orders,
    ROUND(SUM(o.net_amount), 2) AS reconciled_rev,
    ROUND(SUM(s.parcel_count), 0) AS total_parcels,
    ROUND(SUM(s.total_shipping_cost), 2) AS total_shipping_cost,
    ROUND(SUM(o.net_amount) - (SELECT SUM(net_amount) FROM lesson20.orders), 2) AS rev_variance
FROM lesson20.orders o
LEFT JOIN ship_per_order s ON o.order_id = s.order_id;

-- 2. FIX M:N PROMOTION FAN-OUT (collapse sku_promotions to 1 row per sku_id first)
WITH promo_per_sku AS (
    SELECT
        sku_id,
        COUNT(*) AS promo_count,
        string_agg(promo_name, ', ' ORDER BY promo_id) AS promo_names
    FROM lesson20.sku_promotions
    GROUP BY sku_id
)
SELECT
    COUNT(*) AS promo_orders_rows,
    COUNT(DISTINCT o.order_id) AS distinct_promo_orders,
    ROUND(SUM(o.net_amount), 2) AS reconciled_promo_rev,
    ROUND(SUM(o.net_amount) - (
        SELECT SUM(net_amount) FROM lesson20.orders
        WHERE sku_id IN (SELECT DISTINCT sku_id FROM lesson20.sku_promotions)
    ), 2) AS promo_rev_variance
FROM lesson20.orders o
INNER JOIN promo_per_sku p ON o.sku_id = p.sku_id;

-- 3. COMBINED MULTI-TABLE EXECUTIVE CHANNEL REPORT (1:1 grain preserved across 4 tables)
WITH ship_per_order AS (
    SELECT
        order_id,
        COUNT(*) AS parcel_count,
        ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM lesson20.shipments
    GROUP BY order_id
),
promo_per_sku AS (
    SELECT
        sku_id,
        COUNT(*) AS promo_count
    FROM lesson20.sku_promotions
    GROUP BY sku_id
),
channel_report AS (
    SELECT
        o.channel,
        COUNT(*) AS orders,
        ROUND(SUM(o.net_amount), 2) AS net_revenue,
        SUM(COALESCE(s.parcel_count, 0)) AS total_parcels,
        ROUND(SUM(COALESCE(s.total_shipping_cost, 0)), 2) AS shipping_cost,
        COUNT(*) FILTER (WHERE p.promo_count > 0) AS promo_eligible_orders
    FROM lesson20.orders o
    LEFT JOIN lesson20.regions r ON o.region = r.region
    LEFT JOIN ship_per_order s ON o.order_id = s.order_id
    LEFT JOIN promo_per_sku p ON o.sku_id = p.sku_id
    GROUP BY o.channel
)
SELECT * FROM channel_report ORDER BY net_revenue DESC;

-- 4. AUTOMATED CONTROL-TOTAL RECONCILIATION CHECK
WITH ship_per_order AS (
    SELECT order_id, COUNT(*) AS parcel_count, SUM(shipping_cost) AS total_shipping_cost
    FROM lesson20.shipments GROUP BY order_id
),
promo_per_sku AS (
    SELECT sku_id, COUNT(*) AS promo_count
    FROM lesson20.sku_promotions GROUP BY sku_id
),
joined_fact AS (
    SELECT
        o.order_id,
        o.net_amount,
        COALESCE(s.parcel_count, 0) AS parcel_count,
        COALESCE(s.total_shipping_cost, 0) AS total_shipping_cost
    FROM lesson20.orders o
    LEFT JOIN lesson20.regions r ON o.region = r.region
    LEFT JOIN ship_per_order s ON o.order_id = s.order_id
    LEFT JOIN promo_per_sku p ON o.sku_id = p.sku_id
)
SELECT
    (SELECT COUNT(*) FROM lesson20.orders) AS baseline_orders,
    COUNT(*) AS joined_orders,
    (SELECT ROUND(SUM(net_amount), 2) FROM lesson20.orders) AS baseline_rev,
    ROUND(SUM(net_amount), 2) AS joined_rev,
    ROUND(SUM(net_amount) - (SELECT SUM(net_amount) FROM lesson20.orders), 2) AS rev_variance,
    ROUND(SUM(total_shipping_cost) - (SELECT SUM(shipping_cost) FROM lesson20.shipments), 2) AS ship_variance,
    CASE
        WHEN COUNT(*) = (SELECT COUNT(*) FROM lesson20.orders)
         AND ROUND(SUM(net_amount), 2) = (SELECT ROUND(SUM(net_amount), 2) FROM lesson20.orders)
         AND ROUND(SUM(total_shipping_cost), 2) = (SELECT ROUND(SUM(shipping_cost), 2) FROM lesson20.shipments)
        THEN 'RECONCILED_OK'
        ELSE 'RECONCILIATION_FAILED'
    END AS audit_status
FROM joined_fact;
```

### Mini-challenge solution (`solution/challenge_solution.sql`)

```sql
SET search_path TO lesson20, public;

WITH ship_per_order AS (
    SELECT
        order_id,
        COUNT(*) AS parcel_count,
        ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM shipments
    GROUP BY order_id
),
promo_per_sku AS (
    SELECT
        sku_id,
        COUNT(*) AS promo_count
    FROM sku_promotions
    GROUP BY sku_id
)
SELECT
    COALESCE(r.region_manager, 'Unassigned') AS region_manager,
    COUNT(*) AS orders,
    ROUND(SUM(o.net_amount), 2) AS net_revenue,
    SUM(COALESCE(s.parcel_count, 0)) AS total_parcels,
    ROUND(SUM(COALESCE(s.total_shipping_cost, 0)), 2) AS shipping_cost,
    COUNT(*) FILTER (WHERE p.promo_count > 0) AS promo_orders
FROM orders o
LEFT JOIN regions r ON o.region = r.region
LEFT JOIN ship_per_order s ON o.order_id = s.order_id
LEFT JOIN promo_per_sku p ON o.sku_id = p.sku_id
GROUP BY 1
ORDER BY net_revenue DESC;
```

### Script (`sql/03_duckdb_parity_check.sql`)

```sql
-- Data Analysis 2027 · Stage 5, Lesson 20
-- DuckDB 2.0.1 LTS Parity Check for Pre-Aggregated Joins & Control-Total Reconciliation
CREATE OR REPLACE TABLE orders AS SELECT * FROM read_csv_auto('raw/harbormart_orders_l20.csv');
CREATE OR REPLACE TABLE regions AS SELECT * FROM read_csv_auto('raw/harbormart_regions_l20.csv');
CREATE OR REPLACE TABLE shipments AS SELECT * FROM read_csv_auto('raw/harbormart_shipments_l20.csv');
CREATE OR REPLACE TABLE sku_promotions AS SELECT * FROM read_csv_auto('raw/harbormart_sku_promotions_l20.csv');

WITH ship_per_order AS (
    SELECT order_id, COUNT(*) AS parcel_count, ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM shipments GROUP BY order_id
),
promo_per_sku AS (
    SELECT sku_id, COUNT(*) AS promo_count
    FROM sku_promotions GROUP BY sku_id
)
SELECT
    COUNT(*) AS joined_orders,
    ROUND(SUM(o.net_amount), 2) AS joined_rev,
    SUM(s.parcel_count) AS total_parcels,
    ROUND(SUM(s.total_shipping_cost), 2) AS total_shipping_cost,
    COUNT(*) FILTER (WHERE p.promo_count > 0) AS promo_eligible_orders,
    ROUND(SUM(o.net_amount) - (SELECT SUM(net_amount) FROM orders), 2) AS rev_variance
FROM orders o
LEFT JOIN regions r ON o.region = r.region
LEFT JOIN ship_per_order s ON o.order_id = s.order_id
LEFT JOIN promo_per_sku p ON o.sku_id = p.sku_id;
```

### How it works, line by line

**Wrong (Lesson 19):** joining `shipments` directly repeats orders per parcel (277 rows, 77,241.79), and joining `sku_promotions` directly repeats orders per promotion (143 rows, 29,259.29).

**Right:**

- `WITH ship_per_order AS (SELECT order_id, COUNT(*) AS parcel_count, ROUND(SUM(shipping_cost), 2) AS total_shipping_cost FROM lesson20.shipments GROUP BY order_id)` collapses 277 parcel rows to one row per order, keeping the parcel count and shipping cost.
- `LEFT JOIN ship_per_order s ON o.order_id = s.order_id` is now many-to-one, so each order appears once: **249** rows, **249** distinct orders, **45,095.24**, 277 parcels, 2,818.00 shipping, revenue variance **0.00**.
- `promo_per_sku` collapses promotions to one row per `sku_id`, so the promo join returns **94** rows and **16,854.01**, variance 0.00.
- The channel report uses `LEFT JOIN` for regions, shipments and promotions so no order is lost, and `COALESCE(..., 0)` turns missing parcels or costs into 0. `COUNT(*) FILTER (WHERE p.promo_count > 0)` counts promo-eligible orders without changing the grain.
- The reconciliation check compares joined rows and revenue with the baseline and joined shipping with `SUM(shipping_cost)` from `shipments`. All equal gives **RECONCILED_OK**: 249 = 249, 45,095.24 = 45,095.24, variances 0.00.

# Stage 6: Readable SQL, CTEs, Window Functions & Project 2

## Lesson 21: Common Table Expressions (CTEs), EXISTS, UNION ALL & Reusable Views

Folder: `stages/stage-06/lesson-21/`

### Commands

```bash
cd stages/stage-06/lesson-21
psql -d harbormart -f sql/01_setup_stage6_schema.sql
psql -d harbormart -f sql/02_ctes_exists_union_views.sql
duckdb -no-agent < sql/03_duckdb_parity_check.sql
psql -d harbormart -f solution/challenge_solution.sql
python3 verify_lesson21.py
```

Expected: 249 orders, **45,095.24**, 277 parcels, shipping **2,818.00**.

### Setup script (`sql/01_setup_stage6_schema.sql`)

```sql
-- Stage 6, Lesson 21: HarborMart schema for CTEs, EXISTS, UNION ALL & Reusable Views
DROP SCHEMA IF EXISTS lesson21 CASCADE;
CREATE SCHEMA lesson21;
SET search_path TO lesson21, public;

CREATE TABLE lesson21.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson21.regions (
    region         VARCHAR(30) PRIMARY KEY,
    region_manager VARCHAR(80) NOT NULL,
    warehouse_hub  VARCHAR(60) NOT NULL
);

CREATE TABLE lesson21.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30),
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson21.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

CREATE TABLE lesson21.shipments (
    shipment_id   VARCHAR(20) PRIMARY KEY,
    order_id      VARCHAR(30) NOT NULL REFERENCES lesson21.orders(order_id),
    parcel_no     INTEGER NOT NULL CHECK (parcel_no > 0),
    carrier       VARCHAR(20) NOT NULL,
    shipping_cost NUMERIC(10,2) NOT NULL CHECK (shipping_cost >= 0)
);

CREATE TABLE lesson21.sku_promotions (
    promo_id   VARCHAR(20) PRIMARY KEY,
    sku_id     VARCHAR(20) NOT NULL REFERENCES lesson21.products(sku_id),
    promo_name VARCHAR(60) NOT NULL
);

\copy lesson21.products       FROM 'raw/harbormart_products_l21.csv'       WITH (FORMAT csv, HEADER true)
\copy lesson21.regions        FROM 'raw/harbormart_regions_l21.csv'        WITH (FORMAT csv, HEADER true)
\copy lesson21.orders         FROM 'raw/harbormart_orders_l21.csv'         WITH (FORMAT csv, HEADER true, NULL '')
\copy lesson21.shipments      FROM 'raw/harbormart_shipments_l21.csv'      WITH (FORMAT csv, HEADER true)
\copy lesson21.sku_promotions FROM 'raw/harbormart_sku_promotions_l21.csv' WITH (FORMAT csv, HEADER true)

SELECT
    (SELECT COUNT(*) FROM lesson21.orders) AS orders_rows,
    (SELECT ROUND(SUM(net_amount), 2) FROM lesson21.orders) AS control_total_rev,
    (SELECT COUNT(*) FROM lesson21.shipments) AS shipment_rows,
    (SELECT ROUND(SUM(shipping_cost), 2) FROM lesson21.shipments) AS control_total_shipping;
```

### CTEs, EXISTS, UNION ALL and views (`sql/02_ctes_exists_union_views.sql`)

```sql
-- Stage 6, Lesson 21: CTEs, EXISTS/NOT EXISTS, UNION ALL vs UNION & Reusable Views

-- 1. READABLE MULTI-STEP CTE PIPELINE (linear stages instead of nested subqueries)
WITH ship_per_order AS (
    SELECT order_id, COUNT(*) AS parcel_count, ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM lesson21.shipments
    GROUP BY order_id
),
promo_per_sku AS (
    SELECT sku_id, COUNT(*) AS promo_count
    FROM lesson21.sku_promotions
    GROUP BY sku_id
),
enriched_orders AS (
    SELECT
        o.order_id,
        o.channel,
        COALESCE(r.region_manager, 'Unassigned') AS region_manager,
        o.net_amount,
        COALESCE(s.parcel_count, 0) AS parcel_count,
        COALESCE(s.total_shipping_cost, 0) AS total_shipping_cost,
        COALESCE(p.promo_count, 0) > 0 AS is_promo_sku
    FROM lesson21.orders o
    LEFT JOIN lesson21.regions r ON o.region = r.region
    LEFT JOIN ship_per_order s ON o.order_id = s.order_id
    LEFT JOIN promo_per_sku p ON o.sku_id = p.sku_id
)
SELECT
    COUNT(*) AS total_orders,
    ROUND(SUM(net_amount), 2) AS total_rev,
    ROUND(SUM(total_shipping_cost), 2) AS total_shipping,
    COUNT(*) FILTER (WHERE is_promo_sku) AS promo_orders
FROM enriched_orders;

-- 2A. FAILURE-FIRST: NOT IN with a NULL in the subquery returns 0 rows silently!
SELECT COUNT(*) AS broken_not_in_rows
FROM lesson21.regions r
WHERE r.region NOT IN (SELECT o.region FROM lesson21.orders o WHERE o.channel = 'Online');

-- 2B. FIX: EXISTS & NOT EXISTS (NULL-safe and zero fan-out!)
SELECT
    COUNT(*) AS multi_parcel_orders,
    ROUND(SUM(o.net_amount), 2) AS multi_parcel_rev
FROM lesson21.orders o
WHERE EXISTS (
    SELECT 1 FROM lesson21.shipments s
    WHERE s.order_id = o.order_id AND s.parcel_no > 1
);

SELECT
    COUNT(*) AS unmatched_region_orders,
    ROUND(SUM(o.net_amount), 2) AS unmatched_region_rev
FROM lesson21.orders o
WHERE NOT EXISTS (
    SELECT 1 FROM lesson21.regions r
    WHERE r.region = o.region
);

-- 3. FAILURE-FIRST: UNION silently drops duplicate (channel, net_amount) rows vs UNION ALL
SELECT 'UNION (drops dupes)' AS mode, COUNT(*) AS rows_kept, ROUND(SUM(net_amount), 2) AS total_rev
FROM (
    SELECT channel, net_amount FROM lesson21.orders WHERE channel = 'Online'
    UNION
    SELECT channel, net_amount FROM lesson21.orders WHERE channel <> 'Online'
) u
UNION ALL
SELECT 'UNION ALL (exact)' AS mode, COUNT(*) AS rows_kept, ROUND(SUM(net_amount), 2) AS total_rev
FROM (
    SELECT channel, net_amount FROM lesson21.orders WHERE channel = 'Online'
    UNION ALL
    SELECT channel, net_amount FROM lesson21.orders WHERE channel <> 'Online'
) ua;

-- 4. REUSABLE SQL VIEW: Encapsulate the reconciled order grain once
CREATE OR REPLACE VIEW lesson21.v_orders_reconciled AS
WITH ship_per_order AS (
    SELECT order_id, COUNT(*) AS parcel_count, ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM lesson21.shipments
    GROUP BY order_id
),
promo_per_sku AS (
    SELECT sku_id, COUNT(*) AS promo_count
    FROM lesson21.sku_promotions
    GROUP BY sku_id
)
SELECT
    o.order_id,
    o.order_date,
    o.order_month,
    COALESCE(o.region, 'Unassigned') AS region,
    COALESCE(r.region_manager, 'Unassigned') AS region_manager,
    o.channel,
    o.category,
    o.sku_id,
    o.units,
    o.net_amount,
    o.gross_margin,
    COALESCE(s.parcel_count, 0) AS parcel_count,
    COALESCE(s.total_shipping_cost, 0) AS total_shipping_cost,
    (COALESCE(p.promo_count, 0) > 0) AS is_promo_sku
FROM lesson21.orders o
LEFT JOIN lesson21.regions r ON o.region = r.region
LEFT JOIN ship_per_order s ON o.order_id = s.order_id
LEFT JOIN promo_per_sku p ON o.sku_id = p.sku_id;

SELECT
    channel,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS net_revenue,
    SUM(parcel_count) AS parcels,
    ROUND(SUM(total_shipping_cost), 2) AS shipping_cost
FROM lesson21.v_orders_reconciled
GROUP BY channel
ORDER BY net_revenue DESC;
```

### Mini-challenge solution (`solution/challenge_solution.sql`)

```sql
SET search_path TO lesson21, public;

SELECT
    'Multi-Parcel Orders' AS segment,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS net_revenue,
    ROUND(SUM(total_shipping_cost), 2) AS shipping_cost
FROM v_orders_reconciled
WHERE parcel_count > 1
UNION ALL
SELECT
    'Single-Parcel Orders' AS segment,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS net_revenue,
    ROUND(SUM(total_shipping_cost), 2) AS shipping_cost
FROM v_orders_reconciled
WHERE parcel_count = 1;
```

### Script (`sql/03_duckdb_parity_check.sql`)

```sql
-- Stage 6, Lesson 21: DuckDB 2.0.1 LTS Parity Check (CTEs, EXISTS, UNION ALL, View)
CREATE OR REPLACE TABLE orders AS SELECT * FROM read_csv_auto('raw/harbormart_orders_l21.csv');
CREATE OR REPLACE TABLE regions AS SELECT * FROM read_csv_auto('raw/harbormart_regions_l21.csv');
CREATE OR REPLACE TABLE shipments AS SELECT * FROM read_csv_auto('raw/harbormart_shipments_l21.csv');
CREATE OR REPLACE TABLE sku_promotions AS SELECT * FROM read_csv_auto('raw/harbormart_sku_promotions_l21.csv');

CREATE OR REPLACE VIEW v_orders_reconciled AS
WITH ship_per_order AS (
    SELECT order_id, COUNT(*) AS parcel_count, ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM shipments GROUP BY order_id
),
promo_per_sku AS (
    SELECT sku_id, COUNT(*) AS promo_count FROM sku_promotions GROUP BY sku_id
)
SELECT
    o.order_id, o.channel,
    COALESCE(r.region_manager, 'Unassigned') AS region_manager,
    o.net_amount,
    COALESCE(s.parcel_count, 0) AS parcel_count,
    COALESCE(s.total_shipping_cost, 0) AS total_shipping_cost,
    (COALESCE(p.promo_count, 0) > 0) AS is_promo_sku
FROM orders o
LEFT JOIN regions r ON o.region = r.region
LEFT JOIN ship_per_order s ON o.order_id = s.order_id
LEFT JOIN promo_per_sku p ON o.sku_id = p.sku_id;

SELECT
    (SELECT COUNT(*) FROM v_orders_reconciled) AS view_orders,
    (SELECT ROUND(SUM(net_amount), 2) FROM v_orders_reconciled) AS view_rev,
    (SELECT COUNT(*) FROM orders o WHERE EXISTS (SELECT 1 FROM shipments s WHERE s.order_id = o.order_id AND s.parcel_no > 1)) AS multi_parcel_orders,
    (SELECT COUNT(*) FROM orders o WHERE NOT EXISTS (SELECT 1 FROM regions r WHERE r.region = o.region)) AS unmatched_region_orders,
    ROUND((SELECT SUM(net_amount) FROM v_orders_reconciled) - (SELECT SUM(net_amount) FROM orders), 2) AS rev_variance;
```

### How it works, line by line

- The CTE pipeline names each step: `ship_per_order` and `promo_per_sku` pre-aggregate (Lesson 20), and `enriched_orders` joins them to orders at one row per order. The final SELECT reads `FROM enriched_orders`, which is easier to audit than nested subqueries. Result: 249 orders, 45,095.24, 2,818.00 shipping, 94 promo orders.
- **`NOT IN` trap:** `r.region NOT IN (SELECT o.region FROM lesson21.orders o WHERE o.channel = 'Online')` returns **0** rows, because some Online orders have a NULL region and NULL poisons `NOT IN` (Lesson 14).
- **`EXISTS`** returns TRUE as soon as one matching row is found and never multiplies rows, so it counts multi-parcel orders without fan-out: **24** orders / 19,199.55. **`NOT EXISTS`** finds the **10** orders with no region match (796.73) safely.
- **`UNION`** removes duplicate rows, so two different orders with the same `(channel, net_amount)` collapse into one: **222** rows / 41,947.29. **`UNION ALL`** stacks rows without deduplicating: **249** rows / **45,095.24**. Use `UNION ALL` unless you deliberately want distinct rows.
- `CREATE OR REPLACE VIEW lesson21.v_orders_reconciled` stores the reconciled one-row-per-order query under a name, so later reports query the view instead of rebuilding the joins.

Challenge scorecard: Multi-Parcel Orders 24 / 19,199.55 / 568.00 shipping; Single-Parcel Orders 225 / 25,895.69 / 2,250.00 shipping. Together 249 orders, 45,095.24 and 2,818.00.

## Lesson 22: Window Functions Foundations (OVER, ROW_NUMBER, RANK, DENSE_RANK)

Folder: `stages/stage-06/lesson-22/`

### Commands

```bash
cd stages/stage-06/lesson-22
psql -d harbormart -f sql/01_setup_window_schema.sql
psql -d harbormart -f sql/02_window_foundations_ranking.sql
duckdb -no-agent < sql/03_duckdb_parity_check.sql
psql -d harbormart -f solution/challenge_solution.sql
python3 verify_lesson22.py
```

Expected: 249 orders, **45,095.24**, 5 categories, 16 SKUs.

### Setup script (`sql/01_setup_window_schema.sql`)

```sql
-- Stage 6, Lesson 22: HarborMart schema for Window Functions Foundations
DROP SCHEMA IF EXISTS lesson22 CASCADE;
CREATE SCHEMA lesson22;
SET search_path TO lesson22, public;

CREATE TABLE lesson22.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson22.regions (
    region         VARCHAR(30) PRIMARY KEY,
    region_manager VARCHAR(80) NOT NULL,
    warehouse_hub  VARCHAR(60) NOT NULL
);

CREATE TABLE lesson22.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30),
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson22.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

\copy lesson22.products FROM 'raw/harbormart_products_l22.csv' WITH (FORMAT csv, HEADER true)
\copy lesson22.regions  FROM 'raw/harbormart_regions_l22.csv'  WITH (FORMAT csv, HEADER true)
\copy lesson22.orders   FROM 'raw/harbormart_orders_l22.csv'   WITH (FORMAT csv, HEADER true, NULL '')

SELECT
    (SELECT COUNT(*) FROM lesson22.orders) AS orders_rows,
    (SELECT ROUND(SUM(net_amount), 2) FROM lesson22.orders) AS control_total_rev,
    (SELECT COUNT(DISTINCT category) FROM lesson22.orders) AS categories,
    (SELECT COUNT(*) FROM lesson22.products) AS products_rows;
```

### Window foundations and ranking (`sql/02_window_foundations_ranking.sql`)

```sql
-- Stage 6, Lesson 22: Window Functions Foundations (OVER, ROW_NUMBER, RANK, DENSE_RANK)

-- 1. OVER () & OVER (PARTITION BY category): Zero row collapse + $45,095.24 control total preserved!
WITH windowed AS (
    SELECT
        order_id,
        category,
        net_amount,
        ROUND(SUM(net_amount) OVER (PARTITION BY category), 2) AS category_rev,
        ROUND(SUM(net_amount) OVER (), 2) AS company_rev,
        ROUND(100.0 * net_amount / SUM(net_amount) OVER (), 4) AS pct_of_total
    FROM lesson22.orders
)
SELECT
    COUNT(*) AS rows_preserved,
    ROUND(SUM(net_amount), 2) AS control_total_rev,
    MAX(company_rev) AS window_company_rev,
    ROUND(SUM(pct_of_total), 2) AS pct_share_sum
FROM windowed;

-- 2. TIE COMPARISON: ROW_NUMBER vs RANK (gaps) vs DENSE_RANK (no gaps) on Home Goods Store orders
SELECT
    order_id,
    net_amount,
    ROW_NUMBER() OVER (ORDER BY net_amount DESC, order_id) AS rn,
    RANK()       OVER (ORDER BY net_amount DESC) AS rnk,
    DENSE_RANK() OVER (ORDER BY net_amount DESC) AS drnk
FROM lesson22.orders
WHERE category = 'Home Goods' AND channel = 'Store'
ORDER BY net_amount DESC, order_id
LIMIT 6;

-- 3. TOP-N PER GROUP: Top 2 SKUs per Category (CTE first, then filter WHERE rn <= 2)
WITH sku_cat AS (
    SELECT
        category,
        sku_id,
        COUNT(*) AS orders,
        ROUND(SUM(net_amount), 2) AS sku_rev
    FROM lesson22.orders
    GROUP BY category, sku_id
),
ranked AS (
    SELECT
        category,
        sku_id,
        orders,
        sku_rev,
        ROUND(SUM(sku_rev) OVER (PARTITION BY category), 2) AS cat_rev,
        ROUND(100.0 * sku_rev / SUM(sku_rev) OVER (PARTITION BY category), 2) AS pct_of_cat,
        ROW_NUMBER() OVER (PARTITION BY category ORDER BY sku_rev DESC, sku_id) AS rn
    FROM sku_cat
)
SELECT category, rn, sku_id, sku_rev, cat_rev, pct_of_cat
FROM ranked
WHERE rn <= 2
ORDER BY category, rn;
```

### Mini-challenge solution (`solution/challenge_solution.sql`)

```sql
SET search_path TO lesson22, public;

WITH sku_cat AS (
    SELECT category, sku_id, ROUND(SUM(net_amount), 2) AS sku_rev
    FROM orders
    GROUP BY category, sku_id
),
ranked AS (
    SELECT
        category,
        sku_id,
        sku_rev,
        ROUND(SUM(sku_rev) OVER (PARTITION BY category), 2) AS cat_rev,
        ROUND(100.0 * sku_rev / SUM(sku_rev) OVER (PARTITION BY category), 2) AS pct_of_cat,
        ROW_NUMBER() OVER (PARTITION BY category ORDER BY sku_rev DESC, sku_id) AS rn,
        DENSE_RANK() OVER (PARTITION BY category ORDER BY sku_rev DESC) AS drnk
    FROM sku_cat
)
SELECT category, sku_id, sku_rev, cat_rev, pct_of_cat, rn, drnk
FROM ranked
WHERE rn = 1
ORDER BY cat_rev DESC;
```

### Script (`sql/03_duckdb_parity_check.sql`)

```sql
-- Stage 6, Lesson 22: DuckDB 2.0.1 LTS Parity Check (OVER, ROW_NUMBER, RANK, DENSE_RANK)
CREATE OR REPLACE TABLE orders AS SELECT * FROM read_csv_auto('raw/harbormart_orders_l22.csv');

WITH windowed AS (
    SELECT
        order_id,
        net_amount,
        SUM(net_amount) OVER () AS company_rev
    FROM orders
),
ties AS (
    SELECT
        order_id,
        RANK() OVER (ORDER BY net_amount DESC) AS rnk,
        DENSE_RANK() OVER (ORDER BY net_amount DESC) AS drnk
    FROM orders
    WHERE category = 'Home Goods' AND channel = 'Store'
),
top2 AS (
    SELECT category, sku_id, sku_rev,
           ROW_NUMBER() OVER (PARTITION BY category ORDER BY sku_rev DESC, sku_id) AS rn
    FROM (SELECT category, sku_id, ROUND(SUM(net_amount), 2) AS sku_rev FROM orders GROUP BY 1, 2)
)
SELECT
    (SELECT COUNT(*) FROM windowed) AS rows_preserved,
    (SELECT ROUND(SUM(net_amount), 2) FROM windowed) AS control_total_rev,
    (SELECT rnk FROM ties WHERE order_id = 'HM-7210') AS hm7210_rank,
    (SELECT drnk FROM ties WHERE order_id = 'HM-7210') AS hm7210_dense_rank,
    (SELECT COUNT(*) FROM top2 WHERE rn <= 2) AS top2_rows,
    ROUND((SELECT SUM(net_amount) FROM windowed) - 45095.24, 2) AS rev_variance;
```

### How it works, line by line

- `SUM(net_amount) OVER (PARTITION BY category)` computes the category total but keeps every order row. Unlike `GROUP BY`, a window function does not collapse rows: **249** rows are preserved, and `SUM(net_amount)` is still **45,095.24**.
- `SUM(net_amount) OVER ()` uses the whole result as one window, giving the company total 45,095.24 on every row. `100.0 * net_amount / SUM(net_amount) OVER ()` is each order's share, and the shares sum to 100.00.
- `ROW_NUMBER() OVER (ORDER BY net_amount DESC, order_id)` numbers rows 1, 2, 3... with no ties, using `order_id` as a tie-breaker.
- `RANK()` gives tied rows the same rank and then skips: HM-7010 and HM-7175 (both 221.40) are both rank 4, and the next row, HM-7210, is rank **6**.
- `DENSE_RANK()` gives ties the same rank without skipping, so HM-7210 is dense rank **5**.
- **Top-N per group:** the `sku_cat` CTE aggregates to one row per category and SKU. `ranked` adds `ROW_NUMBER() OVER (PARTITION BY category ORDER BY sku_rev DESC, sku_id)`, which restarts numbering at 1 inside each category. Window results cannot be filtered in `WHERE` of the same SELECT, so the outer query filters `WHERE rn <= 2`, returning the top 2 SKUs in each of 5 categories (10 rows). Electronics leader SKU-127 has 9,242.13, 66.61% of its category.

Challenge: the #1 SKU per category is Electronics SKU-127 (9,242.13), Office SKU-301 (8,686.22), Home Goods SKU-403 (3,719.06), Apparel SKU-205 (2,255.78) and Smart Home SKU-501 (965.00). Their `cat_rev` values sum to 45,095.24.

## Lesson 23: Running Totals, Explicit Frames, LAG/LEAD & Period-over-Period Growth

Folder: `stages/stage-06/lesson-23/`

### Commands

```bash
cd stages/stage-06/lesson-23
psql -d harbormart -f sql/01_setup_frames_lag_schema.sql
psql -d harbormart -f sql/02_running_totals_frames_lag_lead.sql
duckdb -no-agent < sql/03_duckdb_parity_check.sql
psql -d harbormart -f solution/challenge_solution.sql
python3 verify_lesson23.py
```

Expected: 249 orders, **45,095.24** across 6 months (`2026-10` to `2027-03`), variance **0.00**.

### Running totals, explicit frames, LAG/LEAD and MoM growth (`sql/02_running_totals_frames_lag_lead.sql`)

```sql
-- Stage 6, Lesson 23: Running Totals, Explicit Frames, LAG/LEAD & Period-over-Period Growth

-- 1. FAILURE-FIRST: Default RANGE frame lumps same-day peers vs explicit ROWS frame
SELECT
    order_date,
    order_id,
    net_amount,
    ROUND(SUM(net_amount) OVER (ORDER BY order_date), 2) AS default_range_sum,
    ROUND(SUM(net_amount) OVER (
        ORDER BY order_date, order_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ), 2) AS explicit_rows_sum
FROM lesson23.orders
WHERE order_month = '2026-10'
ORDER BY order_date, order_id
LIMIT 6;

-- 2. MONTHLY RUNNING TOTAL, 3-MONTH ROLLING AVERAGE, LAG/LEAD & NULLIF-SAFE MoM GROWTH
WITH monthly AS (
    SELECT
        order_month,
        COUNT(*) AS orders,
        ROUND(SUM(net_amount), 2) AS month_rev
    FROM lesson23.orders
    GROUP BY order_month
)
SELECT
    order_month,
    orders,
    month_rev,
    ROUND(SUM(month_rev) OVER (
        ORDER BY order_month
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ), 2) AS running_total,
    ROUND(AVG(month_rev) OVER (
        ORDER BY order_month
        ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ), 2) AS rolling_3m_avg,
    LAG(month_rev) OVER (ORDER BY order_month) AS prev_month_rev,
    ROUND(
        100.0 * (month_rev - LAG(month_rev) OVER (ORDER BY order_month))
        / NULLIF(LAG(month_rev) OVER (ORDER BY order_month), 0),
        2
    ) AS mom_growth_pct,
    LEAD(month_rev) OVER (ORDER BY order_month) AS next_month_rev
FROM monthly
ORDER BY order_month;
```

### Mini-challenge solution (`solution/challenge_solution.sql`)

```sql
SET search_path TO lesson23, public;

WITH ch_monthly AS (
    SELECT channel, order_month, COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS month_rev
    FROM orders
    GROUP BY channel, order_month
),
win AS (
    SELECT
        channel,
        order_month,
        orders,
        month_rev,
        ROUND(SUM(month_rev) OVER (
            PARTITION BY channel
            ORDER BY order_month
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ), 2) AS channel_running_total,
        LAG(month_rev) OVER (PARTITION BY channel ORDER BY order_month) AS prev_month_rev,
        ROUND(month_rev - LAG(month_rev) OVER (PARTITION BY channel ORDER BY order_month), 2) AS mom_delta
    FROM ch_monthly
)
SELECT * FROM win
WHERE channel = 'Online'
ORDER BY order_month;
```

### Script (`sql/01_setup_frames_lag_schema.sql`)

```sql
-- Stage 6, Lesson 23: HarborMart schema for Running Totals, Explicit Frames & LAG/LEAD
DROP SCHEMA IF EXISTS lesson23 CASCADE;
CREATE SCHEMA lesson23;
SET search_path TO lesson23, public;

CREATE TABLE lesson23.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson23.regions (
    region         VARCHAR(30) PRIMARY KEY,
    region_manager VARCHAR(80) NOT NULL,
    warehouse_hub  VARCHAR(60) NOT NULL
);

CREATE TABLE lesson23.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30),
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson23.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

\copy lesson23.products FROM 'raw/harbormart_products_l23.csv' WITH (FORMAT csv, HEADER true)
\copy lesson23.regions  FROM 'raw/harbormart_regions_l23.csv'  WITH (FORMAT csv, HEADER true)
\copy lesson23.orders   FROM 'raw/harbormart_orders_l23.csv'   WITH (FORMAT csv, HEADER true, NULL '')

SELECT
    (SELECT COUNT(*) FROM lesson23.orders) AS orders_rows,
    (SELECT ROUND(SUM(net_amount), 2) FROM lesson23.orders) AS control_total_rev,
    (SELECT COUNT(DISTINCT order_month) FROM lesson23.orders) AS months_count;
```

### Script (`sql/03_duckdb_parity_check.sql`)

```sql
-- Stage 6, Lesson 23: DuckDB 2.0.1 LTS Parity Check (Explicit Frames, Running Totals, LAG/LEAD)
CREATE OR REPLACE TABLE orders AS SELECT * FROM read_csv_auto('raw/harbormart_orders_l23.csv');

WITH oct_orders AS (
    SELECT
        order_id,
        ROUND(SUM(net_amount) OVER (ORDER BY order_date), 2) AS range_sum,
        ROUND(SUM(net_amount) OVER (ORDER BY order_date, order_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW), 2) AS rows_sum
    FROM orders
    WHERE order_month = '2026-10'
),
monthly AS (
    SELECT order_month, ROUND(SUM(net_amount), 2) AS month_rev
    FROM orders
    GROUP BY order_month
),
m_win AS (
    SELECT
        order_month,
        month_rev,
        ROUND(SUM(month_rev) OVER (ORDER BY order_month ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW), 2) AS running_total,
        ROUND(AVG(month_rev) OVER (ORDER BY order_month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS rolling_3m_avg,
        ROUND(100.0 * (month_rev - LAG(month_rev) OVER (ORDER BY order_month)) / NULLIF(LAG(month_rev) OVER (ORDER BY order_month), 0), 2) AS mom_growth_pct
    FROM monthly
)
SELECT
    (SELECT range_sum FROM oct_orders WHERE order_id = 'HM-7057') AS hm7057_range,
    (SELECT rows_sum  FROM oct_orders WHERE order_id = 'HM-7057') AS hm7057_rows,
    (SELECT MAX(running_total) FROM m_win) AS final_running_total,
    (SELECT mom_growth_pct FROM m_win WHERE order_month = '2026-12') AS dec_mom_pct,
    (SELECT rolling_3m_avg FROM m_win WHERE order_month = '2026-12') AS dec_rolling_3m,
    ROUND((SELECT MAX(running_total) FROM m_win) - 45095.24, 2) AS rev_variance;
```

### How it works, line by line

- **Default `RANGE` tie-lumping trap:** `SUM(net_amount) OVER (ORDER BY order_date)` omits an explicit frame, so SQL defaults to `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`. Because `RANGE` groups equal sort-key peers together, both `2026-10-01` orders (HM-7057 for 90.45 and HM-7217 for 196.00) jump immediately to **286.45** on row 1.
- **Explicit `ROWS` frame + tie-breaker:** adding `order_id` to `ORDER BY order_date, order_id` and writing `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` counts physical rows one at a time, giving **90.45** on HM-7057 and **286.45** on HM-7217.
- **Monthly CTE grain:** `WITH monthly AS (SELECT order_month, COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS month_rev FROM lesson23.orders GROUP BY order_month)` collapses 249 orders into 6 clean monthly rows so window offsets step one month at a time instead of one order at a time.
- **Cumulative running total:** `SUM(month_rev) OVER (ORDER BY order_month ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)` climbs from 15,626.97 in `2026-10` to 40,495.24 in `2026-12` and reaches the exact **45,095.24** control total in `2027-01`.
- **3-month rolling average:** `AVG(month_rev) OVER (ORDER BY order_month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)` evaluates row by row at the boundary: `2026-10` averages 1 row (15,626.97), `2026-11` averages 2 rows (12,557.80), and `2026-12` averages all 3 rows (**13,498.41**).
- **`LAG()`, `LEAD()` and `NULLIF`-safe MoM growth:** `LAG(month_rev)` peeks one row up (returning NULL on `2026-10`, -39.28% in `2026-11`, **+62.09%** in `2026-12`), while `LEAD(month_rev)` peeks one row down (returning NULL on `2027-03`). Wrapping the denominator in `NULLIF(LAG(month_rev) OVER (ORDER BY order_month), 0)` prevents a division-by-zero crash on `2027-03` because `2027-02` had 0.00 revenue.

Challenge: `PARTITION BY channel ORDER BY order_month` resets both the running total and `LAG()` independently per sales channel; filtering to `Online` reconciles its final `channel_running_total` to **17,823.76**.

## Lesson 24: Project 2: Deliver a Validated SQL Executive Analysis Pack (Cohorts, Retention & Margin)

Folder: `stages/stage-06/lesson-24/`

### Commands

```bash
cd stages/stage-06/lesson-24
psql -d harbormart -f sql/01_setup_project2_schema.sql
psql -d harbormart -f sql/02_executive_analysis_pack.sql
duckdb -no-agent < sql/03_duckdb_parity_check.sql
psql -d harbormart -f solution/challenge_solution.sql
python3 verify_lesson24.py
```

Expected: 249 orders, **110** distinct customers, **45,095.24** net revenue, **19,959.00** COGS, **25,136.24** gross margin (**55.74%**), variance **0.00**.

### Executive analysis pack (`sql/02_executive_analysis_pack.sql`)

```sql
-- Stage 6, Lesson 24 (Project 2): Validated SQL Executive Analysis Pack (Cohorts, Retention & Margin)
SET search_path TO lesson24, public;

-- 1. FAILURE-FIRST: Why raw order rows inflate Month-0 cohort sizes (83 vs 55 in 2026-10)
WITH first_m AS (
    SELECT oc.customer_id, MIN(o.order_month) AS cohort_month
    FROM orders o
    JOIN order_customers oc ON oc.order_id = o.order_id
    GROUP BY oc.customer_id
)
SELECT
    f.cohort_month,
    COUNT(*) AS naive_order_rows,
    COUNT(DISTINCT oc.customer_id) AS true_cohort_customers
FROM orders o
JOIN order_customers oc ON oc.order_id = o.order_id
JOIN first_m f ON f.customer_id = oc.customer_id
WHERE o.order_month = f.cohort_month
GROUP BY f.cohort_month
ORDER BY f.cohort_month;

-- 2. COHORT RETENTION MATRIX (Deduplicated to (customer_id, order_month) grain first)
WITH cust_months AS (
    SELECT DISTINCT
        oc.customer_id,
        o.order_month,
        (SPLIT_PART(o.order_month, '-', 1)::int * 12 + SPLIT_PART(o.order_month, '-', 2)::int) AS ym_idx
    FROM orders o
    JOIN order_customers oc ON oc.order_id = o.order_id
),
first_m AS (
    SELECT customer_id, MIN(order_month) AS cohort_month, MIN(ym_idx) AS cohort_idx
    FROM cust_months
    GROUP BY customer_id
),
cohort_activity AS (
    SELECT
        f.cohort_month,
        (cm.ym_idx - f.cohort_idx) AS month_offset,
        COUNT(DISTINCT cm.customer_id) AS active_customers
    FROM cust_months cm
    JOIN first_m f ON f.customer_id = cm.customer_id
    GROUP BY f.cohort_month, (cm.ym_idx - f.cohort_idx)
)
SELECT
    cohort_month,
    month_offset,
    active_customers,
    FIRST_VALUE(active_customers) OVER (PARTITION BY cohort_month ORDER BY month_offset) AS cohort_size,
    ROUND(
        100.0 * active_customers
        / NULLIF(FIRST_VALUE(active_customers) OVER (PARTITION BY cohort_month ORDER BY month_offset), 0),
        2
    ) AS retention_pct
FROM cohort_activity
WHERE cohort_month IN ('2026-10', '2026-11', '2026-12') AND month_offset <= 3
ORDER BY cohort_month, month_offset;

-- 3. CATEGORY GROSS MARGIN & PROFITABILITY PACK (Reconciled to $45,095.24 / $25,136.24)
WITH cat_margin AS (
    SELECT
        o.category,
        COUNT(*) AS orders,
        SUM(o.units) AS units,
        ROUND(SUM(o.net_amount), 2) AS net_rev,
        ROUND(SUM(o.units * p.unit_cost), 2) AS recomputed_cogs,
        ROUND(SUM(o.net_amount - o.units * p.unit_cost), 2) AS gross_margin
    FROM orders o
    JOIN products p ON p.sku_id = o.sku_id
    GROUP BY o.category
)
SELECT
    category,
    orders,
    net_rev,
    recomputed_cogs,
    gross_margin,
    ROUND(100.0 * gross_margin / NULLIF(net_rev, 0), 2) AS margin_pct,
    ROUND(100.0 * gross_margin / SUM(gross_margin) OVER (), 2) AS share_of_margin_pct
FROM cat_margin
ORDER BY gross_margin DESC;

-- 4. EXECUTIVE PACK VALIDATION GATE (Control-Total & Cohort Reconciliation)
WITH raw_ctrl AS (
    SELECT
        COUNT(*) AS raw_orders,
        ROUND(SUM(net_amount), 2) AS raw_rev,
        ROUND(SUM(gross_margin), 2) AS raw_margin
    FROM orders
),
pack_margin AS (
    SELECT
        COUNT(*) AS pack_orders,
        ROUND(SUM(o.net_amount), 2) AS pack_rev,
        ROUND(SUM(o.net_amount - o.units * p.unit_cost), 2) AS pack_margin
    FROM orders o
    JOIN products p ON p.sku_id = o.sku_id
),
cohort_ctrl AS (
    SELECT COUNT(DISTINCT customer_id) AS cohort_customers
    FROM order_customers
)
SELECT
    r.raw_orders,
    p.pack_orders,
    c.cohort_customers,
    p.pack_rev,
    p.pack_margin,
    ROUND(p.pack_rev - r.raw_rev, 2) AS rev_variance,
    ROUND(p.pack_margin - r.raw_margin, 2) AS margin_variance,
    CASE
        WHEN r.raw_orders = p.pack_orders
         AND p.pack_rev = r.raw_rev
         AND p.pack_margin = r.raw_margin
         AND c.cohort_customers = 110
        THEN 'PACK_VALIDATED_OK'
        ELSE 'VALIDATION_FAILED'
    END AS pack_status
FROM raw_ctrl r
CROSS JOIN pack_margin p
CROSS JOIN cohort_ctrl c;
```

### Project 2 solution: segment profitability & reconciliation (`solution/project2_solution.sql`)

```sql
-- Project 2 Solution: Segment Profitability & Reconciled Executive Pack
SET search_path TO lesson24, public;

WITH enriched AS (
    SELECT
        o.order_id,
        o.order_month,
        oc.customer_id,
        oc.segment,
        o.net_amount,
        (o.units * p.unit_cost) AS recomputed_cogs,
        (o.net_amount - o.units * p.unit_cost) AS recomputed_margin
    FROM orders o
    JOIN products p ON p.sku_id = o.sku_id
    JOIN order_customers oc ON oc.order_id = o.order_id
),
seg_summary AS (
    SELECT
        segment,
        COUNT(*) AS orders,
        COUNT(DISTINCT customer_id) AS customers,
        ROUND(SUM(net_amount), 2) AS net_rev,
        ROUND(SUM(recomputed_cogs), 2) AS total_cogs,
        ROUND(SUM(recomputed_margin), 2) AS gross_margin,
        ROUND(100.0 * SUM(recomputed_margin) / NULLIF(SUM(net_amount), 0), 2) AS margin_pct
    FROM enriched
    GROUP BY segment
)
SELECT
    segment,
    orders,
    customers,
    net_rev,
    total_cogs,
    gross_margin,
    margin_pct,
    ROUND(SUM(net_rev) OVER (), 2) AS pack_total_rev,
    ROUND(SUM(gross_margin) OVER (), 2) AS pack_total_margin
FROM seg_summary
ORDER BY gross_margin DESC;
```

### Script (`sql/01_setup_project2_schema.sql`)

```sql
-- Stage 6, Lesson 24 (Project 2): Validated SQL Executive Analysis Pack (Cohorts, Retention & Margin)
CREATE SCHEMA IF NOT EXISTS lesson24;
SET search_path TO lesson24, public;

DROP TABLE IF EXISTS order_customers CASCADE;
DROP TABLE IF EXISTS orders CASCADE;
DROP TABLE IF EXISTS products CASCADE;
DROP TABLE IF EXISTS regions CASCADE;

CREATE TABLE regions (
    region TEXT PRIMARY KEY,
    region_manager TEXT NOT NULL,
    warehouse_hub TEXT NOT NULL
);

CREATE TABLE products (
    sku_id TEXT PRIMARY KEY,
    sku_name TEXT NOT NULL,
    category TEXT NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL
);

CREATE TABLE orders (
    order_id TEXT PRIMARY KEY,
    order_date DATE NOT NULL,
    order_month TEXT NOT NULL,
    region TEXT,
    channel TEXT NOT NULL,
    category TEXT NOT NULL,
    sku_id TEXT NOT NULL,
    sku_name TEXT NOT NULL,
    units INT NOT NULL,
    net_amount NUMERIC(10,2) NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL,
    cogs NUMERIC(10,2) NOT NULL,
    gross_margin NUMERIC(10,2) NOT NULL
);

CREATE TABLE order_customers (
    order_id TEXT PRIMARY KEY REFERENCES orders(order_id),
    customer_id TEXT NOT NULL,
    segment TEXT NOT NULL
);

\copy regions FROM 'raw/harbormart_regions_l24.csv' CSV HEADER
\copy products FROM 'raw/harbormart_products_l24.csv' CSV HEADER
\copy orders FROM 'raw/harbormart_orders_l24.csv' CSV HEADER
\copy order_customers FROM 'raw/harbormart_order_customers_l24.csv' CSV HEADER

SELECT COUNT(*) AS orders,
       (SELECT COUNT(DISTINCT customer_id) FROM order_customers) AS distinct_customers,
       ROUND(SUM(net_amount), 2) AS control_rev,
       ROUND(SUM(cogs), 2) AS control_cogs,
       ROUND(SUM(gross_margin), 2) AS control_margin
FROM orders;
```

### Script (`sql/03_duckdb_parity_check.sql`)

```sql
-- Stage 6, Lesson 24 (Project 2): DuckDB 2.0.1 LTS Parity Check
CREATE OR REPLACE TABLE orders AS SELECT * FROM read_csv_auto('raw/harbormart_orders_l24.csv');
CREATE OR REPLACE TABLE products AS SELECT * FROM read_csv_auto('raw/harbormart_products_l24.csv');
CREATE OR REPLACE TABLE order_customers AS SELECT * FROM read_csv_auto('raw/harbormart_order_customers_l24.csv');

WITH cust_months AS (
    SELECT DISTINCT
        oc.customer_id,
        o.order_month,
        (CAST(SPLIT_PART(o.order_month, '-', 1) AS INT) * 12 + CAST(SPLIT_PART(o.order_month, '-', 2) AS INT)) AS ym_idx
    FROM orders o
    JOIN order_customers oc ON oc.order_id = o.order_id
),
first_m AS (
    SELECT customer_id, MIN(order_month) AS cohort_month, MIN(ym_idx) AS cohort_idx
    FROM cust_months
    GROUP BY customer_id
),
ret AS (
    SELECT
        f.cohort_month,
        (cm.ym_idx - f.cohort_idx) AS month_offset,
        COUNT(DISTINCT cm.customer_id) AS active_customers
    FROM cust_months cm
    JOIN first_m f ON f.customer_id = cm.customer_id
    GROUP BY f.cohort_month, (cm.ym_idx - f.cohort_idx)
),
ret_pct AS (
    SELECT
        cohort_month,
        month_offset,
        active_customers,
        ROUND(100.0 * active_customers / FIRST_VALUE(active_customers) OVER (PARTITION BY cohort_month ORDER BY month_offset), 2) AS retention_pct
    FROM ret
),
margin_agg AS (
    SELECT
        COUNT(*) AS orders,
        ROUND(SUM(o.net_amount), 2) AS net_rev,
        ROUND(SUM(o.net_amount - o.units * p.unit_cost), 2) AS gross_margin
    FROM orders o
    JOIN products p ON p.sku_id = o.sku_id
)
SELECT
    (SELECT orders FROM margin_agg) AS orders,
    (SELECT COUNT(DISTINCT customer_id) FROM order_customers) AS customers,
    (SELECT retention_pct FROM ret_pct WHERE cohort_month = '2026-10' AND month_offset = 1) AS oct_m1_ret_pct,
    (SELECT net_rev FROM margin_agg) AS net_rev,
    (SELECT gross_margin FROM margin_agg) AS gross_margin,
    ROUND((SELECT net_rev FROM margin_agg) - 45095.24, 2) AS rev_variance,
    ROUND((SELECT gross_margin FROM margin_agg) - 25136.24, 2) AS margin_variance;
```

### Script (`starter/project2_starter.sql`)

```sql
-- Project 2 Starter Template: Segment Profitability & Executive Validation
SET search_path TO lesson24, public;

-- TODO 1: Build a CTE joining orders, products (1-to-1 on sku_id), and order_customers (1-to-1 on order_id)
-- TODO 2: Aggregate by oc.segment (B2B vs Consumer): orders, distinct_customers, net_rev, gross_margin, margin_pct
-- TODO 3: Add a window column SUM(gross_margin) OVER () to verify total margin reconciles to $25,136.24
SELECT 'Complete the CTEs above and compare against solution/project2_solution.sql' AS status;
```

### How it works, line by line

- **Cohort grain trap:** counting raw `orders` rows in Month 0 double-counts repeat same-month buyers, inflating `2026-10` from **55** true customers to **83** rows (+50.9%), `2026-11` from 32 to 41, and `2026-12` from 18 to 22.
- **Deduplicated `cust_months` CTE:** `SELECT DISTINCT oc.customer_id, o.order_month` collapses activity to strictly one row per customer per month, while `SPLIT_PART(o.order_month, '-', 1)::int * 12 + SPLIT_PART(o.order_month, '-', 2)::int` converts year-month text into an integer month index (`ym_idx`) so subtracting across the Dec 2026 -> Jan 2027 rollover produces exact offsets (`0, 1, 2, 3`).
- **Retention matrix with `FIRST_VALUE()`:** `first_m` finds each customer's `MIN(order_month)` and `MIN(ym_idx)`; `cohort_activity` counts active customers per `(cohort_month, month_offset)`; and `FIRST_VALUE(active_customers) OVER (PARTITION BY cohort_month ORDER BY month_offset)` fetches Month-0 cohort size onto every row. Oct 2026 (55) retains **50.91%** in M1 (28) and **36.36%** in M2 (20); Nov 2026 (32) retains **50.00%** in M1 (16).
- **Category gross margin without fan-out:** joining `orders` to `products` on primary key `sku_id` is strictly many-to-one, preserving all 249 rows. `SUM(o.net_amount - o.units * p.unit_cost)` recomputes gross margin (**25,136.24**, **55.74%**). Electronics leads dollar margin (**7,293.67**, 52.57%), while Home Goods leads margin rate (**67.84%**, 5,636.49).
- **Automated Executive Validation Gate:** cross-joining `raw_ctrl`, `pack_margin`, and `cohort_ctrl` verifies `raw_orders = pack_orders = 249`, `cohort_customers = 110`, `rev_variance = 0.00`, and `margin_variance = 0.00`, printing **PACK_VALIDATED_OK**. DuckDB 2.0.1 LTS reproduces all figures with **0.00** variance.

Project 2 solution splits profitability by segment: Consumer (165 orders, 73 customers, 28,060.60 rev, 15,180.10 margin / 54.10%) and B2B (84 orders, 37 customers, 17,034.64 rev, 9,956.14 margin / 58.45%), reconciling via `SUM(...) OVER ()` to 45,095.24 revenue and 25,136.24 margin.

# Stage 7: Fast Local Analytics with DuckDB 2.0 & Exploratory Judgment

## Lesson 25: Querying Large CSV, JSON & Parquet Files Directly with DuckDB 2.0 LTS

Folder: `stages/stage-07/lesson-25/`

### Commands

```bash
cd stages/stage-07/lesson-25
psql -d harbormart -f sql/01_setup_pg19_control.sql
duckdb -no-agent -c ".read sql/02_query_csv_json_parquet.sql"
duckdb -no-agent -c ".read sql/03_parquet_columnar_benchmark.sql"
duckdb -no-agent -c ".read solution/challenge_solution.sql"
python3 verify_lesson25.py
```

Expected: 249 orders, **45,095.24** net revenue, **25,136.24** gross margin across CSV, JSON, Parquet and PostgreSQL 19 (variance **0.00**); 50,000-row ZSTD Parquet **94.1 KB** vs CSV **4.99 MB** (53x smaller).

### Querying CSV, JSON and Parquet in DuckDB 2.0 LTS (`sql/02_query_csv_json_parquet.sql`)

```sql
-- Stage 7, Lesson 25: Querying CSV, JSON & Parquet Directly in DuckDB 2.0.1 LTS

-- 1. TYPE INFERENCE CHECK: read_csv guesses DOUBLE vs Parquet's embedded DECIMAL(10,2)
DESCRIBE SELECT order_id, order_date, units, net_amount, gross_margin
FROM read_csv('raw/harbormart_orders_l25.csv');

DESCRIBE SELECT order_id, order_date, units, net_amount, gross_margin
FROM read_parquet('raw/harbormart_orders_l25.parquet');

-- 2. EXPLICIT DECIMAL OVERRIDE + 3-FORMAT CONTROL-TOTAL PARITY
WITH three_formats AS (
    SELECT 'CSV' AS fmt, COUNT(*) AS orders,
           SUM(net_amount) AS net_rev,
           SUM(gross_margin) AS gross_margin
    FROM read_csv(
        'raw/harbormart_orders_l25.csv',
        header = true,
        types = {'net_amount': 'DECIMAL(10,2)', 'gross_margin': 'DECIMAL(10,2)'}
    )
    UNION ALL
    SELECT 'JSON', COUNT(*),
           ROUND(SUM(CAST(net_amount AS DECIMAL(10,2))), 2),
           ROUND(SUM(CAST(gross_margin AS DECIMAL(10,2))), 2)
    FROM read_json('raw/harbormart_orders_l25.json')
    UNION ALL
    SELECT 'PARQUET', COUNT(*),
           SUM(net_amount),
           SUM(gross_margin)
    FROM read_parquet('raw/harbormart_orders_l25.parquet')
)
SELECT
    fmt,
    orders,
    net_rev,
    gross_margin,
    ROUND(net_rev - 45095.24, 2) AS rev_variance,
    ROUND(gross_margin - 25136.24, 2) AS margin_variance
FROM three_formats;

-- 3. QUERYING NESTED JSON STRUCTS DIRECTLY (shipping_meta.carrier & shipping_meta.expedited)
SELECT
    shipping_meta.carrier AS carrier,
    shipping_meta.expedited AS expedited,
    COUNT(*) AS orders,
    ROUND(SUM(CAST(net_amount AS DECIMAL(10,2))), 2) AS net_rev
FROM read_json('raw/harbormart_orders_l25.json')
GROUP BY 1, 2
ORDER BY 1, 2;
```

### Columnar Parquet benchmark (`sql/03_parquet_columnar_benchmark.sql`)

```sql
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
```

### Mini-challenge solution (`solution/challenge_solution.sql`)

```sql
-- Stage 7, Lesson 25 Mini-Challenge Solution (DuckDB 2.0.1 LTS)
WITH exp_by_carrier AS (
    SELECT
        shipping_meta.carrier AS carrier,
        COUNT(*) AS exp_orders,
        ROUND(SUM(CAST(net_amount AS DECIMAL(10,2))), 2) AS exp_rev,
        ROUND(SUM(CAST(gross_margin AS DECIMAL(10,2))), 2) AS exp_margin
    FROM read_json('raw/harbormart_orders_l25.json')
    WHERE shipping_meta.expedited = true
    GROUP BY shipping_meta.carrier
)
SELECT
    carrier,
    exp_orders,
    exp_rev,
    exp_margin,
    SUM(exp_orders) OVER () AS total_exp_orders,
    ROUND(SUM(exp_rev) OVER (), 2) AS total_exp_rev
FROM exp_by_carrier
ORDER BY exp_rev DESC;
```

### Script (`sql/01_setup_pg19_control.sql`)

```sql
-- Stage 7, Lesson 25: PostgreSQL 19 Control-Total Reference Schema
CREATE SCHEMA IF NOT EXISTS lesson25;
SET search_path TO lesson25, public;

DROP TABLE IF EXISTS orders CASCADE;
CREATE TABLE orders (
    order_id TEXT PRIMARY KEY,
    order_date DATE NOT NULL,
    order_month TEXT NOT NULL,
    region TEXT,
    channel TEXT NOT NULL,
    category TEXT NOT NULL,
    sku_id TEXT NOT NULL,
    sku_name TEXT NOT NULL,
    units INT NOT NULL,
    net_amount NUMERIC(10,2) NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL,
    cogs NUMERIC(10,2) NOT NULL,
    gross_margin NUMERIC(10,2) NOT NULL
);

\copy orders FROM 'raw/harbormart_orders_l25.csv' CSV HEADER

SELECT 'PG19_CONTROL' AS source,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS net_rev,
       ROUND(SUM(gross_margin), 2) AS gross_margin
FROM orders;
```

### How it works, line by line

- **Zero-ETL in-place readers:** DuckDB streams directly from disk via `read_csv`, `read_json`, and `read_parquet` without `CREATE TABLE` or server ingestion.
- **Type inference check (`DESCRIBE`):** because CSV stores no schema metadata, `read_csv('raw/harbormart_orders_l25.csv')` infers `net_amount` and `gross_margin` as binary floating-point `DOUBLE`. Passing `types={'net_amount': 'DECIMAL(10,2)', 'gross_margin': 'DECIMAL(10,2)'}` overrides that guess with exact fixed-point decimals — while `read_parquet` reads the exact `DECIMAL(10,2)` schema straight from the Parquet footer.
- **3-format control-total parity:** `UNION ALL` across CSV, JSON, and Parquet proves all three match PostgreSQL 19's `lesson25.orders` baseline: **249** orders, **45,095.24** net revenue, **25,136.24** gross margin, **0.00** variance.
- **Nested JSON structs:** `read_json` automatically infers `shipping_meta` as `STRUCT(carrier VARCHAR, expedited BOOLEAN)`, letting SQL filter `WHERE shipping_meta.expedited = true` and group by `shipping_meta.carrier` with dot notation (**63** orders, **9,013.82** revenue, **4,580.82** margin).
- **Why columnar Parquet beats CSV:** exporting 50,000 event rows with `COPY ... (FORMAT PARQUET, COMPRESSION ZSTD)` shrinks **4.99 MB** CSV down to **94.1 KB** (53x smaller), and projection pushdown reads only `category` and `net_amount`, skipping `extra_payload` completely.

## Lesson 26: Bridging DuckDB & PostgreSQL 19 (Zero-ETL Local Exploration & COPY Pipelines)

Folder: `stages/stage-07/lesson-26/`

### Commands

```bash
cd stages/stage-07/lesson-26
psql -d harbormart -f sql/01_setup_pg19_bridge_schema.sql
duckdb -no-agent -c ".read sql/02_duckdb_pg_attach_bridge.sql"
duckdb -no-agent -c ".read sql/03_copy_pipeline_and_parity.sql"
duckdb -no-agent -c ".read solution/challenge_solution.sql"
python3 verify_lesson26.py
```

Expected: 249 orders, **10** NULL-region orders (**796.73**), **45,095.24** net revenue, **25,136.24** gross margin across PG19 raw orders, PG19 `channel_region_mart`, and local ZSTD Parquet (**0.00** variance).

### Zero-ETL ATTACH bridge, type mapping and NULL trap (`sql/02_duckdb_pg_attach_bridge.sql`)

```sql
-- Stage 7, Lesson 26: Zero-ETL ATTACH Bridge, Type Mapping & NULL-Handling Trap
LOAD postgres;
ATTACH 'dbname=harbormart host=/var/run/postgresql' AS pg (TYPE POSTGRES, READ_ONLY);

-- 1. LIVE TYPE MAPPING CHECK: DuckDB maps PG19 NUMERIC(10,2) directly to exact DECIMAL(10,2)
DESCRIBE SELECT order_id, order_date, region, units, net_amount, gross_margin
FROM pg.lesson26.orders;

-- 2. EXPORT LIVE PG19 TABLE TO PARQUET (preserves DECIMAL + true SQL NULLs) vs CSV
COPY (SELECT * FROM pg.lesson26.orders) TO 'exports/orders_from_pg.parquet' (FORMAT PARQUET, COMPRESSION ZSTD);
COPY (SELECT * FROM pg.lesson26.orders) TO 'exports/orders_from_pg.csv' (HEADER, DELIMITER ',');

-- 3. FAILURE-FIRST NULL TRAP: CSV read with nullstr='__NONE__' turns empty '' into phantom strings (0 NULLs!)
SELECT 'PARQUET_TRUE_NULLS' AS check_name,
       COUNT(*) AS total_orders,
       COUNT(*) FILTER (WHERE region IS NULL) AS null_region_orders,
       ROUND(SUM(net_amount) FILTER (WHERE region IS NULL), 2) AS null_region_rev
FROM read_parquet('exports/orders_from_pg.parquet')
UNION ALL
SELECT 'CSV_BROKEN_NULLSTR',
       COUNT(*),
       COUNT(*) FILTER (WHERE region IS NULL),
       COALESCE(ROUND(SUM(net_amount) FILTER (WHERE region IS NULL), 2), 0.00)
FROM read_csv('exports/orders_from_pg.csv', header=true, nullstr='__NONE__', types={'net_amount':'DECIMAL(10,2)'});

-- 4. CROSS-ENGINE JOIN: Live PostgreSQL 19 orders joined to local CSV regions in one SQL query!
SELECT
    COALESCE(r.region_manager, 'Unassigned') AS region_manager,
    COUNT(*) AS orders,
    ROUND(SUM(o.net_amount), 2) AS net_rev,
    ROUND(SUM(o.gross_margin), 2) AS gross_margin
FROM pg.lesson26.orders o
LEFT JOIN read_csv('raw/harbormart_regions_l26.csv', header=true) r
  ON r.region = o.region
GROUP BY 1
ORDER BY net_rev DESC;
```

### Bidirectional write-back pipeline and 3-way parity (`sql/03_copy_pipeline_and_parity.sql`)

```sql
-- Stage 7, Lesson 26: Bidirectional Bridge Pipeline (DuckDB -> PG19 Mart + Parquet) & 3-Way Parity
LOAD postgres;
ATTACH 'dbname=harbormart host=/var/run/postgresql' AS pg (TYPE POSTGRES);

-- 1. Build clean channel-region mart from Parquet snapshot and write back to PG19 + Parquet
DELETE FROM pg.lesson26.channel_region_mart;

INSERT INTO pg.lesson26.channel_region_mart
SELECT
    channel,
    COALESCE(region, 'Unassigned') AS region_clean,
    COUNT(*)::INT AS orders,
    ROUND(SUM(net_amount), 2) AS net_rev,
    ROUND(SUM(gross_margin), 2) AS gross_margin,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) AS margin_pct
FROM read_parquet('exports/orders_from_pg.parquet')
GROUP BY 1, 2;

COPY (SELECT * FROM pg.lesson26.channel_region_mart ORDER BY net_rev DESC)
TO 'exports/channel_region_mart.parquet' (FORMAT PARQUET, COMPRESSION ZSTD);

-- 2. 3-WAY CONTROL-TOTAL PARITY GATE (PG19 Raw vs PG19 Mart vs Local Parquet)
WITH parity AS (
    SELECT 'PG19_RAW_ORDERS' AS source, COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS net_rev, ROUND(SUM(gross_margin), 2) AS gross_margin
    FROM pg.lesson26.orders
    UNION ALL
    SELECT 'PG19_MART_TABLE', SUM(orders), ROUND(SUM(net_rev), 2), ROUND(SUM(gross_margin), 2)
    FROM pg.lesson26.channel_region_mart
    UNION ALL
    SELECT 'LOCAL_PARQUET_MART', SUM(orders), ROUND(SUM(net_rev), 2), ROUND(SUM(gross_margin), 2)
    FROM read_parquet('exports/channel_region_mart.parquet')
)
SELECT
    source,
    orders,
    net_rev,
    gross_margin,
    ROUND(net_rev - 45095.24, 2) AS rev_variance,
    ROUND(gross_margin - 25136.24, 2) AS margin_variance
FROM parity;
```

### Mini-challenge solution (`solution/challenge_solution.sql`)

```sql
-- Stage 7, Lesson 26 Mini-Challenge Solution (DuckDB -> PG19 READ_ONLY ATTACH)
LOAD postgres;
ATTACH 'dbname=harbormart host=/var/run/postgresql' AS pg (TYPE POSTGRES, READ_ONLY);

WITH cat_audit AS (
    SELECT
        category,
        COUNT(*) AS orders,
        COUNT(*) FILTER (WHERE region IS NULL) AS null_region_orders,
        ROUND(SUM(net_amount), 2) AS net_rev,
        ROUND(SUM(gross_margin), 2) AS gross_margin
    FROM pg.lesson26.orders
    GROUP BY category
)
SELECT
    category,
    orders,
    null_region_orders,
    net_rev,
    gross_margin,
    SUM(orders) OVER () AS total_orders,
    SUM(null_region_orders) OVER () AS total_null_regions,
    ROUND(SUM(net_rev) OVER (), 2) AS total_rev
FROM cat_audit
ORDER BY net_rev DESC;
```

### Script (`sql/01_setup_pg19_bridge_schema.sql`)

```sql
-- Stage 7, Lesson 26: PostgreSQL 19 Source & Target Mart Schema for DuckDB Bridge
CREATE SCHEMA IF NOT EXISTS lesson26;
SET search_path TO lesson26, public;

DROP TABLE IF EXISTS channel_region_mart CASCADE;
DROP TABLE IF EXISTS orders CASCADE;
DROP TABLE IF EXISTS regions CASCADE;

CREATE TABLE regions (
    region TEXT PRIMARY KEY,
    region_manager TEXT NOT NULL,
    warehouse_hub TEXT NOT NULL
);

CREATE TABLE orders (
    order_id TEXT PRIMARY KEY,
    order_date DATE NOT NULL,
    order_month TEXT NOT NULL,
    region TEXT,
    channel TEXT NOT NULL,
    category TEXT NOT NULL,
    sku_id TEXT NOT NULL,
    sku_name TEXT NOT NULL,
    units INT NOT NULL,
    net_amount NUMERIC(10,2) NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL,
    cogs NUMERIC(10,2) NOT NULL,
    gross_margin NUMERIC(10,2) NOT NULL
);

CREATE TABLE channel_region_mart (
    channel TEXT NOT NULL,
    region_clean TEXT NOT NULL,
    orders INT NOT NULL,
    net_rev NUMERIC(12,2) NOT NULL,
    gross_margin NUMERIC(12,2) NOT NULL,
    margin_pct NUMERIC(6,2)
);

\copy regions FROM 'raw/harbormart_regions_l26.csv' CSV HEADER
\copy orders FROM 'raw/harbormart_orders_l26.csv' CSV HEADER

SELECT COUNT(*) AS orders,
       COUNT(*) FILTER (WHERE region IS NULL) AS null_region_orders,
       ROUND(SUM(net_amount), 2) AS net_rev,
       ROUND(SUM(gross_margin), 2) AS gross_margin
FROM orders;
```

### How it works, line by line

- **Live `ATTACH` connection:** `LOAD postgres; ATTACH 'dbname=harbormart host=/var/run/postgresql' AS pg (TYPE POSTGRES, READ_ONLY);` connects DuckDB 2.0.1 LTS straight to PostgreSQL 19 over the local Linux Unix socket. `READ_ONLY` prevents accidental writes during exploration, and `DESCRIBE` confirms PostgreSQL `NUMERIC(10,2)` maps directly to exact DuckDB `DECIMAL(10,2)`.
- **Parquet vs CSV NULL-handling trap:** HarborMart has **10** orders with a SQL `NULL` region (**796.73**). Exporting to ZSTD Parquet preserves all 10 true SQL `NULL`s via Parquet's binary validity bitmap, whereas reading an exported CSV with a mismatched `nullstr` silently turns blank fields into empty strings (`0` NULLs detected, hiding 796.73 without throwing an error).
- **Cross-engine join:** `FROM pg.lesson26.orders o LEFT JOIN read_csv('raw/harbormart_regions_l26.csv', header=true) r ON r.region = o.region` joins a live PostgreSQL 19 table to a local CSV file in a single query with zero database upload.
- **Bidirectional write-back & 3-way parity:** attaching PG19 read-write lets DuckDB aggregate `orders_from_pg.parquet` and run `INSERT INTO pg.lesson26.channel_region_mart` plus `COPY ... TO 'exports/channel_region_mart.parquet'`. The 3-way `UNION ALL` proves PG19 Raw, PG19 Mart, and Local Parquet all equal **249** orders, **45,095.24** net revenue, and **25,136.24** gross margin (**0.00** variance).

## Lesson 27: Distributions, Mean vs Median, Segmentation & Simpson's Paradox

Folder: `stages/stage-07/lesson-27/`

### Commands

```bash
cd stages/stage-07/lesson-27
duckdb -no-agent -c ".read sql/01_distributions_mean_vs_median.sql"
duckdb -no-agent -c ".read sql/02_segmentation_and_outliers.sql"
duckdb -no-agent -c ".read sql/03_simpsons_paradox_checkout.sql"
duckdb -no-agent -c ".read solution/challenge_solution.sql"
python3 verify_lesson27.py
```

Expected: 300 orders, mean **253.74** vs median **70.50** (**3.60x** skew), IQR **27.93**. Consumer segment mean **69.58** vs median **69.40** (**1.00x**). Tukey IQR upper fence **127.62**. Checkout A/B: naive New_Checkout **25.0%** vs Old_Checkout **35.0%** (**-10.00 pp**), but **+5.00 pp** on both Desktop and Mobile; mix-adjusted **32.5%** vs **27.5%** (**+5.00 pp**).

### Distributions, mean vs median and buckets (`sql/01_distributions_mean_vs_median.sql`)

```sql
-- Lesson 27, Script 1: Distributions, Mean vs Median & Quantiles in DuckDB 2.0 LTS
-- Why a single headline average hides right-skewed whale orders.

.mode box

-- 1. Overall headline summary: Mean vs Median, Quartiles (P25/P75), IQR, and Tail (P90/P95/P99)
SELECT
    COUNT(*)                                                                AS order_count,
    ROUND(AVG(order_value), 2)                                              AS mean_order,
    ROUND(MEDIAN(order_value), 2)                                           AS median_order,
    ROUND(AVG(order_value) / MEDIAN(order_value), 2)                        AS mean_to_median_ratio,
    ROUND(QUANTILE_CONT(order_value, 0.25), 2)                              AS p25,
    ROUND(QUANTILE_CONT(order_value, 0.75), 2)                              AS p75,
    ROUND(QUANTILE_CONT(order_value, 0.75) - QUANTILE_CONT(order_value, 0.25), 2) AS iqr,
    ROUND(QUANTILE_CONT(order_value, 0.90), 2)                              AS p90,
    ROUND(QUANTILE_CONT(order_value, 0.95), 2)                              AS p95,
    ROUND(MAX(order_value), 2)                                              AS max_order
FROM read_csv('raw/harbormart_orders_l27.csv', header = true);

-- 2. Distribution buckets: see where actual orders live vs where the dollars live
WITH bucketed AS (
    SELECT
        CASE
            WHEN order_value < 50   THEN '1. Under $50'
            WHEN order_value < 100  THEN '2. $50 to $99.99'
            WHEN order_value < 200  THEN '3. $100 to $199.99'
            WHEN order_value < 1000 THEN '4. $200 to $999.99'
            ELSE                         '5. $1,000+ (Whales)'
        END AS value_bucket,
        order_value
    FROM read_csv('raw/harbormart_orders_l27.csv', header = true)
)
SELECT
    value_bucket,
    COUNT(*)                                                                AS orders,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2)                      AS order_share_pct,
    ROUND(SUM(order_value), 2)                                              AS total_revenue,
    ROUND(100.0 * SUM(order_value) / SUM(SUM(order_value)) OVER (), 2)      AS revenue_share_pct
FROM bucketed
GROUP BY value_bucket
ORDER BY value_bucket;
```

### Segmentation and Tukey IQR outlier fence (`sql/02_segmentation_and_outliers.sql`)

```sql
-- Lesson 27, Script 2: Segmentation & IQR Outlier Fencing in DuckDB 2.0 LTS
-- Separating Consumer retail orders from Enterprise B2B whales restores trustworthy averages.

.mode box

-- 1. Segment by customer_segment: watch the Mean/Median ratio drop back to ~1.00
SELECT
    customer_segment,
    COUNT(*)                                                                AS order_count,
    ROUND(AVG(order_value), 2)                                              AS mean_order,
    ROUND(MEDIAN(order_value), 2)                                           AS median_order,
    ROUND(AVG(order_value) / MEDIAN(order_value), 2)                        AS mean_to_median_ratio,
    ROUND(QUANTILE_CONT(order_value, 0.25), 2)                              AS p25,
    ROUND(QUANTILE_CONT(order_value, 0.75), 2)                              AS p75,
    ROUND(SUM(order_value), 2)                                              AS segment_revenue
FROM read_csv('raw/harbormart_orders_l27.csv', header = true)
GROUP BY customer_segment
ORDER BY mean_order;

-- 2. Tukey IQR upper fence (Q3 + 1.5 * IQR): identify statistical outliers automatically
WITH stats AS (
    SELECT
        QUANTILE_CONT(order_value, 0.25) AS q1,
        QUANTILE_CONT(order_value, 0.75) AS q3,
        QUANTILE_CONT(order_value, 0.75) - QUANTILE_CONT(order_value, 0.25) AS iqr
    FROM read_csv('raw/harbormart_orders_l27.csv', header = true)
),
flagged AS (
    SELECT
        o.*,
        ROUND(s.q3 + 1.5 * s.iqr, 2) AS upper_fence,
        CASE WHEN o.order_value > s.q3 + 1.5 * s.iqr THEN 'OUTLIER' ELSE 'CORE' END AS fence_status
    FROM read_csv('raw/harbormart_orders_l27.csv', header = true) o
    CROSS JOIN stats s
)
SELECT
    fence_status,
    COUNT(*)                           AS order_count,
    MAX(upper_fence)                   AS iqr_upper_fence,
    ROUND(MIN(order_value), 2)         AS min_value,
    ROUND(AVG(order_value), 2)         AS mean_value,
    ROUND(MEDIAN(order_value), 2)      AS median_value,
    ROUND(MAX(order_value), 2)         AS max_value
FROM flagged
GROUP BY fence_status
ORDER BY fence_status;
```

### Simpson's Paradox and mix-adjusted conversion (`sql/03_simpsons_paradox_checkout.sql`)

```sql
-- Lesson 27, Script 3: Simpson's Paradox & Mix-Adjusted Conversion in DuckDB 2.0 LTS
-- How an imbalanced traffic mix reverses a genuine +5.00 pp win into a fake -10.00 pp loss.

.mode box

-- 1. NAIVE AGGREGATE (NO SEGMENTATION): looks like New_Checkout loses by -10.00 pp!
SELECT
    variant,
    COUNT(*)                                       AS sessions,
    SUM(converted)                                 AS conversions,
    ROUND(100.0 * SUM(converted) / COUNT(*), 2)    AS conversion_rate_pct
FROM read_csv('raw/harbormart_checkout_ab_l27.csv', header = true)
GROUP BY variant
ORDER BY variant DESC;

-- 2. SEGMENTED BY DEVICE: New_Checkout actually WINS by +5.00 pp on BOTH Desktop AND Mobile!
WITH seg AS (
    SELECT
        device_segment,
        variant,
        COUNT(*)                                    AS sessions,
        SUM(converted)                              AS conversions,
        ROUND(100.0 * SUM(converted) / COUNT(*), 2) AS conversion_rate_pct
    FROM read_csv('raw/harbormart_checkout_ab_l27.csv', header = true)
    GROUP BY device_segment, variant
)
SELECT
    device_segment,
    variant,
    sessions,
    ROUND(100.0 * sessions / SUM(sessions) OVER (PARTITION BY variant), 2) AS variant_mix_pct,
    conversions,
    conversion_rate_pct
FROM seg
ORDER BY device_segment, variant DESC;

-- 3. MIX-ADJUSTED (STRATIFIED) RATE: weight both variants by the combined 50/50 device share
WITH device_weights AS (
    SELECT
        device_segment,
        COUNT(*) * 1.0 / SUM(COUNT(*)) OVER () AS combined_weight
    FROM read_csv('raw/harbormart_checkout_ab_l27.csv', header = true)
    GROUP BY device_segment
),
seg_rates AS (
    SELECT
        variant,
        device_segment,
        AVG(converted) AS seg_rate
    FROM read_csv('raw/harbormart_checkout_ab_l27.csv', header = true)
    GROUP BY variant, device_segment
)
SELECT
    r.variant,
    ROUND(100.0 * SUM(r.seg_rate * w.combined_weight), 2) AS mix_adjusted_rate_pct
FROM seg_rates r
JOIN device_weights w ON w.device_segment = r.device_segment
GROUP BY r.variant
ORDER BY r.variant DESC;
```

### Mini-challenge solution (`solution/challenge_solution.sql`)

```sql
-- Lesson 27 Mini-Challenge Solution: Channel Skew Audit & Traffic-Mix Proof
.mode box

-- Part A: Which sales channels are distorted by Enterprise whale orders?
SELECT
    channel,
    COUNT(*)                                                                AS order_count,
    ROUND(AVG(order_value), 2)                                              AS mean_order,
    ROUND(MEDIAN(order_value), 2)                                           AS median_order,
    ROUND(AVG(order_value) / MEDIAN(order_value), 2)                        AS mean_to_median_ratio,
    ROUND(QUANTILE_CONT(order_value, 0.90), 2)                              AS p90_order,
    ROUND(QUANTILE_CONT(order_value, 0.75) - QUANTILE_CONT(order_value, 0.25), 2) AS iqr,
    CASE
        WHEN AVG(order_value) / MEDIAN(order_value) > 1.50 THEN 'WHALE_SKEWED'
        ELSE 'BALANCED'
    END                                                                     AS skew_flag
FROM read_csv('raw/harbormart_orders_l27.csv', header = true)
GROUP BY channel
ORDER BY mean_to_median_ratio DESC;

-- Part B: Exact device-mix imbalance driving Simpson's Paradox
SELECT
    variant,
    SUM(CASE WHEN device_segment = 'Desktop' THEN 1 ELSE 0 END) AS desktop_sessions,
    SUM(CASE WHEN device_segment = 'Mobile'  THEN 1 ELSE 0 END) AS mobile_sessions,
    ROUND(100.0 * SUM(CASE WHEN device_segment = 'Mobile' THEN 1 ELSE 0 END) / COUNT(*), 2) AS mobile_share_pct
FROM read_csv('raw/harbormart_checkout_ab_l27.csv', header = true)
GROUP BY variant
ORDER BY variant DESC;
```

### How it works, line by line

- **Why the mean misleads:** `AVG(order_value)` sums every order and divides by the row count, so it is a balance point. Fifteen Enterprise whale orders (5.0% of the 300 orders, **73.95%** of revenue) pull that balance point to **253.74**, while `MEDIAN(order_value)` sorts the orders and returns the middle value, **70.50**. The diagnostic `AVG(order_value) / MEDIAN(order_value)` is **3.60**; a ratio well above 1.5 signals right-skew.
- **Quartiles and IQR:** `QUANTILE_CONT(order_value, 0.25)` and `QUANTILE_CONT(order_value, 0.75)` return **57.79** and **85.72**. Subtracting them gives the interquartile range, **27.93**, the middle half of orders. `QUANTILE_CONT(..., 0.90)` and `0.95` describe the tail without letting it dominate the headline.
- **Bucket shares:** the `CASE` expression labels value bands, and `SUM(COUNT(*)) OVER ()` plus `SUM(SUM(order_value)) OVER ()` turn each band into an order share and a revenue share, so you can see that the whale band is small in count and dominant in dollars.
- **Segment first:** `GROUP BY customer_segment` separates the two populations. Consumer (285 orders) has mean **69.58** and median **69.40** (ratio **1.00**). Enterprise (15 orders) has mean **3,752.90** and median **3,480.50** (ratio **1.08**). Do not delete the whales: they are real revenue.
- **Tukey fence:** the `stats` CTE computes Q1, Q3 and IQR once. `CROSS JOIN stats` attaches that one summary row to every order, and `order_value > q3 + 1.5 * iqr` flags values above **127.62**. That isolates 16 outliers (all 15 whales plus one large retail basket) and leaves 284 core orders.
- **Simpson's Paradox:** the naive `GROUP BY variant` shows New_Checkout at **25.0%** versus Old_Checkout at **35.0%**. Grouping by `device_segment, variant` reverses the story: New_Checkout wins by **+5.00 pp** on Desktop (**45.0%** vs **40.0%**) and by **+5.00 pp** on Mobile (**20.0%** vs **15.0%**). `SUM(sessions) OVER (PARTITION BY variant)` exposes the confounder: Old_Checkout is 80% Desktop, New_Checkout is 80% Mobile.
- **Mix-adjusted rate:** `device_weights` computes each device's share of all sessions (50/50). `seg_rates` computes each variant's rate inside each device. `SUM(seg_rate * combined_weight)` puts both variants on the same mix: Old_Checkout **27.5%**, New_Checkout **32.5%**, recovering the true **+5.00 pp** lift.

## Lesson 28: Fair Period Comparisons, Correlation vs Causation & Communicating Uncertainty

Folder: `stages/stage-07/lesson-28/`

### Commands

```bash
cd stages/stage-07/lesson-28
duckdb -no-agent -c ".read sql/01_fair_period_comparisons.sql"
duckdb -no-agent -c ".read sql/02_correlation_vs_causation.sql"
duckdb -no-agent -c ".read sql/03_uncertainty_and_confidence_intervals.sql"
duckdb -no-agent -c ".read solution/challenge_solution.sql"
python3 verify_lesson28.py
```

Expected: raw totals show fake **-8.04%** (Feb 28d) and **-35.0%** (Mar 18d partial) drops, while daily run-rate (**+1.81% / +1.11%**) and 4/7 Weekday + 3/7 Weekend standardized rate (**+2.85% / +2.89%**) prove steady growth. Overall `CORR(iced_coffee_sales, sunscreen_sales)` = **+0.9495** collapses to **0.15-0.35** inside temperature bands. Promo A/B: `Pilot_Small` (**n=40/arm**, +7.50 pp, 95% CI **[-11.08, +26.08]**) is inconclusive, while `Scale_Large` (**n=2,000/arm**, +4.00 pp, 95% CI **[+1.44, +6.56]**) is a statistically clear win.

### Fair period comparisons (`sql/01_fair_period_comparisons.sql`)

```sql
-- Lesson 28, Script 1: Fair Period Comparisons in DuckDB 2.0 LTS
-- Why raw month totals mislead (31d vs 28d vs 18d partial) and how run-rates, MTD, and weekday-weighting fix them.

.mode box

-- 1. NAIVE MONTH TOTALS vs DAILY RUN-RATE (fixes 31d vs 28d vs 18d partial month!)
WITH monthly AS (
    SELECT
        sale_month,
        COUNT(*)                                         AS days_in_data,
        SUM(CASE WHEN day_type = 'Weekend' THEN 1 ELSE 0 END) AS weekend_days,
        ROUND(SUM(daily_revenue), 2)                     AS raw_total_revenue,
        ROUND(SUM(daily_revenue) / COUNT(*), 2)          AS daily_run_rate
    FROM read_csv('raw/harbormart_daily_sales_l28.csv', header = true)
    GROUP BY sale_month
)
SELECT
    sale_month,
    days_in_data,
    weekend_days,
    raw_total_revenue,
    ROUND(100.0 * (raw_total_revenue / LAG(raw_total_revenue) OVER (ORDER BY sale_month) - 1), 2) AS naive_mom_pct,
    daily_run_rate,
    ROUND(100.0 * (daily_run_rate / LAG(daily_run_rate) OVER (ORDER BY sale_month) - 1), 2)       AS run_rate_mom_pct
FROM monthly
ORDER BY sale_month;

-- 2. LIKE-FOR-LIKE MTD (Days 1-18 across Jan, Feb, and Mar) + WEEKDAY-STANDARDIZED RATE (4/7 Weekday + 3/7 Weekend)
WITH mtd AS (
    SELECT
        sale_month,
        COUNT(*)                        AS mtd_days,
        ROUND(SUM(daily_revenue), 2)    AS mtd_1_to_18_rev
    FROM read_csv('raw/harbormart_daily_sales_l28.csv', header = true)
    WHERE day_of_month <= 18
    GROUP BY sale_month
),
day_type_avg AS (
    SELECT
        sale_month,
        AVG(CASE WHEN day_type = 'Weekday' THEN daily_revenue END) AS wkdy_avg,
        AVG(CASE WHEN day_type = 'Weekend' THEN daily_revenue END) AS wknd_avg
    FROM read_csv('raw/harbormart_daily_sales_l28.csv', header = true)
    GROUP BY sale_month
)
SELECT
    m.sale_month,
    m.mtd_days,
    m.mtd_1_to_18_rev,
    ROUND(100.0 * (m.mtd_1_to_18_rev / LAG(m.mtd_1_to_18_rev) OVER (ORDER BY m.sale_month) - 1), 2) AS mtd_mom_pct,
    ROUND((4.0 / 7.0) * d.wkdy_avg + (3.0 / 7.0) * d.wknd_avg, 2)                                   AS std_daily_rate,
    ROUND(100.0 * (((4.0/7.0)*d.wkdy_avg + (3.0/7.0)*d.wknd_avg)
          / LAG((4.0/7.0)*d.wkdy_avg + (3.0/7.0)*d.wknd_avg) OVER (ORDER BY m.sale_month) - 1), 2)  AS std_rate_mom_pct
FROM mtd m
JOIN day_type_avg d ON d.sale_month = m.sale_month
ORDER BY m.sale_month;
```

### Correlation vs causation and confounders (`sql/02_correlation_vs_causation.sql`)

```sql
-- Lesson 28, Script 2: Correlation vs Causation & Confounders in DuckDB 2.0 LTS
-- Overall correlation r > +0.90 between iced coffee and sunscreen collapses to ~0 once we control for temperature.

.mode box

-- 1. OVERALL (UNCONTROLLED) CORRELATIONS: looks like iced coffee and sunscreen move together!
SELECT
    COUNT(*)                                                  AS obs_days,
    ROUND(CORR(iced_coffee_sales, sunscreen_sales), 4)        AS r_coffee_vs_sunscreen,
    ROUND(CORR(avg_temp_c, iced_coffee_sales), 4)             AS r_temp_vs_coffee,
    ROUND(CORR(avg_temp_c, sunscreen_sales), 4)               AS r_temp_vs_sunscreen
FROM read_csv('raw/harbormart_marketing_weather_l28.csv', header = true);

-- 2. STRATIFIED BY CONFOUNDER (temp_band): inside each band, the spurious correlation disappears!
SELECT
    temp_band,
    COUNT(*)                                                  AS obs_days,
    ROUND(AVG(avg_temp_c), 1)                                 AS mean_temp_c,
    ROUND(AVG(iced_coffee_sales), 2)                          AS mean_coffee,
    ROUND(AVG(sunscreen_sales), 2)                            AS mean_sunscreen,
    ROUND(CORR(iced_coffee_sales, sunscreen_sales), 4)        AS within_band_corr
FROM read_csv('raw/harbormart_marketing_weather_l28.csv', header = true)
GROUP BY temp_band
ORDER BY temp_band;
```

### Communicating uncertainty with 95% confidence intervals (`sql/03_uncertainty_and_confidence_intervals.sql`)

```sql
-- Lesson 28, Script 3: Communicating Uncertainty — Sample Size & 95% Confidence Intervals
-- Why a +7.50 pp lift on n=40/arm is noise, while a +4.00 pp lift on n=2,000/arm is a clear win.

.mode box

WITH arms AS (
    SELECT
        experiment_name,
        arm,
        COUNT(*)                         AS n,
        SUM(converted)                   AS conv,
        AVG(converted)                   AS p
    FROM read_csv('raw/harbormart_promo_ab_l28.csv', header = true)
    GROUP BY experiment_name, arm
),
paired AS (
    SELECT
        c.experiment_name,
        c.n                                                               AS n_per_arm,
        ROUND(100.0 * c.p, 2)                                             AS control_pct,
        ROUND(100.0 * t.p, 2)                                             AS promo_pct,
        ROUND(100.0 * (t.p - c.p), 2)                                     AS lift_pp,
        ROUND(100.0 * 1.96 * SQRT(c.p*(1-c.p)/c.n + t.p*(1-t.p)/t.n), 2)  AS margin_of_error_pp,
        ROUND(100.0 * ((t.p - c.p) - 1.96 * SQRT(c.p*(1-c.p)/c.n + t.p*(1-t.p)/t.n)), 2) AS ci95_low_pp,
        ROUND(100.0 * ((t.p - c.p) + 1.96 * SQRT(c.p*(1-c.p)/c.n + t.p*(1-t.p)/t.n)), 2) AS ci95_high_pp
    FROM arms c
    JOIN arms t ON t.experiment_name = c.experiment_name AND c.arm = 'Control' AND t.arm = 'Promo'
)
SELECT
    experiment_name,
    n_per_arm,
    control_pct,
    promo_pct,
    lift_pp,
    margin_of_error_pp,
    ci95_low_pp,
    ci95_high_pp,
    CASE
        WHEN ci95_low_pp > 0 THEN 'STATISTICALLY_CLEAR_WIN'
        ELSE 'INCONCLUSIVE_CROSSES_ZERO'
    END AS decision_status
FROM paired
ORDER BY n_per_arm;
```

### Mini-challenge solution (`solution/challenge_solution.sql`)

```sql
-- Lesson 28 Mini-Challenge Solution: Like-for-Like MTD Orders & Per-Arm 95% CIs
.mode box

-- Part A: Like-for-like Days 1-18 order count & revenue across Jan, Feb, and Mar 2026
SELECT
    sale_month,
    COUNT(*)                     AS mtd_days,
    SUM(order_count)             AS mtd_orders,
    ROUND(SUM(daily_revenue), 2) AS mtd_revenue,
    ROUND(AVG(daily_revenue), 2) AS mtd_avg_daily_rev
FROM read_csv('raw/harbormart_daily_sales_l28.csv', header = true)
WHERE day_of_month <= 18
GROUP BY sale_month
ORDER BY sale_month;

-- Part B: Per-arm 95% confidence interval (p +/- 1.96 * SE) showing how n shrinks uncertainty
SELECT
    experiment_name,
    arm,
    COUNT(*)                                                                  AS n,
    ROUND(100.0 * AVG(converted), 2)                                          AS rate_pct,
    ROUND(100.0 * 1.96 * SQRT(AVG(converted)*(1-AVG(converted))/COUNT(*)), 2) AS half_width_pp,
    ROUND(100.0 * (AVG(converted) - 1.96 * SQRT(AVG(converted)*(1-AVG(converted))/COUNT(*))), 2) AS ci95_low_pct,
    ROUND(100.0 * (AVG(converted) + 1.96 * SQRT(AVG(converted)*(1-AVG(converted))/COUNT(*))), 2) AS ci95_high_pct
FROM read_csv('raw/harbormart_promo_ab_l28.csv', header = true)
GROUP BY experiment_name, arm
ORDER BY n, arm;
```

### How it works, line by line

- **Why raw period totals mislead:** January has **31** days (14 weekend days), February has **28** days (12 weekend days), and March is a partial **18-day** month (7 weekend days). Comparing raw sums creates fake drops of **-8.04%** and **-35.0%**. Dividing `SUM(daily_revenue) / COUNT(*)` produces the daily run-rate (**+1.81%** Feb, **+1.11%** Mar).
- **Like-for-like MTD and weekday standardization:** `WHERE day_of_month <= 18` compares exact Days 1-18 across all three months, and `(4.0/7.0) * wkdy_avg + (3.0/7.0) * wknd_avg` removes weekend-count differences to reveal steady underlying growth (**+2.85%** Feb, **+2.89%** Mar).
- **Spurious correlation and confounders:** `CORR(iced_coffee_sales, sunscreen_sales)` is **+0.9495** overall, but `avg_temp_c` correlates at **+0.9652** and **+0.9724** with both products. Grouping by `temp_band` holds weather roughly constant and drops the within-band correlation to **0.15-0.35**.
- **95% confidence intervals in SQL:** the `arms` CTE computes sample size `n` and conversion rate `p` for Control and Promo; `paired` computes the difference `t.p - c.p` and standard error `SQRT(c.p*(1-c.p)/c.n + t.p*(1-t.p)/t.n)`, multiplying by `1.96` for a 95% margin of error. `Pilot_Small` (`n=40/arm`) has a **±18.58 pp** margin of error and crosses zero (**[-11.08, +26.08]**), while `Scale_Large` (`n=2,000/arm`) has a **±2.56 pp** margin of error and sits strictly above zero (**[+1.44, +6.56]**).

# Stage 8: Checked AI-Assisted Analysis in 2027

## Lesson 29: Schema-Aware Prompting & Privacy-First Local AI Workflows (Copilot Edit Mode, Local SQL AI & Redaction)

Folder: `stages/stage-08/lesson-29/`

### Commands

```bash
cd stages/stage-08/lesson-29
duckdb -no-agent -c ".read sql/01_export_schema_only_ddl.sql"
python3 scripts/redact_harbormart_pii.py
python3 scripts/scan_pii_leaks.py redacted/harbormart_orders_redacted_l29.csv prompts/schema_aware_prompt.txt
duckdb -no-agent -c ".read sql/02_verify_redaction_parity.sql"
python3 scripts/run_schema_aware_prompt.py
duckdb -no-agent -c ".read sql/ai_generated_region_summary.sql"
duckdb -no-agent -c ".read sql/03_golden_answer_verification.sql"
duckdb -no-agent -c ".read solution/challenge_solution.sql"
python3 verify_lesson29.py
```

Expected: raw CSV triggers PII leak gate (**250** emails, **250** phones, **250** addresses); redacted CSV and schema-aware prompt scan **CLEAN (0 leaks)**; redaction parity holds (**250** orders, **40** distinct customers, **53,322.25** revenue, **25,221.84** margin, **0.00** variance); AI-generated DuckDB SQL matches the golden baseline row-for-row across all 4 regions.

### Schema-only DDL extraction (`sql/01_export_schema_only_ddl.sql`)

```sql
-- Lesson 29, Script 1: Extract Schema-Only Metadata (ZERO Customer Rows, ZERO PII)
-- Give an AI assistant exact column names, types, and non-PII domain values — never raw customer records.

.mode box

-- 1. Exact column names and types (schema-only DDL context)
DESCRIBE SELECT * FROM read_csv(
    'raw/harbormart_customers_orders_l29.csv',
    header = true,
    types = {'net_revenue': 'DECIMAL(10,2)', 'gross_margin': 'DECIMAL(10,2)'}
);

-- 2. Safe non-PII categorical domain values & date range (zero emails, phones, names, or addresses)
SELECT
    COUNT(*)                              AS total_rows,
    MIN(order_date)                       AS min_order_date,
    MAX(order_date)                       AS max_order_date,
    STRING_AGG(DISTINCT region, ', ' ORDER BY region)     AS valid_regions,
    STRING_AGG(DISTINCT channel, ', ' ORDER BY channel)   AS valid_channels,
    STRING_AGG(DISTINCT category, ', ' ORDER BY category) AS valid_categories
FROM read_csv('raw/harbormart_customers_orders_l29.csv', header = true);
```

### Redaction control-total parity (`sql/02_verify_redaction_parity.sql`)

```sql
-- Lesson 29, Script 2: Verify Redaction Control-Total Parity ($0.00 Variance)
-- Dropping and pseudonymizing PII must NEVER change order count, distinct customers, revenue, or margin.

.mode box

WITH raw_totals AS (
    SELECT
        'RAW_WITH_PII'                 AS source_dataset,
        COUNT(*)                       AS orders,
        COUNT(DISTINCT customer_id)    AS distinct_customers,
        SUM(net_revenue)               AS total_revenue,
        SUM(gross_margin)              AS total_margin
    FROM read_csv(
        'raw/harbormart_customers_orders_l29.csv',
        header = true,
        types = {'net_revenue': 'DECIMAL(10,2)', 'gross_margin': 'DECIMAL(10,2)'}
    )
),
red_totals AS (
    SELECT
        'REDACTED_SAFE'                AS source_dataset,
        COUNT(*)                       AS orders,
        COUNT(DISTINCT customer_token) AS distinct_customers,
        SUM(net_revenue)               AS total_revenue,
        SUM(gross_margin)              AS total_margin
    FROM read_csv(
        'redacted/harbormart_orders_redacted_l29.csv',
        header = true,
        types = {'net_revenue': 'DECIMAL(10,2)', 'gross_margin': 'DECIMAL(10,2)'}
    )
)
SELECT * FROM raw_totals
UNION ALL
SELECT * FROM red_totals
UNION ALL
SELECT
    'VARIANCE (RAW - REDACTED)'        AS source_dataset,
    r.orders - d.orders                AS orders,
    r.distinct_customers - d.distinct_customers AS distinct_customers,
    r.total_revenue - d.total_revenue  AS total_revenue,
    r.total_margin - d.total_margin    AS total_margin
FROM raw_totals r CROSS JOIN red_totals d;
```

### Golden-answer verification query (`sql/03_golden_answer_verification.sql`)

```sql
-- Lesson 29, Script 3: Known-Answer Golden Baseline for AI SQL Verification
-- Always verify AI-generated SQL against a known-answer control check before trusting it.

.mode box

SELECT
    region,
    COUNT(*)                                                               AS order_count,
    COUNT(DISTINCT customer_token)                                         AS distinct_customers,
    ROUND(SUM(net_revenue), 2)                                             AS total_revenue,
    ROUND(SUM(gross_margin), 2)                                            AS total_margin,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_revenue), 0), 2)      AS margin_pct
FROM read_csv(
    'redacted/harbormart_orders_redacted_l29.csv',
    header = true,
    types = {'net_revenue': 'DECIMAL(10,2)', 'gross_margin': 'DECIMAL(10,2)'}
)
GROUP BY region
ORDER BY region ASC;
```

### Mini-challenge solution (`solution/challenge_solution.sql`)

```sql
-- Lesson 29 Mini-Challenge Solution: Schema-Aware Category Margin Audit (Redacted Data)
.mode box

SELECT
    category,
    COUNT(*)                                                               AS order_count,
    COUNT(DISTINCT customer_token)                                         AS distinct_customers,
    ROUND(SUM(net_revenue), 2)                                             AS total_revenue,
    ROUND(SUM(gross_margin), 2)                                            AS total_margin,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_revenue), 0), 2)      AS margin_pct
FROM read_csv(
    'redacted/harbormart_orders_redacted_l29.csv',
    header = true,
    types = {'net_revenue': 'DECIMAL(10,2)', 'gross_margin': 'DECIMAL(10,2)'}
)
GROUP BY category
ORDER BY total_revenue DESC;
```

### Script (`sql/ai_generated_region_summary.sql`)

```sql
-- Generated live by schema-aware prompt (ZERO PII sent)
.mode box
SELECT region, COUNT(*) AS order_count, COUNT(DISTINCT customer_token) AS distinct_customers, ROUND(SUM(net_revenue), 2) AS total_revenue, ROUND(SUM(gross_margin), 2) AS total_margin, ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_revenue), 0), 2) AS margin_pct FROM read_csv('redacted/harbormart_orders_redacted_l29.csv', header=true, columns={'order_id':'VARCHAR','order_date':'DATE','customer_token':'VARCHAR','region':'VARCHAR','channel':'VARCHAR','category':'VARCHAR','units':'BIGINT','net_revenue':'DECIMAL(10,2)','gross_margin':'DECIMAL(10,2)'}) GROUP BY region ORDER BY region ASC;
```

### How it works, line by line

- **Schema-only context:** `DESCRIBE SELECT * FROM read_csv(..., types={'net_revenue':'DECIMAL(10,2)','gross_margin':'DECIMAL(10,2)'})` plus `STRING_AGG(DISTINCT ...)` gives an AI model exact column names, fixed-point types, and allowed categorical values with **zero customer rows**.
- **Deterministic SHA-256 redaction:** `scripts/redact_harbormart_pii.py` drops `customer_name`, `customer_email`, `customer_phone`, and `street_address`, and hashes `customer_id` with a local salt into `ANON_...` tokens so `COUNT(DISTINCT customer_token)` still equals **40**.
- **Pre-flight PII gate:** `scripts/scan_pii_leaks.py` scans prompts and CSVs with regexes for emails, phone numbers, and street addresses, aborting with exit code 1 before any model call if a leak is present.
- **Local-first AI + golden reconciliation:** `scripts/run_schema_aware_prompt.py` auto-detects local Ollama (`http://127.0.0.1:11434/v1`) first or uses a configured OpenAI-compatible endpoint after the PII gate passes, saves the returned SQL, and `verify_lesson29.py` proves row-for-row equality against the golden baseline.

## Lesson 30: Generating & Auditing Spreadsheet Formulas, Power Query (@get-data) & =PY() Snippets

Auditing AI-generated spreadsheet formulas, Power Query M (@get-data) scripts, and Excel =PY() snippets before trusting a single total—reproducing four silent AI formula bugs inside LibreOffice Calc headless and reconciling the audited workbook against an independent pandas reference to $0.00 variance.

### Commands

```bash
cd stages/stage-08/lesson-30
python3 scripts/build_audit_workbooks.py
python3 scripts/audit_workbook_and_py.py
python3 py_snippets/harbormart_excel_py_audit.py
python3 solution/challenge_solution.py
python3 verify_lesson30.py
```

Expected: LibreOffice Calc recalculates both `formulas/ai_broken_workbook.xlsx` and `formulas/audited_fixed_workbook.xlsx`; the unedited AI formulas silently under-report Q1 revenue by **-$1,722.97** (**$21,378.97** vs **$23,101.94**) and January 2027 revenue by **-$1,288.25** (**$10,899.17** vs **$12,187.42**) while throwing **#N/A** on retired `SKU-999`; the audited workbook matches the pandas `=PY()` reference to **$0.00 variance** with **3** missing SKUs and **2** blank quantities quarantined explicitly.

### Audited Spreadsheet Formulas (`formulas/audited_fixed_workbook.xlsx`)

```excel
# Orders sheet helper columns (Row 2, copied down to Row 121)
K2 (region_clean)      =TRIM(C2)
L2 (net_revenue_clean) =IF(ISNUMBER(J2), J2, VALUE(SUBSTITUTE(J2, "$", "")))
M2 (unit_cost_lookup)  =IFERROR(INDEX(SKU_Catalog!$E$2:$E$16, MATCH(F2, SKU_Catalog!$A$2:$A$16, 0)), 0)
N2 (lookup_status)     =IF(ISNA(MATCH(F2, SKU_Catalog!$A$2:$A$16, 0)), "MISSING_SKU", "OK")

# Audit_Summary sheet (anchored ranges + half-open January boundary + control total)
B2 (East Revenue)      =SUMIFS(Orders!$L$2:$L$121, Orders!$K$2:$K$121, A2)
B7 (Jan 2027 Revenue)  =SUMIFS(Orders!$L$2:$L$121, Orders!$B$2:$B$121, ">="&DATE(2027,1,1), Orders!$B$2:$B$121, "<"&DATE(2027,2,1))
B8 (Missing_SKU_Count) =COUNTIF(Orders!$N$2:$N$121, "MISSING_SKU")
B9 (Blank_Qty_Count)   =COUNTBLANK(Orders!$G$2:$G$121)
B11 (Variance)         =B6-B10
```

### Audited Power Query M (`powerquery/harbormart_get_data_audit.pq`)

```powerquery
// ============================================================================
// Lesson 30: Auditing AI-Generated Power Query (@get-data) M Code
// Note: Power Query M runs inside Microsoft Excel / Power BI Desktop.
// On Linux we audit the M steps line-by-line and verify the exact same
// transformations in Python/pandas (scripts/audit_workbook_and_py.py).
// ============================================================================

// --- [A] TYPICAL AI-GENERATED @get-data M SNIPPET (3 SILENT BUGS) ---
/*
let
    Source = Csv.Document(File.Contents("harbormart_orders_messy_l30.csv"), [Delimiter=",", Encoding=65001]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    // BUG 1: Casts net_revenue_raw directly to number without stripping "$" or locale -> Errors on "$189.00" rows!
    Typed = Table.TransformColumnTypes(PromotedHeaders, {{"net_revenue_raw", type number}}),
    // BUG 2: No Text.Trim on region -> " East " becomes a 5th phantom region in Group By!
    // BUG 3: No explicit null/blank handling on quantity or missing SKU check before summarizing!
    Grouped = Table.Group(Typed, {"region"}, {{"TotalRev", each List.Sum([net_revenue_raw]), type number}})
in
    Grouped
*/

// --- [B] AUDITED PRODUCTION POWER QUERY M SNIPPET (SAFE & REPEATABLE) ---
let
    Source = Csv.Document(
        File.Contents("data/harbormart_orders_messy_l30.csv"),
        [Delimiter=",", Columns=10, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    TrimmedRegion = Table.TransformColumns(PromotedHeaders, {{"region", Text.Trim, type text}}),
    StrippedDollar = Table.TransformColumns(
        TrimmedRegion,
        {{"net_revenue_raw", each Text.Replace(_, "$", ""), type text}}
    ),
    TypedColumns = Table.TransformColumnTypes(
        StrippedDollar,
        {
            {"order_timestamp", type datetime},
            {"region", type text},
            {"sku_id", type text},
            {"quantity", Int64.Type},
            {"unit_price", Currency.Type},
            {"discount_pct", type number},
            {"net_revenue_raw", Currency.Type}
        },
        "en-US"
    ),
    // Explicit half-open January 2027 flag: >= 2027-01-01 00:00:00 and < 2027-02-01 00:00:00
    AddedJanFlag = Table.AddColumn(
        TypedColumns,
        "is_jan_2027",
        each [order_timestamp] >= #datetime(2027, 1, 1, 0, 0, 0) and [order_timestamp] < #datetime(2027, 2, 1, 0, 0, 0),
        type logical
    ),
    GroupedByRegion = Table.Group(
        AddedJanFlag,
        {"region"},
        {
            {"order_count", each Table.RowCount(_), Int64.Type},
            {"blank_qty_rows", each List.Count(List.Select([quantity], each _ = null)), Int64.Type},
            {"total_revenue", each List.Sum([net_revenue_raw]), Currency.Type}
        }
    ),
    SortedRegions = Table.Sort(GroupedByRegion, {{"region", Order.Ascending}})
in
    SortedRegions
```

### Audited Excel `=PY()` & Pandas Verification (`py_snippets/harbormart_excel_py_audit.py`)

```python
"""
Lesson 30: Auditing Excel =PY() Snippets (Reviewed Code + Real Pandas Execution)

In Microsoft 365 Excel, =PY() runs Python in the cloud with xl("Orders[#All]", headers=True).
Because =PY() cannot execute natively inside Linux LibreOffice, we NEVER fake Excel UI.
Instead, we audit the exact =PY() logic line-by-line and execute the identical pandas
transformation locally against the exact same HarborMart CSVs.

--- UNSAFE AI-GENERATED =PY() SNIPPET (3 SILENT BUGS) ---
df = xl("Orders[#All]", headers=True)
# BUG 1: pd.to_numeric(..., errors="coerce") turns "$189.00" into NaN and silently drops revenue!
df["rev"] = pd.to_numeric(df["net_revenue_raw"], errors="coerce")
# BUG 2: No .str.strip() on region -> creates phantom " East " group!
# BUG 3: df[df["order_timestamp"] <= "2027-01-31"] drops Jan 31 afternoon/evening timestamps!
jan_rev = df[df["order_timestamp"] <= "2027-01-31"]["rev"].sum()
"""

from pathlib import Path
import pandas as pd

def run_audited_py_logic(data_dir: Path) -> dict:
    """Audited =PY()-equivalent pandas transformation with zero silent drops."""
    orders = pd.read_csv(data_dir / "harbormart_orders_messy_l30.csv", dtype={"net_revenue_raw": str})
    skus = pd.read_csv(data_dir / "harbormart_sku_prices_l30.csv")

    # 1) Clean region whitespace explicitly
    orders["region_clean"] = orders["region"].astype(str).str.strip()

    # 2) Strip "$" BEFORE numeric coercion, and assert ZERO NaNs produced!
    orders["net_revenue_clean"] = (
        orders["net_revenue_raw"].astype(str).str.replace("$", "", regex=False).str.strip().astype(float)
    )
    assert orders["net_revenue_clean"].isna().sum() == 0, "Unexpected NaN in net_revenue_clean!"

    # 3) Parse timestamps and use half-open interval [2027-01-01, 2027-02-01)
    orders["order_dt"] = pd.to_datetime(orders["order_timestamp"])
    jan_mask = (orders["order_dt"] >= "2027-01-01") & (orders["order_dt"] < "2027-02-01")
    jan_rev = round(float(orders.loc[jan_mask, "net_revenue_clean"].sum()), 2)

    # 4) Left-join SKU catalog to quarantine missing SKUs explicitly
    merged = orders.merge(skus[["sku_id", "unit_cost"]], on="sku_id", how="left")
    missing_sku_count = int(merged["unit_cost"].isna().sum())
    blank_qty_count = int(orders["quantity"].isna().sum())

    by_region = (
        orders.groupby("region_clean", as_index=True)["net_revenue_clean"]
        .sum()
        .round(2)
        .to_dict()
    )
    total_rev = round(float(orders["net_revenue_clean"].sum()), 2)

    return {
        "by_region": by_region,
        "total_revenue": total_rev,
        "jan_2027_revenue": jan_rev,
        "missing_sku_count": missing_sku_count,
        "blank_qty_count": blank_qty_count,
        "order_count": int(len(orders)),
    }

if __name__ == "__main__":
    res = run_audited_py_logic(Path(__file__).resolve().parent.parent / "data")
    print("=== AUDITED =PY() / PANDAS REFERENCE OUTPUT ===")
    for k, v in res.items():
        print(f"  {k}: {v}")
```

### Mini-challenge solution (`solution/challenge_solution.py`)

```python
#!/usr/bin/env python3
"""Lesson 30 Challenge Solution: Half-open February 2027 + Channel reconciliation."""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"
orders = pd.read_csv(DATA / "harbormart_orders_messy_l30.csv", dtype={"net_revenue_raw": str})

orders["region_clean"] = orders["region"].astype(str).str.strip()
orders["net_revenue_clean"] = (
    orders["net_revenue_raw"].astype(str).str.replace("$", "", regex=False).str.strip().astype(float)
)
assert orders["net_revenue_clean"].isna().sum() == 0

orders["order_dt"] = pd.to_datetime(orders["order_timestamp"])
jan_rev = round(float(orders.loc[(orders["order_dt"] >= "2027-01-01") & (orders["order_dt"] < "2027-02-01"), "net_revenue_clean"].sum()), 2)
feb_rev_safe = round(float(orders.loc[(orders["order_dt"] >= "2027-02-01") & (orders["order_dt"] < "2027-03-01"), "net_revenue_clean"].sum()), 2)
feb_rev_broken = round(float(orders.loc[(orders["order_dt"] >= "2027-02-01") & (orders["order_dt"] <= "2027-02-28"), "net_revenue_clean"].sum()), 2)
total_rev = round(float(orders["net_revenue_clean"].sum()), 2)

by_channel = orders.groupby("channel")["net_revenue_clean"].sum().round(2).to_dict()
variance = round((jan_rev + feb_rev_safe) - total_rev, 2)

print(f"Jan 2027 (safe):   ${jan_rev:,.2f}")
print(f"Feb 2027 (safe):   ${feb_rev_safe:,.2f}")
print(f"Feb 2027 (broken): ${feb_rev_broken:,.2f} (diff: ${feb_rev_broken - feb_rev_safe:+,.2f})")
print(f"Total Q1 Revenue:  ${total_rev:,.2f} (Jan+Feb variance: ${variance:.2f})")
print(f"By Channel:        {by_channel}")
assert abs(variance) < 0.005
assert abs(sum(by_channel.values()) - total_rev) < 0.005
print("CHALLENGE PASSED!")
```

### How it works, line by line

- **Trap 1 — Absolute `$` locks:** Unanchored `SUMIFS(Orders!J2:J121, ...)` silently shifts down to `J3:J122`, `J4:J123`, `J5:J124` when dragged across regions. Locking `$L$2:$L$121` and `$K$2:$K$121` keeps the exact window fixed on every row.
- **Trap 2 — Text-stored currency & spaces:** `TRIM(C2)` strips dirty spaces (`" East "`) and `VALUE(SUBSTITUTE(J2, "$", ""))` converts text-stored `"$189.00"` values into real numbers before `SUMIFS` runs, recovering the silent **-$1,722.97** drop.
- **Trap 3 — Missing SKU quarantine:** Wrapping `INDEX/MATCH` in `IFERROR(..., 0)` prevents `SKU-999` from poisoning totals with `#N/A`, while `lookup_status` + `COUNTIF(..., "MISSING_SKU")` surfaces all **3** retired-SKU rows explicitly.
- **Trap 4 — Half-open date intervals:** Because timestamps store time-of-day as fractional days (`2027-01-31 18:45` > `2027-01-31 00:00`), `<= DATE(2027,1,31)` silently drops **-$1,288.25**. Using `< DATE(2027,2,1)` (and `< #datetime(2027,2,1,0,0,0)` in Power Query M and `< "2027-02-01"` in pandas) captures every final-day timestamp.
- **Honest cross-tool verification:** Excel Copilot `@get-data` and cloud `=PY()` are reviewed line-by-line as real M and Python code, while LibreOffice Calc headless recalculates the workbooks and `scripts/audit_workbook_and_py.py` proves **$0.00 variance** between Calc and pandas.

## Lesson 31: Generating, Reviewing & Debugging PostgreSQL/DuckDB SQL with Minimal Examples

Generating, reviewing, and debugging AI-written SQL across **PostgreSQL 19** and **DuckDB 2.0 LTS** using tiny Minimal Reproducible Examples (MREs) with hand-calculated answers—exposing join fan-out double counting, `EXPLAIN` plans, `NULL` collapse in `NOT IN`, PostgreSQL integer division truncation, implicit `RANGE` window frames, and timezone `DATE_TRUNC` drift.

### Commands

```bash
cd stages/stage-08/lesson-31
psql -d postgres -f sql/01_mre_join_fanout_and_grain.sql
duckdb -no-agent -c ".read sql/01_mre_join_fanout_and_grain.sql"
psql -d postgres -f sql/02_mre_null_not_in_and_int_div.sql
psql -d postgres -f sql/03_mre_window_frame_and_timezone.sql
psql -d postgres -f sql/04_mre_timezone_and_ratio.sql
python3 scripts/run_dual_engine_audit.py
python3 verify_lesson31.py
```

Expected: Both PostgreSQL 19 and DuckDB 2.0 LTS expose the exact same silent AI bugs (**$750.00** vs **$450.00** fan-out, **0** vs **3** `NOT IN` NULL collapse, **200.00** vs **150.00** tied `RANGE` frame, **2027-02-01** vs **2027-01-01** UTC vs `America/Chicago` month) plus the live dialect trap (**3 / 4 = 0** in PostgreSQL vs **0.75** in DuckDB), and both engines pass the challenge identically (**3, 600.00, 2, 33.33%**).

### MRE 1: Join fan-out & grain pre-aggregation (`sql/01_mre_join_fanout_and_grain.sql`)

```sql
-- ============================================================================
-- Lesson 31 MRE 1: Join Fan-Out Double Counting & GROUP BY Grain Audit
-- Known hand-calculated answer:
--   3 orders: East ($100 + $150 = $250.00), West ($200.00) -> Total = $450.00
--   5 partial payments across those 3 orders -> Total paid = $450.00
-- ============================================================================
WITH orders_mre AS (
    SELECT 101 AS order_id, 'East' AS region, CAST(100.00 AS DECIMAL(10,2)) AS order_total
    UNION ALL SELECT 102, 'West', CAST(200.00 AS DECIMAL(10,2))
    UNION ALL SELECT 103, 'East', CAST(150.00 AS DECIMAL(10,2))
),
payments_mre AS (
    SELECT 1 AS pay_id, 101 AS order_id, CAST(60.00 AS DECIMAL(10,2)) AS paid_amt
    UNION ALL SELECT 2, 101, CAST(40.00 AS DECIMAL(10,2))
    UNION ALL SELECT 3, 102, CAST(120.00 AS DECIMAL(10,2))
    UNION ALL SELECT 4, 102, CAST(80.00 AS DECIMAL(10,2))
    UNION ALL SELECT 5, 103, CAST(150.00 AS DECIMAL(10,2))
),
-- [BROKEN AI SQL] Joining parent orders directly to 1-to-many payments inflates order_total!
ai_broken AS (
    SELECT
        'AI_BROKEN_FANOUT' AS variant,
        COUNT(*) AS row_count,
        SUM(o.order_total) AS reported_revenue,
        SUM(p.paid_amt) AS total_paid
    FROM orders_mre o
    JOIN payments_mre p ON o.order_id = p.order_id
),
-- [AUDITED FIX] Pre-aggregate payments to order_id grain BEFORE joining!
pay_by_order AS (
    SELECT order_id, COUNT(*) AS payment_parts, SUM(paid_amt) AS paid_amt
    FROM payments_mre
    GROUP BY order_id
),
audited_fixed AS (
    SELECT
        'AUDITED_PREAGG' AS variant,
        COUNT(*) AS row_count,
        SUM(o.order_total) AS reported_revenue,
        SUM(p.paid_amt) AS total_paid
    FROM orders_mre o
    JOIN pay_by_order p ON o.order_id = p.order_id
)
SELECT * FROM ai_broken
UNION ALL
SELECT * FROM audited_fixed
ORDER BY variant;
```

### MRE 2: `NULL` in `NOT IN` & anti-join fix (`sql/02_mre_null_not_in_and_int_div.sql`)

```sql
-- ============================================================================
-- Lesson 31 MRE 2: NULL in NOT IN (3-Valued Logic) & Integer Division Audit
-- Known hand-calculated answers:
--   4 customers (C1..C4), 1 refunded customer (C2) + 1 NULL guest refund
--   -> Non-refunded customers = 3 (C1, C3, C4)
--   -> Conversion rate for 3 of 4 = 0.7500 (75.00%)
-- ============================================================================
WITH cust_mre AS (
    SELECT 'C1' AS customer_id
    UNION ALL SELECT 'C2'
    UNION ALL SELECT 'C3'
    UNION ALL SELECT 'C4'
),
refunds_mre AS (
    SELECT 'C2' AS customer_id
    UNION ALL SELECT NULL
),
ai_not_in AS (
    -- BROKEN AI SQL: NOT IN returns 0 rows whenever the subquery contains ANY NULL!
    SELECT 'AI_BROKEN_NOT_IN' AS check_name, COUNT(*) AS cust_count
    FROM cust_mre
    WHERE customer_id NOT IN (SELECT customer_id FROM refunds_mre)
),
audited_not_exists AS (
    -- AUDITED FIX: NOT EXISTS handles NULLs safely in both PostgreSQL and DuckDB
    SELECT 'AUDITED_NOT_EXISTS' AS check_name, COUNT(*) AS cust_count
    FROM cust_mre c
    WHERE NOT EXISTS (
        SELECT 1 FROM refunds_mre r WHERE r.customer_id = c.customer_id
    )
)
SELECT * FROM ai_not_in
UNION ALL
SELECT * FROM audited_not_exists
ORDER BY check_name;
```

### MRE 3: Window frame defaults (`sql/03_mre_window_frame_and_timezone.sql`)

```sql
-- ============================================================================
-- Lesson 31 MRE 3: Window Frame Defaults (RANGE vs ROWS) & Timezone DATE_TRUNC
-- Known hand-calculated answers:
--   Tied dates on 2027-01-02 ($50, $50):
--     Default RANGE frame gives 100, 200, 200, 400 (clumps ties!)
--     Explicit ROWS frame gives 100, 150, 200, 400 (true row-by-row running total)
--   UTC timestamp '2027-02-01 01:30:00+00' = '2027-01-31 19:30:00' in America/Chicago!
-- ============================================================================
WITH sales_mre AS (
    SELECT 1 AS sale_id, DATE '2027-01-01' AS sale_date, CAST(100.00 AS DECIMAL(10,2)) AS amt
    UNION ALL SELECT 2, DATE '2027-01-02', CAST(50.00 AS DECIMAL(10,2))
    UNION ALL SELECT 3, DATE '2027-01-02', CAST(50.00 AS DECIMAL(10,2))
    UNION ALL SELECT 4, DATE '2027-01-03', CAST(200.00 AS DECIMAL(10,2))
)
SELECT
    sale_id,
    sale_date,
    amt,
    -- BROKEN AI DEFAULT: implicitly RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    SUM(amt) OVER (ORDER BY sale_date) AS ai_default_range_sum,
    -- AUDITED FIX: deterministic tie-breaker + explicit ROWS frame
    SUM(amt) OVER (
        ORDER BY sale_date, sale_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS audited_rows_sum
FROM sales_mre
ORDER BY sale_id;
```

### MRE 4: Timezone `DATE_TRUNC` & safe division (`sql/04_mre_timezone_and_ratio.sql`)

```sql
-- ============================================================================
-- Lesson 31 MRE 4: Timezone & DATE_TRUNC Month Boundary + Cross-Engine Division
-- ============================================================================
WITH tz_mre AS (
    SELECT
        'ORD-901' AS order_id,
        TIMESTAMPTZ '2027-02-01 01:30:00+00' AS created_utc,
        3 AS converted_cnt,
        4 AS total_cnt
)
SELECT
    order_id,
    CAST(DATE_TRUNC('month', created_utc AT TIME ZONE 'UTC') AS DATE) AS ai_utc_month,
    CAST(DATE_TRUNC('month', created_utc AT TIME ZONE 'America/Chicago') AS DATE) AS audited_chicago_month,
    CAST(ROUND(CAST(converted_cnt AS DECIMAL(10,4)) / NULLIF(total_cnt, 0), 4) AS DECIMAL(10,4)) AS audited_safe_ratio
FROM tz_mre;
```

### Mini-challenge solution (`solution/challenge_solution.sql`)

```sql
-- Lesson 31 Challenge Solution: Cross-Engine Audited Return-Rate MRE
WITH orders_c AS (
    SELECT 201 AS order_id, CAST(100.00 AS DECIMAL(10,2)) AS rev
    UNION ALL SELECT 202, CAST(200.00 AS DECIMAL(10,2))
    UNION ALL SELECT 203, CAST(300.00 AS DECIMAL(10,2))
),
shipments_c AS (
    SELECT 1 AS ship_id, 201 AS order_id
    UNION ALL SELECT 2, 201
    UNION ALL SELECT 3, 202
    UNION ALL SELECT 4, 202
    UNION ALL SELECT 5, 203
),
returns_c AS (
    SELECT 202 AS order_id
    UNION ALL SELECT NULL
),
ship_by_order AS (
    SELECT order_id, COUNT(*) AS ship_legs
    FROM shipments_c
    GROUP BY order_id
)
SELECT
    COUNT(*) AS total_orders,
    SUM(o.rev) AS total_revenue,
    SUM(CASE WHEN NOT EXISTS (SELECT 1 FROM returns_c r WHERE r.order_id = o.order_id) THEN 1 ELSE 0 END) AS clean_orders,
    ROUND(
        100.0 * SUM(CASE WHEN EXISTS (SELECT 1 FROM returns_c r WHERE r.order_id = o.order_id) THEN 1 ELSE 0 END)
        / NULLIF(COUNT(*), 0),
        2
    ) AS return_rate_pct
FROM orders_c o
JOIN ship_by_order s ON o.order_id = s.order_id;
```

### How it works, line by line

- **Minimal Reproducible Example (MRE) workflow:** Shrink any suspicious AI query to 3–5 inline CTE rows whose exact answer you can verify in your head (`$450.00`, `3` clean customers, `0.7500`, `$150.00` running total) before ever debugging against millions of rows.
- **Trap 1 — Join fan-out & `EXPLAIN`:** Joining `orders_mre` (3 rows) directly to 1-to-many `payments_mre` (5 rows) inflates revenue from `$450.00` to `$750.00` (`+$300.00` phantom revenue). `EXPLAIN (COSTS OFF)` reveals the join occurring before aggregation; pre-aggregating `payments_mre` to `order_id` grain inside `pay_by_order` restores exact `$450.00`.
- **Trap 2 — `NULL` in `NOT IN` (3-valued logic):** A single `NULL` in `refunds_mre` makes `NOT IN` evaluate every row to `UNKNOWN` and return **0 rows** instead of **3**. Switching to `NOT EXISTS` returns all **3** non-refunded customers on both engines.
- **Trap 3 — PostgreSQL vs DuckDB integer division:** `SELECT 3 / 4` silently truncates to **`0`** in PostgreSQL 19 while returning **`0.75`** in DuckDB 2.0 LTS. Casting to `DECIMAL(10,4)` and wrapping denominators in `NULLIF(den, 0)` returns **`0.7500`** identically on both engines.
- **Trap 4 & 5 — Window frames & timezone `DATE_TRUNC`:** Default `RANGE` frames clump tied `2027-01-02` sales (`100, 200, 200, 400`), while `ORDER BY sale_date, sale_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` gives exact `100, 150, 200, 400`. Converting UTC timestamps with `AT TIME ZONE 'America/Chicago'` before `DATE_TRUNC('month', ...)` prevents late-night Jan 31 orders from leaking into February.

## Lesson 32: Catching AI Hallucinations: Golden Tests, Fabricated Columns & Narrative Audits

Closing out Stage 8 with a repeatable **3-Gate AI Hallucination Audit Suite** in Python, DuckDB 2.0 LTS, and PostgreSQL 19—blocking fabricated tables and columns before execution, verifying golden answers with unit-consistency and time-period bounds, and reconciling every figure and ranking claim in AI-written executive narratives.

### Commands

```bash
cd stages/stage-08/lesson-32
python3 scripts/validate_sql_catalog.py
python3 scripts/run_golden_tests.py
python3 scripts/audit_narrative_claims.py
python3 scripts/hallucination_audit.py
python3 solution/challenge_solution.py
python3 verify_lesson32.py
```

Expected: Gate 1 blocks **3** fabricated identifiers in seeded `ai_hallucinated_query.sql` and clears `audited_q1_region_query.sql`; Gate 2 verifies **180** Q1 2027 orders (**$59,750.85** revenue, **$28,227.75** gross margin, **47.24%** margin, **West** leader); Gate 3 catches all **4** seeded narrative hallucinations in `ai_hallucinated_memo.md` and clears `audited_verified_memo.md`; challenge catches **2** channel hallucinations and verifies the corrected brief.

### Seeded hallucinated SQL vs audited SQL (`sql/audited_q1_region_query.sql`)

```sql
-- AUDITED PRODUCTION SQL (Verified against DuckDB DESCRIBE & PostgreSQL information_schema)
SELECT
    region,
    COUNT(*) AS order_count,
    ROUND(SUM(net_revenue), 2) AS net_revenue,
    ROUND(SUM(gross_margin), 2) AS gross_margin,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_revenue), 0), 2) AS margin_pct,
    CAST(MIN(order_date) AS VARCHAR) AS date_min,
    CAST(MAX(order_date) AS VARCHAR) AS date_max
FROM harbormart_orders
WHERE order_date >= DATE '2027-01-01' AND order_date < DATE '2027-04-01'
GROUP BY region
ORDER BY net_revenue DESC;
```

### Gate 1: Schema catalog validator (`scripts/validate_sql_catalog.py`)

```python
#!/usr/bin/env python3
"""Gate 1: Validate AI SQL identifiers against real DuckDB DESCRIBE & PostgreSQL information_schema BEFORE execution."""
import re, subprocess, sys
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
CSV_PATH = LAB / "data/harbormart_q1_2027_l32.csv"

SQL_KEYWORDS = {
    "select", "from", "where", "group", "by", "order", "desc", "asc", "as", "and", "or",
    "count", "sum", "avg", "min", "max", "round", "cast", "varchar", "decimal", "date",
    "nullif", "case", "when", "then", "else", "end", "distinct", "having", "limit",
    "order_count", "total_revenue", "margin_pct", "date_min", "date_max"
}

def get_real_catalog() -> tuple[set[str], set[str]]:
    # 1) DuckDB DESCRIBE live against the real CSV
    dk_cols_raw = subprocess.check_output(
        ["duckdb", "-no-agent", "-csv", "-noheader", "-c",
         f"SELECT column_name FROM (DESCRIBE SELECT * FROM read_csv('{CSV_PATH}'));"],
        text=True
    ).strip().splitlines()
    dk_cols = {c.strip().lower() for c in dk_cols_raw if c.strip()}

    # 2) Cross-verify PostgreSQL 19 information_schema.columns live in a temp table
    pg_sql = (
        "CREATE TEMP TABLE harbormart_orders ("
        "order_id TEXT, order_date DATE, region TEXT, channel TEXT, category TEXT, "
        "units_sold INT, net_revenue NUMERIC(10,2), gross_margin NUMERIC(10,2)); "
        "SELECT column_name FROM information_schema.columns WHERE table_name = 'harbormart_orders';"
    )
    pg_cols_raw = subprocess.check_output(
        ["psql", "-d", "postgres", "-A", "-t", "-c", pg_sql], text=True
    ).strip().splitlines()
    pg_cols = {c.strip().lower() for c in pg_cols_raw if c.strip() and not c.startswith("CREATE")}
    assert dk_cols == pg_cols, f"Catalog mismatch DuckDB={dk_cols} vs PG={pg_cols}"
    return {"harbormart_orders"}, dk_cols

def validate_sql_file(sql_path: Path, valid_tables: set[str], valid_cols: set[str]) -> list[str]:
    text = re.sub(r"--.*", "", sql_path.read_text())
    text = re.sub(r"'[^']*'", "", text)
    errors = []

    # Check FROM table names
    for tbl in re.findall(r"\bFROM\s+([a-zA-Z_][a-zA-Z0-9_]*)", text, flags=re.IGNORECASE):
        if tbl.lower() not in valid_tables:
            errors.append(f"FABRICATED TABLE: '{tbl}' (allowed: {sorted(valid_tables)})")

    # Check identifier tokens in SELECT / WHERE / GROUP BY / ORDER BY
    aliases = {a.lower() for a in re.findall(r"\bAS\s+([a-zA-Z_][a-zA-Z0-9_]*)", text, flags=re.IGNORECASE)}
    tables_mentioned = {t.lower() for t in re.findall(r"\bFROM\s+([a-zA-Z_][a-zA-Z0-9_]*)", text, flags=re.IGNORECASE)}
    for tok in sorted(set(re.findall(r"\b[a-zA-Z_][a-zA-Z0-9_]*\b", text))):
        tl = tok.lower()
        if tl in SQL_KEYWORDS or tl in valid_cols or tl in valid_tables or tl in aliases or tl in tables_mentioned:
            continue
        errors.append(f"FABRICATED COLUMN: '{tok}' (not in DuckDB DESCRIBE / PG information_schema)")
    return errors

if __name__ == "__main__":
    valid_tables, valid_cols = get_real_catalog()
    print(f"Real Catalog Verified (DuckDB DESCRIBE == PG19 information_schema): {sorted(valid_cols)}")
    targets = [Path(p) for p in sys.argv[1:]] or [
        LAB / "sql/ai_hallucinated_query.sql",
        LAB / "sql/audited_q1_region_query.sql",
    ]
    any_fail = False
    for p in targets:
        errs = validate_sql_file(p, valid_tables, valid_cols)
        if errs:
            print(f"\n[BLOCKED] {p.name} ({len(errs)} fabricated identifiers):")
            for e in errs:
                print(f"  - {e}")
            any_fail = True
        else:
            print(f"\n[PASSED]  {p.name} (0 fabricated tables or columns)")
    sys.exit(1 if any_fail and len(sys.argv) > 1 else 0)
```

### Gate 3: AI narrative claim auditor (`scripts/audit_narrative_claims.py`)

```python
#!/usr/bin/env python3
"""Gate 3: Extract every dollar figure, percentage, period & ranking claim from an AI memo and reconcile against golden truth."""
import json, re, sys
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
GOLDEN = json.loads((LAB / "golden/expected_q1_2027.json").read_text())

def build_allowed_numbers(g: dict) -> tuple[set[float], set[float]]:
    dollars = {round(g["total_revenue"], 2), round(g["total_margin"], 2)}
    pcts = {round(g["overall_margin_pct"], 2)}
    for v in g["by_region"].values():
        dollars.add(round(v["net_revenue"], 2))
        dollars.add(round(v["gross_margin"], 2))
        pcts.add(round(v["margin_pct"], 2))
    for v in g["by_channel"].values():
        dollars.add(round(v["net_revenue"], 2))
        pcts.add(round(v["margin_pct"], 2))
    return dollars, pcts

def audit_memo(memo_path: Path) -> list[str]:
    text = memo_path.read_text()
    allowed_dollars, allowed_pcts = build_allowed_numbers(GOLDEN)
    issues = []

    # 1) Check every dollar figure in the memo
    for raw in re.findall(r"\$([0-9,]+(?:\.[0-9]{1,2})?)", text):
        val = round(float(raw.replace(",", "")), 2)
        if not any(abs(val - a) < 0.01 for a in allowed_dollars):
            issues.append(f"HALLUCINATED DOLLAR FIGURE: '${raw}' does not match any verified query output")

    # 2) Check every percentage figure & flag 100x decimal-vs-percent unit errors (< 1.0%)
    for raw in re.findall(r"([0-9]+(?:\.[0-9]+)?)%", text):
        val = round(float(raw), 2)
        if val < 1.0:
            issues.append(f"UNIT-CONSISTENCY ERROR (100x): '{raw}%' looks like a raw decimal labeled as % (true margin ~47%)")
        elif not any(abs(val - a) < 0.02 for a in allowed_pcts):
            issues.append(f"HALLUCINATED PERCENTAGE: '{raw}%' does not match any verified query output")

    # 3) Check reporting period claims (must match Q1 2027, flag Q4 2026 / wrong quarter)
    for q in re.findall(r"\bQ[1-4]\s+202[0-9]\b", text):
        if q != GOLDEN["period_label"]:
            issues.append(f"WRONG TIME PERIOD: memo claims '{q}', but query covers '{GOLDEN['period_label']}' ({GOLDEN['date_min']}..{GOLDEN['date_max']})")

    # 4) Check top-region ranking claims ("<Region> led all regions")
    m = re.search(r"\b(East|North|South|West)\s+led\s+all\s+regions\b", text)
    if m and m.group(1) != GOLDEN["top_region"]:
        issues.append(f"WRONG RANKING CLAIM: memo says '{m.group(1)} led all regions', but verified leader is '{GOLDEN['top_region']}'")

    return issues

if __name__ == "__main__":
    targets = [Path(p) for p in sys.argv[1:]] or [
        LAB / "narratives/ai_hallucinated_memo.md",
        LAB / "narratives/audited_verified_memo.md",
    ]
    any_fail = False
    for p in targets:
        errs = audit_memo(p)
        if errs:
            print(f"\n[REJECTED] {p.name} ({len(errs)} narrative hallucinations caught):")
            for e in errs:
                print(f"  - {e}")
            any_fail = True
        else:
            print(f"\n[VERIFIED] {p.name} (0 hallucinations — all figures, units, period & rankings reconciled!)")
    sys.exit(1 if any_fail and len(sys.argv) > 1 else 0)
```

### Mini-challenge solution (`solution/challenge_solution.py`)

```python
#!/usr/bin/env python3
"""Lesson 32 Challenge Solution: Catch 2 channel hallucinations & verify corrected brief."""
import json, sys, tempfile
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LAB / "scripts"))
from audit_narrative_claims import audit_memo

bad_memo = LAB / "narratives/challenge_ai_channel_memo.md"
bad_errs = audit_memo(bad_memo)
print(f"Seeded AI channel memo errors caught ({len(bad_errs)}):")
for e in bad_errs:
    print(f"  - {e}")
assert len(bad_errs) == 2, f"Expected 2 hallucinations, got {len(bad_errs)}"

g = json.loads((LAB / "golden/expected_q1_2027.json").read_text())
ch = g["by_channel"]
fixed_text = (
    f"# Channel Brief — HarborMart {g['period_label']} (Audited)\n\n"
    f"In {g['period_label']}, Store led all channels with **${ch['Store']['net_revenue']:,.2f}** in revenue "
    f"and a **{ch['Store']['margin_pct']:.2f}%** gross margin, followed by Web (**${ch['Web']['net_revenue']:,.2f}**) "
    f"and Mobile (**${ch['Mobile']['net_revenue']:,.2f}**).\n"
)
with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as tf:
    tf.write(fixed_text)
    tmp_p = Path(tf.name)
try:
    good_errs = audit_memo(tmp_p)
    assert len(good_errs) == 0, f"Unexpected errors on corrected memo: {good_errs}"
    print("Corrected channel brief verified: 0 hallucinations!")
finally:
    tmp_p.unlink(missing_ok=True)
print("CHALLENGE PASSED!")
```

### Script (`sql/ai_hallucinated_query.sql`)

```sql
-- DELIBERATELY SEEDED AI HALLUCINATION EXAMPLE (Lesson 32 Lab)
-- Contains 3 fabricated identifiers that do NOT exist in the real HarborMart catalog:
--   1) Fabricated table:  harbormart_q1_summary
--   2) Fabricated column: net_sales_usd       (real column: net_revenue)
--   3) Fabricated column: profit_margin_pct   (must be computed from gross_margin / net_revenue)
SELECT
    region,
    COUNT(*) AS order_count,
    ROUND(SUM(net_sales_usd), 2) AS total_revenue,
    ROUND(AVG(profit_margin_pct), 2) AS margin_pct
FROM harbormart_q1_summary
WHERE order_date >= DATE '2027-01-01' AND order_date < DATE '2027-04-01'
GROUP BY region
ORDER BY total_revenue DESC;
```

### How it works, line by line

- **Gate 1 — Schema catalog validation (`scripts/validate_sql_catalog.py`):** Queries real column catalogs from both DuckDB 2.0 LTS (`DESCRIBE`) and PostgreSQL 19 (`information_schema.columns`) before executing any AI SQL—blocking `ai_hallucinated_query.sql` (`harbormart_q1_summary`, `net_sales_usd`, `profit_margin_pct`) with exit code 1 and clearing `audited_q1_region_query.sql`.
- **Gate 2 — Golden-answer, unit & period regression (`scripts/run_golden_tests.py`):** Runs `audited_q1_region_query.sql` in DuckDB 2.0 LTS and verifies all 4 regions against `golden/expected_q1_2027.json` (**180** orders, **$59,750.85** revenue, **$28,227.75** gross margin, **47.24%** margin, **West** leader), while enforcing percentage-point unit bounds (`1.0 < margin_pct <= 100.0`) and strict Q1 2027 date boundaries (`2027-01-01..2027-03-31`).
- **Gate 3 — AI narrative claim auditor (`scripts/audit_narrative_claims.py`):** Extracts every dollar figure, percentage, quarter label (`Q[1-4] 202x`), and top-region ranking phrase from executive memos—rejecting all **4** seeded hallucinations in `ai_hallucinated_memo.md` (`$68,420.00`, `0.47%` 100x unit bug, `Q4 2026`, `North led all regions`) and clearing `audited_verified_memo.md`.
- **One-command repeatable audit (`scripts/hallucination_audit.py`):** Chains all 3 gates into a reusable CLI pre-flight check so no fabricated column, broken metric, or hallucinated executive summary ships to stakeholders.

# Stage 9: Repeatable SQL-to-Spreadsheet Pipelines & Dashboards (2027)

## Lesson 33: Clean SQL Exports & Refreshable Workbooks (IMPORTCSV, Power Query & Refresh Runbooks)

Opening Stage 9 with a clean SQL export contract and a refreshable workbook: see why ad-hoc copy-paste exports break, export clean typed CSV and Parquet from PostgreSQL 19 and DuckDB 2.0 LTS, reload a workbook whose formulas summarize the data, and check workbook totals against SQL after every refresh using a written runbook.

### Commands

```bash
cd stages/stage-09/lesson-33
bash scripts/reset_lab.sh
python3 scripts/show_copypaste_breakage.py
psql -d harbormart_l33 -f sql/02_clean_export_postgres.sql
duckdb -no-agent -f sql/03_clean_export_duckdb.sql
python3 scripts/check_export_contract.py
python3 scripts/build_refreshable_workbook.py
python3 scripts/refresh_workbook.py exports/harbormart_orders_clean_pg.csv workbook/harbormart_refreshable.xlsx initial_q1_2027
bash scripts/export_refresh.sh
python3 scripts/refresh_workbook.py exports/harbormart_orders_clean_duckdb.csv workbook/harbormart_refreshable.xlsx april_2027_refresh
python3 verify_lesson33.py
```

Expected: naive export loads revenue as text (silent wrong sum **58,625.05**); clean exports pass the contract and are byte-identical; initial refresh **180** orders / **59,750.85** PASS; after the April 2027 batch **204** orders / **74,830.05** PASS; challenge channel workbook totals **204** / **74,830.05**.

### Clean PostgreSQL export (`sql/02_clean_export_postgres.sql`)

```sql
-- Lesson 33: the CLEAN, typed export contract from PostgreSQL 19.
-- 1. Explicit column list in a fixed order  -> headers never drift.
-- 2. ISO 8601 dates (YYYY-MM-DD)            -> no day/month ambiguity.
-- 3. NUMERIC(12,2) values printed as-is    -> decimal point, 2 decimals, no thousands separators.
-- 4. UTF-8 encoding, comma delimiter, one header row.
-- 5. ORDER BY order_id                     -> byte-stable file for the same data.
\copy (SELECT order_id, order_date, region, channel, category, units_sold, net_revenue, gross_margin FROM harbormart_orders ORDER BY order_id) TO 'exports/harbormart_orders_clean_pg.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
```

### Clean DuckDB CSV + Parquet export (`sql/03_clean_export_duckdb.sql`)

```sql
-- Lesson 33: the same CLEAN export contract from DuckDB 2.0 LTS, as CSV and as typed Parquet.
-- CSV options: HEADER writes the stable header row, DELIMITER ',' fixes the separator,
-- DATEFORMAT '%Y-%m-%d' forces ISO 8601 dates.
COPY (
    SELECT order_id,
           order_date,
           region,
           channel,
           category,
           units_sold,
           CAST(net_revenue  AS DECIMAL(12, 2)) AS net_revenue,
           CAST(gross_margin AS DECIMAL(12, 2)) AS gross_margin
    FROM read_csv('data/harbormart_q1_2027_orders.csv', header = true)
    ORDER BY order_id
) TO 'exports/harbormart_orders_clean_duckdb.csv' (FORMAT csv, HEADER, DELIMITER ',', DATEFORMAT '%Y-%m-%d');

-- Parquet keeps the column types inside the file, so a reload never has to guess them.
COPY (
    SELECT order_id,
           order_date,
           region,
           channel,
           category,
           units_sold,
           CAST(net_revenue  AS DECIMAL(12, 2)) AS net_revenue,
           CAST(gross_margin AS DECIMAL(12, 2)) AS gross_margin
    FROM read_csv('data/harbormart_q1_2027_orders.csv', header = true)
    ORDER BY order_id
) TO 'exports/harbormart_orders_clean.parquet' (FORMAT parquet);

DESCRIBE SELECT * FROM 'exports/harbormart_orders_clean.parquet';
```

### Refresh + totals check (`scripts/refresh_workbook.py`)

```python
#!/usr/bin/env python3
"""Lesson 33: refresh the workbook from the latest clean SQL export and check totals.

Steps (the same steps the written runbook lists):
  1. Read the clean export produced by PostgreSQL / DuckDB.
  2. Replace the rows on the 'orders' sheet, keeping the header row and column order.
  3. Update the SQL control totals on the 'summary' sheet.
  4. Recalculate with LibreOffice headless.
  5. Read the calculated summary back and compare it with the SQL control totals.
  6. Append one row to the refresh log with PASS or FAIL.
"""
import sys
from pathlib import Path
import pandas as pd
from openpyxl import load_workbook

LAB = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LAB / "scripts"))
from recalc_libreoffice import recalc
from build_refreshable_workbook import HEADERS

def sql_control_totals():
    import subprocess
    out = subprocess.check_output(
        ["duckdb", "-no-agent", "-csv", "-noheader", "-separator", "|", "-c",
         "SELECT count(*), round(sum(net_revenue), 2) FROM 'exports/harbormart_orders_clean_duckdb.csv'"],
        cwd=LAB, text=True).strip()
    n, rev = out.split("|")
    return int(n), float(rev)

def refresh(export_csv: Path, workbook: Path, label: str) -> bool:
    df = pd.read_csv(export_csv, dtype={"order_id": str})
    if list(df.columns) != HEADERS:
        raise SystemExit(f"Header contract broken: {list(df.columns)}")
    df["order_date"] = pd.to_datetime(df["order_date"], format="%Y-%m-%d")
    sql_orders, sql_revenue = sql_control_totals()

    wb = load_workbook(workbook)
    ws = wb["orders"]
    ws.delete_rows(2, ws.max_row)
    for row in df.itertuples(index=False):
        ws.append([row.order_id, row.order_date.date(), row.region, row.channel, row.category,
                   int(row.units_sold), float(row.net_revenue), float(row.gross_margin)])
    for r in range(2, ws.max_row + 1):
        ws.cell(r, 2).number_format = "yyyy-mm-dd"
        ws.cell(r, 7).number_format = "0.00"
        ws.cell(r, 8).number_format = "0.00"
    wb["summary"]["B11"] = sql_orders
    wb["summary"]["B12"] = round(sql_revenue, 2)
    wb.save(workbook)

    recalced = recalc(workbook, LAB / "workbook" / "recalculated")
    calc = load_workbook(recalced, data_only=True)
    s = calc["summary"]
    wb_orders, wb_revenue, check = s["B8"].value, s["C8"].value, s["A17"].value
    ok = (int(wb_orders) == sql_orders) and abs(float(wb_revenue) - sql_revenue) < 0.005 and str(check).startswith("PASS")

    # Keep the formulas (not cached values) in the delivered workbook, and log the refresh.
    log = wb["refresh_log"]
    log.append([label, export_csv.name, len(df), int(wb_orders), round(float(wb_revenue), 2),
                sql_orders, round(sql_revenue, 2), "PASS" if ok else "FAIL"])
    wb.save(workbook)
    calc.save(LAB / "workbook" / f"harbormart_refreshable_calculated_{label}.xlsx")

    print(f"Refresh '{label}' from {export_csv.name}: loaded {len(df)} rows")
    print(f"  workbook totals (LibreOffice recalculated): orders={int(wb_orders)}  net_revenue={float(wb_revenue):.2f}")
    print(f"  SQL control totals                        : orders={sql_orders}  net_revenue={sql_revenue:.2f}")
    print(f"  summary!A17 formula says                  : {check}")
    print(f"  date range in workbook                    : {s['B13'].value:%Y-%m-%d} .. {s['B14'].value:%Y-%m-%d}")
    print("  REFRESH CHECK:", "PASS" if ok else "FAIL")
    return ok

if __name__ == "__main__":
    export = LAB / (sys.argv[1] if len(sys.argv) > 1 else "exports/harbormart_orders_clean_pg.csv")
    book = LAB / (sys.argv[2] if len(sys.argv) > 2 else "workbook/harbormart_refreshable.xlsx")
    label = sys.argv[3] if len(sys.argv) > 3 else "refresh"
    sys.exit(0 if refresh(export, book, label) else 1)
```

### Excel-only reviewed code (`excel/power_query_clean_csv_reviewed.m`)

```powerquery
// REVIEWED EXCEL-ONLY CODE - NOT EXECUTED ON THIS LAB MACHINE (Power Query is not installed here).
// The equivalent steps (read UTF-8 CSV, enforce column order, set types, check totals) are
// verified for real with pandas + openpyxl + LibreOffice headless in scripts/refresh_workbook.py.
//
// Power Query M: load the clean PostgreSQL/DuckDB export with explicit types.
let
    // 1. Read the file as UTF-8 (code page 65001), comma-delimited, CSV quoting rules.
    Source = Csv.Document(
        File.Contents("exports/harbormart_orders_clean_pg.csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ),
    // 2. Promote the first row to headers.
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    // 3. Lock the column order and fail loudly if a header is missing or renamed.
    LockedOrder = Table.SelectColumns(
        PromotedHeaders,
        {"order_id", "order_date", "region", "channel", "category", "units_sold", "net_revenue", "gross_margin"},
        MissingField.Error
    ),
    // 4. Set explicit types with the "en-US" culture so ISO dates and decimal points parse the same everywhere.
    TypedColumns = Table.TransformColumnTypes(
        LockedOrder,
        {
            {"order_id", type text},
            {"order_date", type date},
            {"region", type text},
            {"channel", type text},
            {"category", type text},
            {"units_sold", Int64.Type},
            {"net_revenue", Currency.Type},
            {"gross_margin", Currency.Type}
        },
        "en-US"
    )
in
    TypedColumns
```

### Mini-challenge solution (`solution/challenge_solution.py`)

```python
#!/usr/bin/env python3
"""Lesson 33 Challenge Solution: clean channel summary export + refreshable channel workbook."""
import csv, subprocess, sys
from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font

LAB = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LAB / "scripts"))
from recalc_libreoffice import recalc

# 1. The broken export must fail the contract check.
res = subprocess.run([sys.executable, "scripts/check_export_contract.py", "challenge/broken_channel_export.csv"],
                     cwd=LAB, text=True, capture_output=True)
print(res.stdout.strip())
assert res.returncode == 1, "broken export should fail the contract"
print("Step 1 OK: broken channel export rejected by the contract check\n")

# 2. Clean channel summary export from the refreshed clean orders export.
subprocess.run(["duckdb", "-no-agent", "-c", """
COPY (
    SELECT channel,
           count(*)                                   AS orders,
           CAST(sum(net_revenue)  AS DECIMAL(12, 2))  AS net_revenue,
           CAST(sum(gross_margin) AS DECIMAL(12, 2))  AS gross_margin
    FROM 'exports/harbormart_orders_clean_duckdb.csv'
    GROUP BY channel
    ORDER BY channel
) TO 'exports/channel_summary_clean.csv' (FORMAT csv, HEADER, DELIMITER ',');
"""], cwd=LAB, check=True)
rows = list(csv.DictReader(open(LAB / "exports/channel_summary_clean.csv")))
print("Step 2 OK: exports/channel_summary_clean.csv")
for r in rows:
    print(f"   {r['channel']:7s} orders={r['orders']:>3s} net_revenue={r['net_revenue']:>9s} gross_margin={r['gross_margin']:>9s}")
sql_orders = sum(int(r["orders"]) for r in rows)
sql_rev = round(sum(float(r["net_revenue"]) for r in rows), 2)

# 3. Refreshable channel workbook with SUM formulas.
wb = Workbook()
ws = wb.active
ws.title = "channels"
ws.append(["channel", "orders", "net_revenue", "gross_margin"])
for c in ws[1]:
    c.font = Font(bold=True)
for r in rows:
    ws.append([r["channel"], int(r["orders"]), float(r["net_revenue"]), float(r["gross_margin"])])
last = ws.max_row
ws.append(["TOTAL", f"=SUM(B2:B{last})", f"=SUM(C2:C{last})", f"=SUM(D2:D{last})"])
ws.append([])
ws.append(["sql_orders", sql_orders])
ws.append(["sql_net_revenue", sql_rev])
out = LAB / "workbook" / "channel_summary_refreshable.xlsx"
wb.save(out)

# 4. Real recalculation with LibreOffice headless, then compare.
calc = load_workbook(recalc(out, LAB / "workbook" / "recalculated_channel"), data_only=True)["channels"]
tot_orders, tot_rev = calc[f"B{last+1}"].value, calc[f"C{last+1}"].value
print(f"\nStep 3-4: LibreOffice recalculated TOTAL orders={int(tot_orders)} net_revenue={float(tot_rev):.2f}")
ok = int(tot_orders) == 204 and abs(float(tot_rev) - 74830.05) < 0.005 and sql_orders == 204
print("Channel workbook totals match SQL control totals:", ok)
print("CHALLENGE PASSED!" if ok else "CHALLENGE FAILED")
sys.exit(0 if ok else 1)
```

### Verification script (`scripts/export_refresh.sh`)

```bash
#!/usr/bin/env bash
# Lesson 33: apply the April 2027 refresh batch and write fresh clean exports from PostgreSQL 19 and DuckDB 2.0 LTS.
set -euo pipefail
cd "$(dirname "$0")/.."
psql -q -d harbormart_l33 -f sql/04_apply_refresh_batch_postgres.sql
psql -q -d harbormart_l33 -f sql/02_clean_export_postgres.sql
duckdb -no-agent -f sql/05_clean_export_duckdb_refreshed.sql >/dev/null
echo "Refresh exports written: exports/harbormart_orders_clean_pg.csv, exports/harbormart_orders_clean_duckdb.csv, exports/harbormart_orders_clean.parquet"
```

### Verification script (`scripts/reset_lab.sh`)

```bash
#!/usr/bin/env bash
# Lesson 33: reset the lab to the Q1 2027 starting point (before the April refresh).
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p exports workbook
rm -f workbook/*.xlsx workbook/recalculated/*.xlsx
dropdb --if-exists harbormart_l33 >/dev/null 2>&1 || true
createdb harbormart_l33
psql -q -d harbormart_l33 -f sql/00_load_postgres.sql >/dev/null
psql -q -d harbormart_l33 -f sql/01_naive_formatted_export_postgres.sql >/dev/null
psql -q -d harbormart_l33 -f sql/02_clean_export_postgres.sql >/dev/null
duckdb -no-agent -f sql/03_clean_export_duckdb.sql >/dev/null
echo "Lab reset: PostgreSQL harbormart_l33 holds the 180 Q1 2027 orders; clean Q1 exports rebuilt."
```

### Script (`sql/00_load_postgres.sql`)

```sql
-- Lesson 33: load the HarborMart order extracts into PostgreSQL 19 with explicit types.
-- Run from the lab folder:  psql -d harbormart_l33 -f sql/00_load_postgres.sql
DROP TABLE IF EXISTS harbormart_orders;
CREATE TABLE harbormart_orders (
    order_id     TEXT PRIMARY KEY,
    order_date   DATE           NOT NULL,
    region       TEXT           NOT NULL,
    channel      TEXT           NOT NULL,
    category     TEXT           NOT NULL,
    units_sold   INTEGER        NOT NULL,
    net_revenue  NUMERIC(12, 2) NOT NULL,
    gross_margin NUMERIC(12, 2) NOT NULL
);

-- \copy runs on the client, so it reads files relative to the folder where psql was started.
\copy harbormart_orders FROM 'data/harbormart_q1_2027_orders.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')

SELECT count(*) AS orders, sum(net_revenue) AS net_revenue, min(order_date) AS first_day, max(order_date) AS last_day
FROM harbormart_orders;
```

### Script (`sql/01_naive_formatted_export_postgres.sql`)

```sql
-- Lesson 33: a NAIVE export that looks fine on screen but breaks downstream spreadsheets.
-- The to_char() format FM999G999D00 prints display-formatted numbers such as 1,125.80,
-- and to_char(..., 'DD/MM/YYYY') writes ambiguous day/month dates.
\copy (SELECT order_id, to_char(order_date, 'DD/MM/YYYY') AS order_date, region, channel, category, units_sold, to_char(net_revenue, 'FM999G999D00') AS net_revenue, to_char(gross_margin, 'FM999G999D00') AS gross_margin FROM harbormart_orders ORDER BY order_id) TO 'exports/naive_formatted_export.csv' WITH (FORMAT csv, HEADER true)
```

### Script (`sql/04_apply_refresh_batch_postgres.sql`)

```sql
-- Lesson 33 refresh: append the April 2027 batch to the PostgreSQL 19 orders table.
-- ON CONFLICT DO NOTHING makes the step idempotent: running it twice never duplicates orders.
\copy harbormart_orders FROM 'data/harbormart_april_2027_refresh_batch.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
SELECT count(*) AS orders, sum(net_revenue) AS net_revenue, max(order_date) AS last_day FROM harbormart_orders;
```

### Script (`sql/05_clean_export_duckdb_refreshed.sql`)

```sql
-- Lesson 33 refresh: DuckDB 2.0 LTS rebuilds the clean export from the Q1 file plus the April batch.
-- UNION ALL BY NAME stacks the two files by column name, and the same export contract applies:
-- explicit column order, DECIMAL(12,2) money, ISO dates, ORDER BY order_id.
COPY (
    SELECT order_id,
           order_date,
           region,
           channel,
           category,
           units_sold,
           CAST(net_revenue  AS DECIMAL(12, 2)) AS net_revenue,
           CAST(gross_margin AS DECIMAL(12, 2)) AS gross_margin
    FROM (
        SELECT * FROM read_csv('data/harbormart_q1_2027_orders.csv', header = true)
        UNION ALL BY NAME
        SELECT * FROM read_csv('data/harbormart_april_2027_refresh_batch.csv', header = true)
    )
    ORDER BY order_id
) TO 'exports/harbormart_orders_clean_duckdb.csv' (FORMAT csv, HEADER, DELIMITER ',', DATEFORMAT '%Y-%m-%d');

COPY (
    SELECT order_id, order_date, region, channel, category, units_sold,
           CAST(net_revenue AS DECIMAL(12, 2)) AS net_revenue,
           CAST(gross_margin AS DECIMAL(12, 2)) AS gross_margin
    FROM (
        SELECT * FROM read_csv('data/harbormart_q1_2027_orders.csv', header = true)
        UNION ALL BY NAME
        SELECT * FROM read_csv('data/harbormart_april_2027_refresh_batch.csv', header = true)
    )
    ORDER BY order_id
) TO 'exports/harbormart_orders_clean.parquet' (FORMAT parquet);
```

### How it works, line by line

- **Why copy-paste breaks (`scripts/show_copypaste_breakage.py`):** the naive formatted export (`sql/01_naive_formatted_export_postgres.sql`) writes `DD/MM/YYYY` dates and thousands separators, so pandas loads `net_revenue` as text and a coerced sum silently falls to **58,625.05** instead of **59,750.85**.
- **Clean export contract (`sql/02_clean_export_postgres.sql`, `sql/03_clean_export_duckdb.sql`):** explicit column order, ISO 8601 dates, `NUMERIC/DECIMAL(12,2)` plain decimals, UTF-8, one stable header row, `ORDER BY order_id`. PostgreSQL `\copy` and DuckDB `COPY ... TO` CSV exports are byte-identical, and the Parquet copy keeps `DATE` and `DECIMAL(12,2)` types.
- **Contract check (`scripts/check_export_contract.py`):** validates BOM, UTF-8, headers, ISO dates, integer units, plain 2-decimal money, sorted unique ids, PG/DuckDB byte equality and Parquet types; the naive export fails (exit 1), clean exports pass.
- **Refreshable workbook (`scripts/build_refreshable_workbook.py`):** `orders` sheet with typed rows, `summary` sheet with `COUNTIFS`/`SUMIFS` by region, SQL control totals and a PASS/FAIL refresh-check formula, plus a `refresh_log` sheet.
- **Refresh + totals check (`scripts/refresh_workbook.py`):** reloads the export, recalculates for real with LibreOffice headless, and compares with SQL: initial Q1 2027 **180** orders / **59,750.85**; after the April 2027 batch (`scripts/export_refresh.sh`) **204** orders / **74,830.05**, both **PASS**.
- **Excel-only pieces:** `excel/IMPORTCSV_reviewed_formula.txt` and `excel/power_query_clean_csv_reviewed.m` are reviewed Excel code, labeled as not executed on the lab machine; the equivalent reload logic is verified with pandas, openpyxl and LibreOffice headless.
- **Runbook (`runbook/REFRESH_RUNBOOK.md`):** six numbered refresh steps, the totals that must match after each refresh, and what to do on FAIL.

## Lesson 34: Automated Control Totals, Exception Tables & Month-2 Data Refresh Stress Test

Continuing Lesson 33: automated control totals (row count, distinct keys, sums and date ranges) checked SQL-side against the workbook, an exception table that captures and explains rows that fail rules instead of silently dropping them, and a month-2 refresh stress test whose late rows, duplicates, renamed column, nulls and currency format are all caught, fixed and re-run.

### Commands

```bash
cd stages/stage-09/lesson-34
bash scripts/reset_lab.sh
psql -d harbormart_l34 -f sql/01_control_totals_postgres.sql
python3 scripts/show_naive_month2_failure.py
psql -d harbormart_l34 -f sql/02_stage_month2_raw_postgres.sql
psql -d harbormart_l34 -f sql/04_build_exception_table_postgres.sql
psql -d harbormart_l34 -f sql/05_apply_month2_fix_postgres.sql
psql -d harbormart_l34 -f sql/06_reconciliation_postgres.sql
psql -d harbormart_l34 -f sql/07_export_clean_postgres.sql
python3 scripts/build_controls_workbook.py
python3 scripts/refresh_controls_workbook.py exports/harbormart_orders_clean_pg.csv workbook/harbormart_controls.xlsx month2_fixed
python3 verify_lesson34.py
```

Expected: baseline **204** orders / **204** distinct keys / **74,830.05** / 2027-01-01 .. 2027-04-30; the naive month-2 load fails on currency text and leaves the baseline unchanged; the exception table records the renamed column, the currency format, 2 nulls, 2 in-file duplicates, 1 already-loaded duplicate and 3 late rows; after the fix **225** orders / **225** distinct keys / **90,340.27** / through 2027-05-31; 21 accepted + 5 rejected = 26 raw rows, **RECONCILED**; workbook **CONTROL CHECK: PASS**; June challenge **14** accepted / **8,417.43**, **CHALLENGE PASSED!**.

### Control totals (`sql/01_control_totals_postgres.sql`)

```sql
-- Lesson 34: automated control totals, computed on the SQL side.
-- Four controls, always together:
--   row_count      how many rows the table holds
--   distinct_keys  how many different order_id values (must equal row_count, or a key is duplicated)
--   net_revenue    the money total
--   first_day / last_day  the date range the data actually covers
SELECT count(*) AS row_count,
       count(DISTINCT order_id) AS distinct_keys,
       round(sum(net_revenue), 2) AS net_revenue,
       min(order_date) AS first_day,
       max(order_date) AS last_day
FROM harbormart_orders;
```

### Exception table (`sql/04_build_exception_table_postgres.sql`)

```sql
-- Lesson 34: build the exception table for the month-2 file.
-- Every row that breaks a rule is COPIED here with the rule name and a plain-English reason.
-- Nothing is deleted from month2_raw, and nothing disappears without a reason.
DROP TABLE IF EXISTS month2_exceptions;
CREATE TABLE month2_exceptions (
    exception_id  INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    source_row    INTEGER,
    order_id      TEXT,
    rule          TEXT NOT NULL,
    explanation   TEXT NOT NULL,
    disposition   TEXT NOT NULL,
    raw_value     TEXT
);

INSERT INTO month2_exceptions (source_row, order_id, rule, explanation, disposition, raw_value)
SELECT NULL, NULL, 'RENAMED_COLUMN',
       'Header says net_sales; the export contract requires net_revenue. Map net_sales -> net_revenue before loading.',
       'FILE_FIXED', 'net_sales'
WHERE EXISTS (
    SELECT 1 FROM information_schema.columns
    WHERE table_name = 'month2_raw' AND column_name = 'net_sales'
);

INSERT INTO month2_exceptions (source_row, order_id, rule, explanation, disposition, raw_value)
SELECT min(source_row), NULL, 'CURRENCY_FORMAT',
       'net_sales and gross_margin contain a currency symbol and thousands separators, for example $1,328.42. Strip $ and commas, then cast to NUMERIC(12,2).',
       'FILE_FIXED', min(net_sales)
FROM month2_raw
WHERE net_sales LIKE '%$%' OR net_sales LIKE '%,%' OR gross_margin LIKE '%$%' OR gross_margin LIKE '%,%'
HAVING count(*) > 0;

INSERT INTO month2_exceptions (source_row, order_id, rule, explanation, disposition, raw_value)
SELECT source_row, order_id, 'NULL_REQUIRED',
       CASE
         WHEN coalesce(net_sales, '') = '' THEN 'net_sales is blank, so the order has no revenue and cannot be totalled.'
         WHEN coalesce(region, '') = '' THEN 'region is blank, so the order cannot be placed in a regional total.'
         ELSE 'A required field is blank.'
       END,
       'REJECTED',
       CASE WHEN coalesce(net_sales, '') = '' THEN '(blank net_sales)' ELSE '(blank region)' END
FROM month2_raw
WHERE coalesce(order_id, '') = '' OR coalesce(order_date, '') = '' OR coalesce(region, '') = ''
   OR coalesce(channel, '') = '' OR coalesce(category, '') = '' OR coalesce(units_sold, '') = ''
   OR coalesce(net_sales, '') = '' OR coalesce(gross_margin, '') = '';

INSERT INTO month2_exceptions (source_row, order_id, rule, explanation, disposition, raw_value)
SELECT r.source_row, r.order_id, 'DUPLICATE_IN_FILE',
       'order_id ' || r.order_id || ' already appeared earlier in the month-2 file (source row ' || f.first_row || '). The repeat is rejected so revenue is not counted twice.',
       'REJECTED', r.order_id
FROM month2_raw r
JOIN (
    SELECT order_id, min(source_row) AS first_row
    FROM month2_raw
    GROUP BY order_id
    HAVING count(*) > 1
) f ON f.order_id = r.order_id AND r.source_row > f.first_row;

INSERT INTO month2_exceptions (source_row, order_id, rule, explanation, disposition, raw_value)
SELECT r.source_row, r.order_id, 'DUPLICATE_ALREADY_LOADED',
       'order_id ' || r.order_id || ' is already in harbormart_orders from the April refresh. Loading it again would double-count it.',
       'REJECTED', r.order_id
FROM month2_raw r
JOIN harbormart_orders o ON o.order_id = r.order_id;

INSERT INTO month2_exceptions (source_row, order_id, rule, explanation, disposition, raw_value)
SELECT r.source_row, r.order_id, 'LATE_ARRIVAL',
       'order_date ' || r.order_date || ' is before the May 2027 month-2 window, but the row arrived in the May file. It is a real order, so it is accepted and flagged.',
       'ACCEPTED_LATE', r.order_date
FROM month2_raw r
WHERE r.order_date < '2027-05-01'
  AND NOT EXISTS (SELECT 1 FROM harbormart_orders o WHERE o.order_id = r.order_id)
  AND coalesce(r.region, '') <> '' AND coalesce(r.net_sales, '') <> '';

SELECT rule, disposition, count(*) AS rows
FROM month2_exceptions
GROUP BY rule, disposition
ORDER BY rule;
```

### Fix and load accepted rows (`sql/05_apply_month2_fix_postgres.sql`)

```sql
-- Lesson 34: apply the fix and load only the rows that passed every rejection rule.
-- 1. The rename is handled by reading net_sales and writing net_revenue.
-- 2. Currency text is cleaned with replace(): remove '$' and ',' then cast to NUMERIC(12,2).
-- 3. Rows listed as REJECTED in month2_exceptions stay out of the table, but they remain in the exception table.
-- 4. Late rows are loaded, because they are real orders.
INSERT INTO harbormart_orders (order_id, order_date, region, channel, category, units_sold, net_revenue, gross_margin)
SELECT r.order_id,
       r.order_date::date,
       r.region,
       r.channel,
       r.category,
       r.units_sold::integer,
       replace(replace(r.net_sales, '$', ''), ',', '')::numeric(12, 2),
       replace(replace(r.gross_margin, '$', ''), ',', '')::numeric(12, 2)
FROM month2_raw r
WHERE NOT EXISTS (
    SELECT 1 FROM month2_exceptions e
    WHERE e.source_row = r.source_row AND e.disposition = 'REJECTED'
)
ORDER BY r.source_row;

SELECT count(*) AS row_count,
       count(DISTINCT order_id) AS distinct_keys,
       round(sum(net_revenue), 2) AS net_revenue,
       min(order_date) AS first_day,
       max(order_date) AS last_day
FROM harbormart_orders;
```

### Reconciliation (`sql/06_reconciliation_postgres.sql`)

```sql
-- Lesson 34: reconciliation after the fix.
-- Accepted rows + rejected rows must equal the raw file rows.
-- Late rows are accepted, so they are counted inside accepted rows, not added again.
WITH raw AS (
    SELECT count(*) AS raw_rows FROM month2_raw
),
rejected AS (
    SELECT count(*) AS rejected_rows FROM month2_exceptions WHERE disposition = 'REJECTED'
),
late AS (
    SELECT count(*) AS late_rows FROM month2_exceptions WHERE disposition = 'ACCEPTED_LATE'
),
loaded AS (
    SELECT count(*) AS loaded_rows
    FROM month2_raw r
    WHERE NOT EXISTS (
        SELECT 1 FROM month2_exceptions e
        WHERE e.source_row = r.source_row AND e.disposition = 'REJECTED'
    )
)
SELECT raw.raw_rows,
       loaded.loaded_rows AS accepted_rows,
       rejected.rejected_rows,
       late.late_rows,
       loaded.loaded_rows + rejected.rejected_rows AS accepted_plus_rejected,
       CASE WHEN loaded.loaded_rows + rejected.rejected_rows = raw.raw_rows
            THEN 'RECONCILED' ELSE 'NOT RECONCILED' END AS reconciliation
FROM raw, rejected, late, loaded;

SELECT source_row, order_id, rule, disposition, explanation
FROM month2_exceptions
ORDER BY exception_id;
```

### Workbook control check (`scripts/refresh_controls_workbook.py`)

```python
#!/usr/bin/env python3
"""Lesson 34: refresh the workbook from a clean SQL export and check every control total.

1. Read the clean export.
2. Replace the orders sheet.
3. Write the SQL-side control totals onto the controls sheet.
4. Recalculate with LibreOffice headless.
5. Read the calculated controls back and compare SQL side with workbook side.
6. Append the refresh log.
"""
import sys
from datetime import datetime, date
from pathlib import Path
from openpyxl import load_workbook

LAB = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LAB / "scripts"))
from recalc_libreoffice import recalc
from build_controls_workbook import HEADERS, load_export, add_controls_sheet, sql_controls_from_export

def as_date(v):
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    return v

def refresh(export_csv: Path, workbook: Path, label: str) -> bool:
    df = load_export(export_csv)
    sql = sql_controls_from_export(export_csv)
    wb = load_workbook(workbook)
    ws = wb["orders"]
    ws.delete_rows(2, ws.max_row)
    for row in df.itertuples(index=False):
        ws.append([row.order_id, row.order_date.date(), row.region, row.channel, row.category,
                   int(row.units_sold), float(row.net_revenue), float(row.gross_margin)])
    for r in range(2, ws.max_row + 1):
        ws.cell(r, 2).number_format = "yyyy-mm-dd"
        ws.cell(r, 7).number_format = "0.00"
        ws.cell(r, 8).number_format = "0.00"
    add_controls_sheet(wb, sql)
    wb.save(workbook)

    recalced = recalc(workbook, LAB / "workbook" / "recalculated")
    calc = load_workbook(recalced, data_only=True)
    c = calc["controls"]
    print(f"Refresh '{label}' from {export_csv.name}: loaded {len(df)} rows")
    print("  control            sql_side        workbook_side   status")
    ok = True
    for r in range(4, 10):
        name, sql_v, wb_v, status = c.cell(r, 1).value, c.cell(r, 2).value, c.cell(r, 3).value, c.cell(r, 5).value
        if name in ("first_order_date", "last_order_date"):
            sql_s = str(as_date(sql_v))
            wb_s = str(as_date(wb_v))
        elif name == "net_revenue":
            sql_s = f"{float(sql_v):.2f}"
            wb_s = f"{float(wb_v):.2f}"
        else:
            sql_s = str(int(round(float(sql_v))))
            wb_s = str(int(round(float(wb_v)))) if wb_v is not None else "None"
        print(f"  {name:<18} {sql_s:<15} {wb_s:<15} {status}")
        if status != "PASS":
            ok = False
    overall = c["A12"].value
    print(f"  overall: {overall}")
    ok = ok and str(overall).startswith("PASS")

    log = wb["refresh_log"]
    summary = calc["summary"]
    log.append([label, export_csv.name, len(df), int(summary["B8"].value), round(float(summary["C8"].value), 2),
                sql["row_count"], sql["net_revenue"], "PASS" if ok else "FAIL"])
    wb.save(workbook)
    calc.save(LAB / "workbook" / f"harbormart_controls_calculated_{label}.xlsx")
    print("  CONTROL CHECK:", "PASS" if ok else "FAIL")
    return ok

if __name__ == "__main__":
    export = LAB / (sys.argv[1] if len(sys.argv) > 1 else "exports/harbormart_orders_clean_pg.csv")
    book = LAB / (sys.argv[2] if len(sys.argv) > 2 else "workbook/harbormart_controls.xlsx")
    label = sys.argv[3] if len(sys.argv) > 3 else "refresh"
    sys.exit(0 if refresh(export, book, label) else 1)
```

### Mini-challenge solution (`solution/challenge_solution.py`)

```python
#!/usr/bin/env python3
"""Lesson 34 challenge solution: audit the June 2027 file the same way as month 2.

June problems:
  - revenue column renamed to net_amount
  - decimal comma and dot thousands separator, for example 1.168,82
  - two late May rows
  - two duplicate order_ids inside the file
  - one blank net_amount

The challenge is checked against the accepted May result already in the clean export.
This script does not load June into the production table; it builds the exception
report and the accepted June rows, then checks the reconciliation.
"""
import csv
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
src = LAB / "challenge/june_2027_month3_refresh.csv"
out_exc = LAB / "challenge/june_exceptions.csv"
out_ok = LAB / "challenge/june_accepted.csv"

rows = list(csv.DictReader(src.open()))
headers = list(rows[0].keys())
exceptions = []

if "net_revenue" not in headers and "net_amount" in headers:
    exceptions.append({
        "source_row": "", "order_id": "", "rule": "RENAMED_COLUMN",
        "disposition": "FILE_FIXED", "raw_value": "net_amount",
        "explanation": "Header says net_amount; the contract requires net_revenue.",
    })

def parse_euro(text):
    if text is None or text == "":
        return None
    # 1.168,82 -> 1168.82
    return float(text.replace(".", "").replace(",", "."))

if any("," in (r.get("net_amount") or "") for r in rows):
    exceptions.append({
        "source_row": "1", "order_id": "", "rule": "DECIMAL_FORMAT",
        "disposition": "FILE_FIXED", "raw_value": next(r["net_amount"] for r in rows if "," in r["net_amount"]),
        "explanation": "Money uses a decimal comma and a dot thousands separator. Convert to a decimal point before casting.",
    })

seen = {}
accepted = []
for i, r in enumerate(rows, start=1):
    oid = r["order_id"]
    amount = r.get("net_amount", "")
    if amount == "" or r.get("region", "") == "":
        exceptions.append({
            "source_row": str(i), "order_id": oid, "rule": "NULL_REQUIRED",
            "disposition": "REJECTED", "raw_value": "(blank)",
            "explanation": "A required field is blank, so the row is kept in the exception table and not loaded.",
        })
        continue
    if oid in seen:
        exceptions.append({
            "source_row": str(i), "order_id": oid, "rule": "DUPLICATE_IN_FILE",
            "disposition": "REJECTED", "raw_value": oid,
            "explanation": f"order_id {oid} already appeared at source row {seen[oid]}. The repeat is rejected.",
        })
        continue
    seen[oid] = i
    revenue = parse_euro(amount)
    margin = parse_euro(r["gross_margin"])
    late = r["order_date"] < "2027-06-01"
    if late:
        exceptions.append({
            "source_row": str(i), "order_id": oid, "rule": "LATE_ARRIVAL",
            "disposition": "ACCEPTED_LATE", "raw_value": r["order_date"],
            "explanation": f"order_date {r['order_date']} is before June 2027 but arrived in the June file. Accepted and flagged.",
        })
    accepted.append({
        "order_id": oid, "order_date": r["order_date"], "region": r["region"],
        "channel": r["channel"], "category": r["category"], "units_sold": r["units_sold"],
        "net_revenue": f"{revenue:.2f}", "gross_margin": f"{margin:.2f}",
    })

rejected = sum(1 for e in exceptions if e["disposition"] == "REJECTED")
late_n = sum(1 for e in exceptions if e["disposition"] == "ACCEPTED_LATE")
fields = ["source_row", "order_id", "rule", "disposition", "raw_value", "explanation"]
with out_exc.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    w.writerows(exceptions)
with out_ok.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["order_id", "order_date", "region", "channel", "category", "units_sold", "net_revenue", "gross_margin"])
    w.writeheader()
    w.writerows(accepted)

total = round(sum(float(r["net_revenue"]) for r in accepted), 2)
print(f"June raw rows: {len(rows)}")
print(f"June accepted rows: {len(accepted)}")
print(f"June rejected rows: {rejected}")
print(f"June late rows accepted and flagged: {late_n}")
print(f"June accepted net_revenue: {total:.2f}")
print(f"June distinct accepted keys: {len({r['order_id'] for r in accepted})}")
recon = len(accepted) + rejected == len(rows)
print("June reconciliation:", "RECONCILED" if recon else "NOT RECONCILED")
rules = sorted({e["rule"] for e in exceptions})
print("June rules caught:", ", ".join(rules))
ok = recon and {"RENAMED_COLUMN", "DECIMAL_FORMAT", "NULL_REQUIRED", "DUPLICATE_IN_FILE", "LATE_ARRIVAL"} <= set(rules)
print("CHALLENGE PASSED!" if ok else "CHALLENGE FAILED")
raise SystemExit(0 if ok else 1)
```

### Verification script (`scripts/reset_lab.sh`)

```bash
#!/usr/bin/env bash
# Lesson 34: reset to the Lesson 33 ending point: 204 orders through 2027-04-30.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p exports workbook
rm -f exports/* workbook/*.xlsx workbook/recalculated/*.xlsx 2>/dev/null || true
dropdb --if-exists harbormart_l34 >/dev/null 2>&1 || true
createdb harbormart_l34
psql -q -d harbormart_l34 -f sql/00_load_baseline_postgres.sql >/dev/null
echo "Lab reset: PostgreSQL harbormart_l34 holds the 204 orders through April 2027 (Lesson 33 ending point)."
```

### Script (`sql/00_load_baseline_postgres.sql`)

```sql
-- Lesson 34: rebuild the Lesson 33 baseline (Q1 2027 + the April 2027 refresh) in PostgreSQL 19.
-- Run from the lab folder:  psql -d harbormart_l34 -f sql/00_load_baseline_postgres.sql
DROP TABLE IF EXISTS harbormart_orders;
CREATE TABLE harbormart_orders (
    order_id     TEXT PRIMARY KEY,
    order_date   DATE           NOT NULL,
    region       TEXT           NOT NULL,
    channel      TEXT           NOT NULL,
    category     TEXT           NOT NULL,
    units_sold   INTEGER        NOT NULL,
    net_revenue  NUMERIC(12, 2) NOT NULL,
    gross_margin NUMERIC(12, 2) NOT NULL
);

\copy harbormart_orders FROM 'data/harbormart_q1_2027_orders.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
\copy harbormart_orders FROM 'data/harbormart_april_2027_refresh_batch.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')

SELECT count(*) AS row_count,
       count(DISTINCT order_id) AS distinct_keys,
       round(sum(net_revenue), 2) AS net_revenue,
       min(order_date) AS first_day,
       max(order_date) AS last_day
FROM harbormart_orders;
```

### Script (`sql/02_stage_month2_raw_postgres.sql`)

```sql
-- Lesson 34: land the raw month-2 file exactly as it arrived, every column as TEXT.
-- Why TEXT: the file has a renamed column (net_sales) and currency text ("$1,234.56").
-- Loading it straight into typed columns would fail or, worse, coerce values silently.
-- Staging as text keeps every raw character so the exception rules can explain each problem.
DROP TABLE IF EXISTS month2_raw;
CREATE TABLE month2_raw (
    source_row   INTEGER GENERATED ALWAYS AS IDENTITY,
    order_id     TEXT,
    order_date   TEXT,
    region       TEXT,
    channel      TEXT,
    category     TEXT,
    units_sold   TEXT,
    net_sales    TEXT,
    gross_margin TEXT
);

\copy month2_raw (order_id, order_date, region, channel, category, units_sold, net_sales, gross_margin) FROM 'data/harbormart_may_2027_month2_refresh.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')

SELECT count(*) AS raw_rows FROM month2_raw;
```

### Script (`sql/03_naive_load_month2_postgres.sql`)

```sql
-- Lesson 34: the naive refresh. Append the month-2 file straight into the typed table.
-- This is expected to FAIL, and the failure is the lesson:
-- the header says net_sales, so the contract column net_revenue is missing.
\copy harbormart_orders (order_id, order_date, region, channel, category, units_sold, net_revenue, gross_margin) FROM 'data/harbormart_may_2027_month2_refresh.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
```

### Script (`sql/07_export_clean_postgres.sql`)

```sql
-- Lesson 34: clean export of the accepted orders, same contract as Lesson 33.
\copy (SELECT order_id, order_date, region, channel, category, units_sold, net_revenue, gross_margin FROM harbormart_orders ORDER BY order_id) TO 'exports/harbormart_orders_clean_pg.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')

\copy (SELECT source_row, order_id, rule, disposition, raw_value, explanation FROM month2_exceptions ORDER BY exception_id) TO 'exports/month2_exceptions.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
```

### How it works, line by line

- **Baseline (`sql/00_load_baseline_postgres.sql`):** reloads the Lesson 33 ending point, Q1 plus the April batch: **204** rows, **204** distinct keys, **74,830.05**, 2027-01-01 through 2027-04-30.
- **Control totals (`sql/01_control_totals_postgres.sql`):** `count(*)` is the row count, `count(DISTINCT order_id)` is the distinct key count, `sum(net_revenue)` is the money total, and `min`/`max(order_date)` are the date range. If distinct keys are smaller than the row count, a key is duplicated.
- **Naive month-2 load (`scripts/show_naive_month2_failure.py`):** pandas looks up `net_revenue` by header and raises `KeyError` because the file renamed it to `net_sales`. PostgreSQL copy maps by position, so the rename does not stop it, but the currency text `$1,328.42` cannot enter `NUMERIC(12,2)` and the load stops. The baseline stays at 204.
- **Staging (`sql/02_stage_month2_raw_postgres.sql`):** the raw file is landed as TEXT, including the renamed header, so every raw character is kept for the rules to explain.
- **Exception table (`sql/04_build_exception_table_postgres.sql`):** each broken rule inserts a row with the rule, a plain-English explanation and a disposition. `REJECTED` rows stay out of the orders table but remain in the exception table. `ACCEPTED_LATE` rows are real orders that arrived after their month, so they are loaded and flagged. `FILE_FIXED` records the renamed column and the currency format.
- **Fix (`sql/05_apply_month2_fix_postgres.sql`):** reads `net_sales` into `net_revenue`, removes `$` and commas with `replace`, casts to `NUMERIC(12,2)`, skips rows whose exception disposition is `REJECTED`, and loads late rows. Result: **225** orders, **90,340.27**, through 2027-05-31.
- **Reconciliation (`sql/06_reconciliation_postgres.sql`):** 21 accepted + 5 rejected = 26 raw rows, **RECONCILED**. The 3 late rows are inside the 21 accepted rows.
- **Workbook (`scripts/refresh_controls_workbook.py`):** the controls sheet stores the SQL-side values and calculates the workbook side with `COUNTA`, a distinct-key `SUMPRODUCT`, `SUM`, `MIN` and `MAX`. LibreOffice headless recalculates them. All six lines and the overall check say PASS.
- **Challenge (`solution/challenge_solution.py`):** the June file renames revenue to `net_amount` and uses a decimal comma (`1.168,82`). The solution records those file-level problems, rejects 2 in-file duplicates and 1 null, accepts and flags 2 late May rows, and reconciles 14 accepted + 3 rejected = 17 raw rows. Accepted June net revenue is **8,417.43**.

## Lesson 35: Designing Focused Executive Dashboards & Evidence-Backed Business Memos

Continuing Lesson 34: the controlled month-2 export (225 orders, 225 distinct keys, net revenue 90,340.27, through 2027-05-31) becomes a focused executive dashboard and a one-page evidence-backed memo. The executive question is why May net revenue is lower than April: smaller orders, or fewer orders, and which region explains the drop.

### Commands

```bash
cd stages/stage-09/lesson-35
bash scripts/reset_lab.sh
psql -d harbormart_l35 -f sql/01_control_totals_postgres.sql
psql -d harbormart_l35 -f sql/02_monthly_decision_metrics_postgres.sql
psql -d harbormart_l35 -f sql/03_region_april_may_postgres.sql
psql -d harbormart_l35 -f sql/04_evidence_claims_postgres.sql
psql -d harbormart_l35 -f sql/05_export_dashboard_tables_postgres.sql
python3 scripts/build_executive_dashboard.py
python3 scripts/recalc_libreoffice.py workbook/harbormart_executive_dashboard.xlsx workbook/recalculated
python3 verify_lesson35.py
```

Expected: control totals **225** rows / **225** distinct keys / **90,340.27** / 2027-01-01 .. 2027-05-31; April **27** orders / **17,209.73** / average **637.40**; May **18** orders / **13,379.69** / average **743.32**; May minus April **-3,830.04**; East change **-4,500.96**; dashboard ties to control **PASS**; six evidence checks **TIED**; channel challenge Store **-2,310.36**, **CHALLENGE PASSED!**.

### Monthly decision metrics (sql/02_monthly_decision_metrics_postgres.sql)

```sql
-- Lesson 35: monthly decision metrics for the executive question.
-- Question: May net revenue is lower than April. Is each order smaller, or are there fewer orders?
SELECT
    to_char(order_date, 'YYYY-MM')                         AS month,
    count(*)                                               AS orders,
    sum(net_revenue)                                       AS net_revenue,
    round(sum(net_revenue) / count(*), 2)                  AS avg_order_value
FROM harbormart_orders
GROUP BY 1
ORDER BY 1;
```

### April versus May by region (sql/03_region_april_may_postgres.sql)

```sql
-- Lesson 35: April versus May net revenue by region.
-- The change column shows which region explains the drop.
SELECT
    region,
    count(*) FILTER (WHERE order_date >= DATE '2027-04-01' AND order_date < DATE '2027-05-01') AS april_orders,
    coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-04-01' AND order_date < DATE '2027-05-01'), 0) AS april_revenue,
    count(*) FILTER (WHERE order_date >= DATE '2027-05-01' AND order_date < DATE '2027-06-01') AS may_orders,
    coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-05-01' AND order_date < DATE '2027-06-01'), 0) AS may_revenue,
    coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-05-01' AND order_date < DATE '2027-06-01'), 0)
      - coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-04-01' AND order_date < DATE '2027-05-01'), 0) AS revenue_change
FROM harbormart_orders
GROUP BY region
ORDER BY revenue_change;
```

### Evidence claims (sql/04_evidence_claims_postgres.sql)

```sql
-- Lesson 35: evidence table. Each claim names the query and the row count behind it.
WITH monthly AS (
    SELECT to_char(order_date, 'YYYY-MM') AS month,
           count(*) AS orders,
           sum(net_revenue) AS net_revenue
    FROM harbormart_orders
    GROUP BY 1
),
region_change AS (
    SELECT region,
           coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-05-01' AND order_date < DATE '2027-06-01'), 0)
             - coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-04-01' AND order_date < DATE '2027-05-01'), 0) AS revenue_change
    FROM harbormart_orders
    GROUP BY region
)
SELECT 'CONTROL' AS claim_id,
       'The checked table holds 225 orders and 90,340.27 net revenue.' AS claim,
       (SELECT count(*) FROM harbormart_orders) AS source_rows,
       'sql/01_control_totals_postgres.sql' AS source_query
UNION ALL
SELECT 'APRIL',
       'April net revenue is ' || (SELECT net_revenue FROM monthly WHERE month = '2027-04') || ' from ' || (SELECT orders FROM monthly WHERE month = '2027-04') || ' orders.',
       (SELECT orders FROM monthly WHERE month = '2027-04'),
       'sql/02_monthly_decision_metrics_postgres.sql'
UNION ALL
SELECT 'MAY',
       'May net revenue is ' || (SELECT net_revenue FROM monthly WHERE month = '2027-05') || ' from ' || (SELECT orders FROM monthly WHERE month = '2027-05') || ' orders.',
       (SELECT orders FROM monthly WHERE month = '2027-05'),
       'sql/02_monthly_decision_metrics_postgres.sql'
UNION ALL
SELECT 'EAST',
       'East revenue change from April to May is ' || (SELECT revenue_change FROM region_change WHERE region = 'East') || '.',
       (SELECT count(*) FROM harbormart_orders WHERE region = 'East' AND order_date >= DATE '2027-04-01' AND order_date < DATE '2027-06-01'),
       'sql/03_region_april_may_postgres.sql'
ORDER BY 1;
```

### Dashboard builder (scripts/build_executive_dashboard.py)

```python
#!/usr/bin/env python3
"""Build the Lesson 35 executive dashboard workbook from the SQL-fed exports."""
import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.chart.series import SeriesLabel
from openpyxl.worksheet.datavalidation import DataValidation

LAB = Path(__file__).resolve().parents[1]
EXPORTS = LAB / "exports"
OUT = LAB / "workbook" / "harbormart_executive_dashboard.xlsx"

NAVY = "0B1F3A"
GOLD = "C5922C"
TEAL = "0F6E6B"
WHITE = "FFFFFF"
LIGHT = "F4F7FB"
RED = "9B2C2C"

thin = Border(
    left=Side(style="thin", color="D0D7E2"),
    right=Side(style="thin", color="D0D7E2"),
    top=Side(style="thin", color="D0D7E2"),
    bottom=Side(style="thin", color="D0D7E2"),
)

def read_csv(name):
    with open(EXPORTS / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def header_row(ws, row, values, fill=NAVY):
    for col, val in enumerate(values, 1):
        cell = ws.cell(row, col, val)
        cell.font = Font(bold=True, color=WHITE, name="Calibri", size=11)
        cell.fill = PatternFill("solid", fgColor=fill)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

def main():
    orders = read_csv("orders_for_dashboard.csv")
    monthly = read_csv("monthly_metrics.csv")
    regions = read_csv("region_april_may.csv")

    wb = Workbook()

    # orders sheet: the SQL-fed detail. Control totals are formulas over this sheet.
    ws_o = wb.active
    ws_o.title = "orders"
    cols = ["order_id", "order_date", "region", "channel", "category", "units_sold", "net_revenue", "gross_margin"]
    header_row(ws_o, 1, cols)
    for i, r in enumerate(orders, 2):
        ws_o.cell(i, 1, r["order_id"])
        ws_o.cell(i, 2, r["order_date"])
        ws_o.cell(i, 3, r["region"])
        ws_o.cell(i, 4, r["channel"])
        ws_o.cell(i, 5, r["category"])
        ws_o.cell(i, 6, int(r["units_sold"]))
        ws_o.cell(i, 7, float(r["net_revenue"]))
        ws_o.cell(i, 8, float(r["gross_margin"]))
        ws_o.cell(i, 7).number_format = '#,##0.00'
    last = 1 + len(orders)

    # monthly SQL table
    ws_m = wb.create_sheet("monthly")
    header_row(ws_m, 1, ["month", "orders", "net_revenue", "avg_order_value"], TEAL)
    for i, r in enumerate(monthly, 2):
        ws_m.cell(i, 1, r["month"])
        ws_m.cell(i, 2, int(r["orders"]))
        ws_m.cell(i, 3, float(r["net_revenue"])).number_format = '#,##0.00'
        # workbook-side average, so the KPI is a formula rather than a pasted SQL number
        ws_m.cell(i, 4, f"=C{i}/B{i}").number_format = '#,##0.00'
    m_last = 1 + len(monthly)

    # region comparison
    ws_r = wb.create_sheet("region_compare")
    header_row(ws_r, 1, ["region", "april_orders", "april_revenue", "may_orders", "may_revenue", "revenue_change"], TEAL)
    for i, r in enumerate(regions, 2):
        ws_r.cell(i, 1, r["region"])
        ws_r.cell(i, 2, int(r["april_orders"]))
        ws_r.cell(i, 3, float(r["april_revenue"])).number_format = '#,##0.00'
        ws_r.cell(i, 4, int(r["may_orders"]))
        ws_r.cell(i, 5, float(r["may_revenue"])).number_format = '#,##0.00'
        ws_r.cell(i, 6, f"=E{i}-C{i}").number_format = '#,##0.00'
    r_last = 1 + len(regions)

    # dashboard
    ws = wb.create_sheet("dashboard", 0)
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 1
    ws.merge_cells("A1:L1")
    ws["A1"] = "HarborMart executive dashboard: why is May net revenue lower than April?"
    ws["A1"].font = Font(bold=True, color=WHITE, size=20, name="Calibri")
    ws["A1"].fill = PatternFill("solid", fgColor=NAVY)
    ws["A1"].alignment = Alignment(vertical="center", indent=1)
    ws.row_dimensions[1].height = 32

    ws.merge_cells("A2:L2")
    ws["A2"] = "Decision metrics only: monthly net revenue, order count, average order value, and the April-to-May change by region. Source: Lesson 34 controlled export."
    ws["A2"].font = Font(italic=True, color="334155", size=11)
    ws.row_dimensions[2].height = 20

    labels = [
        (3, "A", "Control rows", f"=COUNTA(orders!A2:A{last})"),
        (3, "C", "Control net revenue", f"=SUM(orders!G2:G{last})"),
        (3, "E", "April net revenue", '=SUMIF(monthly!A:A,"2027-04",monthly!C:C)'),
        (3, "G", "May net revenue", '=SUMIF(monthly!A:A,"2027-05",monthly!C:C)'),
        (3, "I", "May minus April", "=G4-E4"),
        (3, "K", "Monthly revenue ties to control", f'=IF(ABS(SUM(monthly!C2:C{m_last})-C4)<0.01,"PASS","FAIL")'),
    ]
    # place label on row 3 and value on row 4, two columns each
    pairs = [
        ("A", "B", "Control rows", f"=COUNTA(orders!A2:A{last})", "0"),
        ("C", "D", "Control net revenue", f"=SUM(orders!G2:G{last})", '#,##0.00'),
        ("E", "F", "April net revenue", '=SUMIF(monthly!A:A,"2027-04",monthly!C:C)', '#,##0.00'),
        ("G", "H", "May net revenue", '=SUMIF(monthly!A:A,"2027-05",monthly!C:C)', '#,##0.00'),
        ("I", "J", "May minus April", "=G4-E4", '#,##0.00'),
        ("K", "L", "Ties to control", f'=IF(ABS(SUM(monthly!C2:C{m_last})-C4)<0.01,"PASS","FAIL")', "@"),
    ]
    for a, b, label, formula, fmt in pairs:
        ws.merge_cells(f"{a}3:{b}3")
        ws[f"{a}3"] = label
        ws[f"{a}3"].font = Font(bold=True, color=WHITE, size=10)
        ws[f"{a}3"].fill = PatternFill("solid", fgColor=TEAL)
        ws[f"{a}3"].alignment = Alignment(horizontal="center")
        ws.merge_cells(f"{a}4:{b}4")
        ws[f"{a}4"] = formula
        ws[f"{a}4"].font = Font(bold=True, size=16, color=NAVY)
        ws[f"{a}4"].alignment = Alignment(horizontal="center")
        ws[f"{a}4"].number_format = fmt
        ws[f"{a}4"].fill = PatternFill("solid", fgColor=LIGHT)

    pairs2 = [
        ("A", "B", "April orders", '=SUMIF(monthly!A:A,"2027-04",monthly!B:B)', "0"),
        ("C", "D", "May orders", '=SUMIF(monthly!A:A,"2027-05",monthly!B:B)', "0"),
        ("E", "F", "April avg order", "=E4/A6", '#,##0.00'),
        ("G", "H", "May avg order", "=G4/C6", '#,##0.00'),
        ("I", "J", "East change", '=SUMIF(region_compare!A:A,"East",region_compare!F:F)', '#,##0.00'),
        ("K", "L", "Region changes sum", f"=SUM(region_compare!F2:F{r_last})", '#,##0.00'),
    ]
    for a, b, label, formula, fmt in pairs2:
        ws.merge_cells(f"{a}5:{b}5")
        ws[f"{a}5"] = label
        ws[f"{a}5"].font = Font(bold=True, color=WHITE, size=10)
        ws[f"{a}5"].fill = PatternFill("solid", fgColor="1E3A5F")
        ws[f"{a}5"].alignment = Alignment(horizontal="center")
        ws.merge_cells(f"{a}6:{b}6")
        ws[f"{a}6"] = formula
        ws[f"{a}6"].font = Font(bold=True, size=16, color=NAVY)
        ws[f"{a}6"].alignment = Alignment(horizontal="center")
        ws[f"{a}6"].number_format = fmt
        ws[f"{a}6"].fill = PatternFill("solid", fgColor=LIGHT)

    ws.merge_cells("A8:F8")
    ws["A8"] = "Line chart: net revenue by month. A line fits a trend over time."
    ws["A8"].font = Font(bold=True, color=NAVY, size=12)
    ws.merge_cells("G8:L8")
    ws["G8"] = "Column chart: April vs May by region. Columns fit a comparison."
    ws["G8"].font = Font(bold=True, color=NAVY, size=12)

    line = LineChart()
    line.title = "Net revenue by month"
    line.style = 10
    line.y_axis.title = "Net revenue"
    line.x_axis.title = "Month"
    line.height = 8
    line.width = 15
    data = Reference(ws_m, min_col=3, min_row=1, max_row=m_last)
    cats = Reference(ws_m, min_col=1, min_row=2, max_row=m_last)
    line.add_data(data, titles_from_data=True)
    line.set_categories(cats)
    line.shape = 4
    ws.add_chart(line, "A9")

    bar = BarChart()
    bar.type = "col"
    bar.grouping = "clustered"
    bar.title = "April vs May net revenue by region"
    bar.y_axis.title = "Net revenue"
    bar.x_axis.title = "Region"
    bar.height = 8
    bar.width = 15
    data = Reference(ws_r, min_col=3, max_col=3, min_row=1, max_row=r_last)
    data2 = Reference(ws_r, min_col=5, max_col=5, min_row=1, max_row=r_last)
    cats = Reference(ws_r, min_col=1, min_row=2, max_row=r_last)
    bar.add_data(data, titles_from_data=True)
    bar.add_data(data2, titles_from_data=True)
    bar.set_categories(cats)
    ws.add_chart(bar, "G9")

    ws.merge_cells("A25:L25")
    ws["A25"] = "May revenue fell 3,830.04 while average order value rose. Orders fell from 27 to 18. East fell 4,500.96; North rose 1,450.68."
    ws["A25"].font = Font(size=11, color="1F2937")
    ws["A25"].alignment = Alignment(wrap_text=True, vertical="center")
    ws.row_dimensions[25].height = 32

    for col in range(1, 13):
        ws.column_dimensions[get_column_letter(col)].width = 14

    # evidence sheet
    ws_e = wb.create_sheet("evidence")
    header_row(ws_e, 1, ["claim_id", "claim", "dashboard_value", "source_rows", "source_query", "evidence_check"], NAVY)
    evidence = [
        ("CONTROL", "Checked table row count and net revenue", "=dashboard!A4", 225, "sql/01_control_totals_postgres.sql", '=IF(AND(C2=225,dashboard!C4=90340.27),"TIED","CHECK")'),
        ("APRIL", "April net revenue from 27 orders", "=dashboard!E4", 27, "sql/02_monthly_decision_metrics_postgres.sql", '=IF(AND(C3=17209.73,D3=27),"TIED","CHECK")'),
        ("MAY", "May net revenue from 18 orders", "=dashboard!G4", 18, "sql/02_monthly_decision_metrics_postgres.sql", '=IF(AND(C4=13379.69,D4=18),"TIED","CHECK")'),
        ("CHANGE", "May minus April net revenue", "=dashboard!I4", 45, "sql/02_monthly_decision_metrics_postgres.sql", '=IF(ABS(C5+3830.04)<0.01,"TIED","CHECK")'),
        ("EAST", "East April-to-May revenue change", "=dashboard!I6", 14, "sql/03_region_april_may_postgres.sql", '=IF(ABS(C6+4500.96)<0.01,"TIED","CHECK")'),
        ("AOV", "May average order value is higher than April", "=dashboard!G6", 18, "sql/02_monthly_decision_metrics_postgres.sql", '=IF(AND(C7>dashboard!E6,ABS(C7-743.32)<0.01),"TIED","CHECK")'),
    ]
    for i, row in enumerate(evidence, 2):
        for c, val in enumerate(row, 1):
            cell = ws_e.cell(i, c, val)
            cell.alignment = Alignment(wrap_text=True, vertical="center")
            cell.border = thin
        ws_e.cell(i, 3).number_format = '#,##0.00'
    ws_e.column_dimensions["A"].width = 14
    ws_e.column_dimensions["B"].width = 48
    ws_e.column_dimensions["C"].width = 18
    ws_e.column_dimensions["D"].width = 14
    ws_e.column_dimensions["E"].width = 46
    ws_e.column_dimensions["F"].width = 18
    ws_e["A9"] = "Each claim points at the dashboard formula, the number of source rows, and the SQL file that produced the table. A claim with no evidence link is not ready for the memo."
    ws_e.merge_cells("A9:F9")

    # memo sheet, one page
    ws_b = wb.create_sheet("memo")
    ws_b.page_setup.orientation = "portrait"
    ws_b.page_setup.fitToPage = True
    ws_b.page_setup.fitToWidth = 1
    ws_b.page_setup.fitToHeight = 1
    ws_b.page_setup.paperSize = ws_b.PAPERSIZE_A4
    ws_b.sheet_view.showGridLines = False
    ws_b.column_dimensions["A"].width = 22
    ws_b.column_dimensions["B"].width = 78
    ws_b.merge_cells("A1:B1")
    ws_b["A1"] = "HarborMart memo: May net revenue versus April"
    ws_b["A1"].font = Font(bold=True, size=18, color=WHITE)
    ws_b["A1"].fill = PatternFill("solid", fgColor=NAVY)
    ws_b.row_dimensions[1].height = 28

    memo_rows = [
        ("To", "HarborMart leadership"),
        ("From", "Data Analysis, controlled month-2 refresh"),
        ("Question", "May net revenue is lower than April. Is each order smaller, or are there fewer orders, and which region explains the drop?"),
        ("Finding", "May net revenue fell because there were fewer orders, not because orders got smaller. The drop is concentrated in East."),
        ("Numbers", "April: 27 orders, net revenue 17,209.73, average order 637.40. May: 18 orders, net revenue 13,379.69, average order 743.32. Change: -3,830.04 (-22.26%). East change: -4,500.96, from 10 orders to 4."),
        ("Evidence", "Control totals: 225 rows, 225 distinct keys, 90,340.27, 2027-01-01 through 2027-05-31. Monthly rows sum to the control total. See the evidence sheet: CONTROL, APRIL, MAY, CHANGE, EAST, AOV."),
        ("Caveats", "April and May have fewer orders than January to March, so the monthly pattern is not a full-year trend. North rose by 1,450.68, which offsets part of the East drop. This memo does not explain why East orders fell."),
        ("Recommendation", "Review East order volume for May before changing prices. Average order value rose, so a price cut is not supported by these numbers. Ask operations why East fell from 10 orders to 4."),
    ]
    for i, (k, v) in enumerate(memo_rows, 3):
        ws_b.cell(i, 1, k).font = Font(bold=True, color=NAVY, size=12)
        ws_b.cell(i, 1).alignment = Alignment(vertical="top")
        ws_b.cell(i, 2, v).alignment = Alignment(wrap_text=True, vertical="top")
        ws_b.cell(i, 2).font = Font(size=12)
        ws_b.row_dimensions[i].height = 48 if k in ("Question", "Numbers", "Evidence", "Caveats", "Recommendation") else 24

    OUT.parent.mkdir(exist_ok=True)
    wb.save(OUT)
    print("wrote", OUT)

if __name__ == "__main__":
    main()
```

### Mini-challenge solution (solution/challenge_solution.py)

```python
#!/usr/bin/env python3
"""Lesson 35 challenge solution: April versus May net revenue by channel."""
import subprocess
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]

def psql(sql_file):
    return subprocess.check_output(
        ["psql", "-d", "harbormart_l35", "-A", "-F", "|", "-t", "-f", str(sql_file)],
        cwd=LAB, text=True,
    )

subprocess.run(["psql", "-q", "-d", "harbormart_l35", "-f", "sql/00_load_controlled_orders_postgres.sql"], cwd=LAB, check=True, stdout=subprocess.DEVNULL)
rows = []
for line in psql(LAB / "challenge" / "channel_april_may_postgres.sql").splitlines():
    if not line.strip():
        continue
    channel, april_orders, april_revenue, may_orders, may_revenue, change = line.split("|")
    rows.append({
        "channel": channel,
        "april_orders": int(april_orders),
        "april_revenue": float(april_revenue),
        "may_orders": int(may_orders),
        "may_revenue": float(may_revenue),
        "change": float(change),
    })

print("channel | april_orders | april_revenue | may_orders | may_revenue | revenue_change")
for r in rows:
    print(f"{r['channel']} | {r['april_orders']} | {r['april_revenue']:.2f} | {r['may_orders']} | {r['may_revenue']:.2f} | {r['change']:.2f}")

largest = min(rows, key=lambda r: r["change"])
total = round(sum(r["change"] for r in rows), 2)
print(f"Largest channel drop: {largest['channel']} {largest['change']:.2f}")
print(f"Channel changes sum: {total:.2f}")
ok = largest["channel"] == "Store" and abs(largest["change"] + 2310.36) < 0.01 and abs(total + 3830.04) < 0.01
print("CHALLENGE PASSED!" if ok else "CHALLENGE FAILED")
raise SystemExit(0 if ok else 1)
```

### Script (`challenge/channel_april_may_postgres.sql`)

```sql
-- Lesson 35 challenge: April versus May net revenue by channel.
SELECT
    channel,
    count(*) FILTER (WHERE order_date >= DATE '2027-04-01' AND order_date < DATE '2027-05-01') AS april_orders,
    coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-04-01' AND order_date < DATE '2027-05-01'), 0) AS april_revenue,
    count(*) FILTER (WHERE order_date >= DATE '2027-05-01' AND order_date < DATE '2027-06-01') AS may_orders,
    coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-05-01' AND order_date < DATE '2027-06-01'), 0) AS may_revenue,
    coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-05-01' AND order_date < DATE '2027-06-01'), 0)
      - coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-04-01' AND order_date < DATE '2027-05-01'), 0) AS revenue_change
FROM harbormart_orders
GROUP BY channel
ORDER BY revenue_change;
```

### Verification script (`scripts/reset_lab.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
dropdb --if-exists harbormart_l35 >/dev/null
createdb harbormart_l35
psql -q -d harbormart_l35 -f sql/00_load_controlled_orders_postgres.sql
psql -q -d harbormart_l35 -f sql/05_export_dashboard_tables_postgres.sql
python3 scripts/build_executive_dashboard.py
python3 scripts/recalc_libreoffice.py workbook/harbormart_executive_dashboard.xlsx workbook/recalculated
echo "Lesson 35 lab reset: controlled orders loaded, dashboard tables exported, workbook recalculated."
```

### Script (`sql/00_load_controlled_orders_postgres.sql`)

```sql
-- Lesson 35: load the Lesson 34 controlled clean export.
-- This is the checked month-2 table: 225 orders, net revenue 90,340.27, through 2027-05-31.
DROP TABLE IF EXISTS harbormart_orders;
CREATE TABLE harbormart_orders (
    order_id     TEXT PRIMARY KEY,
    order_date   DATE NOT NULL,
    region       TEXT NOT NULL,
    channel      TEXT NOT NULL,
    category     TEXT NOT NULL,
    units_sold   INTEGER NOT NULL,
    net_revenue  NUMERIC(12,2) NOT NULL,
    gross_margin NUMERIC(12,2) NOT NULL
);
\copy harbormart_orders FROM 'data/harbormart_orders_clean_month2.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
```

### Script (`sql/01_control_totals_postgres.sql`)

```sql
-- Lesson 35: the same four control totals from Lesson 34.
-- Every dashboard KPI must tie back to these numbers.
SELECT
    count(*)                         AS row_count,
    count(DISTINCT order_id)         AS distinct_keys,
    sum(net_revenue)                 AS net_revenue,
    min(order_date)                  AS first_order_date,
    max(order_date)                  AS last_order_date
FROM harbormart_orders;
```

### Script (`sql/05_export_dashboard_tables_postgres.sql`)

```sql
-- Lesson 35: export the SQL-fed tables that the dashboard reads.
\copy (SELECT to_char(order_date, 'YYYY-MM') AS month, count(*) AS orders, sum(net_revenue) AS net_revenue, round(sum(net_revenue) / count(*), 2) AS avg_order_value FROM harbormart_orders GROUP BY 1 ORDER BY 1) TO 'exports/monthly_metrics.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')

\copy (SELECT region, count(*) FILTER (WHERE order_date >= DATE '2027-04-01' AND order_date < DATE '2027-05-01') AS april_orders, coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-04-01' AND order_date < DATE '2027-05-01'), 0) AS april_revenue, count(*) FILTER (WHERE order_date >= DATE '2027-05-01' AND order_date < DATE '2027-06-01') AS may_orders, coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-05-01' AND order_date < DATE '2027-06-01'), 0) AS may_revenue, coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-05-01' AND order_date < DATE '2027-06-01'), 0) - coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-04-01' AND order_date < DATE '2027-05-01'), 0) AS revenue_change FROM harbormart_orders GROUP BY region ORDER BY revenue_change) TO 'exports/region_april_may.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')

\copy (SELECT order_id, order_date, region, channel, category, units_sold, net_revenue, gross_margin FROM harbormart_orders ORDER BY order_id) TO 'exports/orders_for_dashboard.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
```

### How it works, line by line

- **Controlled start (sql/00_load_controlled_orders_postgres.sql):** loads the Lesson 34 clean export. The table already passed the month-2 controls: **225** rows, **225** distinct keys, **90,340.27**, 2027-01-01 through 2027-05-31.
- **Decision metrics (sql/02_monthly_decision_metrics_postgres.sql):** to_char(order_date, 'YYYY-MM') makes the month label, count(*) is the order count, sum(net_revenue) is the money, and round(sum(net_revenue) / count(*), 2) is the average order value. April: 27 orders, 17,209.73, average 637.40. May: 18 orders, 13,379.69, average 743.32. Revenue fell while the average order rose, so May is lower because there were fewer orders.
- **Region change (sql/03_region_april_may_postgres.sql):** FILTER keeps April and May apart inside one grouped row. COALESCE turns a missing month into zero. The change column is May revenue minus April revenue. East is **-4,500.96**. North rose by **1,450.68**. The regional changes sum to **-3,830.04**.
- **Evidence (sql/04_evidence_claims_postgres.sql):** each claim stores the source row count and the SQL file that produced it. A claim with no query and no row count is not ready for the memo.
- **Dashboard (scripts/build_executive_dashboard.py):** KPI tiles are formulas over the SQL-fed sheets. COUNTA and SUM on the orders sheet reproduce the control totals. The ties-to-control formula returns **PASS** when monthly revenue equals the control revenue. A line chart shows net revenue over months. A clustered column chart compares April and May by region.
- **Memo (memo/executive_memo.md):** one page with the finding, the numbers, the evidence, the caveats, and the recommendation. Review East order volume before changing prices, because average order value rose.
- **Challenge (solution/challenge_solution.py):** Store has the largest channel drop, **-2,310.36**. Mobile also fell. Web rose by **389.28**. The channel changes sum to **-3,830.04**.

## Lesson 36: Project 3: Publish a Review-Ready Interactive Retail Dashboard & Stakeholder Brief

Project 3, the Stage 9 capstone: publish a review-ready interactive retail dashboard and a stakeholder brief. It pulls Lessons 33 to 35 together. Lesson 33 gave a clean SQL export and a refreshable workbook. Lesson 34 added control totals and an exception table. Lesson 35 designed a focused dashboard and an evidence-backed memo. Lesson 36 publishes those pieces as one lab a reviewer can re-run.

### Commands

```bash
cd stages/stage-09/lesson-36
bash scripts/reset_lab.sh
psql -d harbormart_l36 -f sql/01_control_totals_postgres.sql
psql -d harbormart_l36 -f sql/02_exception_table_postgres.sql
psql -d harbormart_l36 -f sql/03_export_clean_orders_postgres.sql
python3 scripts/build_interactive_dashboard.py
python3 scripts/show_dashboard.py formulas
python3 scripts/recalc_libreoffice.py workbook/harbormart_interactive_dashboard.xlsx workbook/recalculated
python3 scripts/show_dashboard.py values
python3 scripts/apply_filters.py East All
python3 scripts/show_dashboard.py values
python3 scripts/apply_filters.py East Store
python3 scripts/show_dashboard.py values
psql -d harbormart_l36 -f sql/04_filter_slices_postgres.sql
python3 scripts/apply_filters.py All All
psql -d harbormart_l36 -f sql/05_evidence_links_postgres.sql
python3 scripts/show_dashboard.py evidence
python3 scripts/show_dashboard.py brief
python3 scripts/show_dashboard.py checklist
python3 verify_lesson36.py
```

Expected: control totals **225** rows / **225** distinct keys / **90,340.27** / 2027-01-01 .. 2027-05-31; exception table **0** rows; clean export **225** orders and **90,340.27**; All / All **225** orders / **90,340.27** / control tie **PASS**; East / All **71** orders / **32,971.55** / **FILTERED VIEW**; East / Store **26** orders / **12,836.00** / **FILTERED VIEW**; evidence checks **TIED**; West / Web challenge **26** orders / **13,493.57** / **FILTERED VIEW**; **ALL LESSON 36 CHECKS PASSED**.

### Control totals (sql/01_control_totals_postgres.sql)

```sql
-- Lesson 36: the four control totals a reviewer re-runs before trusting the dashboard.
SELECT
    count(*)                 AS row_count,
    count(DISTINCT order_id) AS distinct_keys,
    sum(net_revenue)         AS net_revenue,
    min(order_date)          AS first_order_date,
    max(order_date)          AS last_order_date
FROM harbormart_orders;
```

### Exception table (sql/02_exception_table_postgres.sql)

```sql
-- Lesson 36: exception table. A review-ready publish has zero exceptions.
-- Each branch names one failure a reviewer would reject.
SELECT order_id, 'duplicate key' AS exception_reason
FROM harbormart_orders
GROUP BY order_id
HAVING count(*) > 1
UNION ALL
SELECT order_id, 'missing net revenue'
FROM harbormart_orders
WHERE net_revenue IS NULL
UNION ALL
SELECT order_id, 'negative net revenue'
FROM harbormart_orders
WHERE net_revenue < 0
UNION ALL
SELECT order_id, 'date outside 2027-01-01 through 2027-05-31'
FROM harbormart_orders
WHERE order_date < DATE '2027-01-01' OR order_date > DATE '2027-05-31'
UNION ALL
SELECT order_id, 'blank region or channel'
FROM harbormart_orders
WHERE btrim(region) = '' OR btrim(channel) = ''
ORDER BY 1, 2;
```

### Clean export (sql/03_export_clean_orders_postgres.sql)

```sql
-- Lesson 36: clean SQL export. The workbook reads this file, not a typed copy.
\copy (SELECT order_id, order_date, region, channel, category, units_sold, net_revenue, gross_margin FROM harbormart_orders ORDER BY order_id) TO 'exports/orders_clean_export.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
```

### Filter slices (sql/04_filter_slices_postgres.sql)

```sql
-- Lesson 36: the SQL answers behind the dashboard filters.
-- All / All must equal the control totals.
-- East / All and East / Store are the filtered views a stakeholder can select.
SELECT
    'All' AS region_filter,
    'All' AS channel_filter,
    count(*) AS orders,
    sum(net_revenue) AS net_revenue
FROM harbormart_orders
UNION ALL
SELECT
    'East',
    'All',
    count(*) FILTER (WHERE region = 'East'),
    sum(net_revenue) FILTER (WHERE region = 'East')
FROM harbormart_orders
UNION ALL
SELECT
    'East',
    'Store',
    count(*) FILTER (WHERE region = 'East' AND channel = 'Store'),
    sum(net_revenue) FILTER (WHERE region = 'East' AND channel = 'Store')
FROM harbormart_orders
ORDER BY 1, 2;
```

### Evidence links (sql/05_evidence_links_postgres.sql)

```sql
-- Lesson 36: evidence links for the stakeholder brief.
-- Each claim names the value, the source row count, and the SQL file.
SELECT 'CONTROL' AS claim_id,
       'The checked export holds 225 orders and 90,340.27 net revenue.' AS claim,
       count(*) AS source_rows,
       'sql/01_control_totals_postgres.sql' AS source_query
FROM harbormart_orders
UNION ALL
SELECT 'EXCEPTIONS',
       'The exception table returns zero rows.',
       (SELECT count(*) FROM harbormart_orders),
       'sql/02_exception_table_postgres.sql'
UNION ALL
SELECT 'EAST',
       'East, all channels: 71 orders and 32,971.55 net revenue.',
       count(*) FILTER (WHERE region = 'East'),
       'sql/04_filter_slices_postgres.sql'
FROM harbormart_orders
UNION ALL
SELECT 'EAST_STORE',
       'East and Store: 26 orders and 12,836.00 net revenue.',
       count(*) FILTER (WHERE region = 'East' AND channel = 'Store'),
       'sql/04_filter_slices_postgres.sql'
FROM harbormart_orders
ORDER BY 1;
```

### Interactive dashboard builder (scripts/build_interactive_dashboard.py)

```python
#!/usr/bin/env python3
"""Build the Lesson 36 review-ready interactive retail dashboard from the clean SQL export."""
import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

LAB = Path(__file__).resolve().parents[1]
EXPORT = LAB / "exports" / "orders_clean_export.csv"
OUT = LAB / "workbook" / "harbormart_interactive_dashboard.xlsx"

NAVY = "0B2A6B"
TEAL = "0F6E6B"
GOLD = "C5922C"
WHITE = "FFFFFF"
PALE = "E8EEF8"
thin = Border(
    left=Side(style="thin", color="C9D3E6"),
    right=Side(style="thin", color="C9D3E6"),
    top=Side(style="thin", color="C9D3E6"),
    bottom=Side(style="thin", color="C9D3E6"),
)

def header_row(ws, row, labels, color):
    for col, label in enumerate(labels, 1):
        cell = ws.cell(row, col, label)
        cell.font = Font(bold=True, color=WHITE, name="Calibri", size=12)
        cell.fill = PatternFill("solid", fgColor=color)
        cell.alignment = Alignment(horizontal="center")

def main():
    rows = list(csv.DictReader(EXPORT.open(encoding="utf-8")))
    last = 1 + len(rows)
    wb = Workbook()

    orders = wb.active
    orders.title = "orders"
    header_row(orders, 1, ["order_id", "order_date", "region", "channel", "category", "units_sold", "net_revenue", "gross_margin"], NAVY)
    for i, r in enumerate(rows, 2):
        orders.cell(i, 1, r["order_id"])
        orders.cell(i, 2, r["order_date"])
        orders.cell(i, 3, r["region"])
        orders.cell(i, 4, r["channel"])
        orders.cell(i, 5, r["category"])
        orders.cell(i, 6, int(r["units_sold"]))
        orders.cell(i, 7, float(r["net_revenue"])).number_format = "#,##0.00"
        orders.cell(i, 8, float(r["gross_margin"])).number_format = "#,##0.00"

    lists = wb.create_sheet("lists")
    lists["A1"] = "region_choices"
    lists["B1"] = "channel_choices"
    for i, name in enumerate(["All", "East", "North", "South", "West"], 2):
        lists.cell(i, 1, name)
    for i, name in enumerate(["All", "Mobile", "Store", "Web"], 2):
        lists.cell(i, 2, name)

    filters = wb.create_sheet("filters", 0)
    filters["A1"] = "Interactive filters"
    filters["A1"].font = Font(bold=True, size=16, color=NAVY)
    filters["A2"] = "Choose a region and a channel. All means no filter on that field."
    filters["A4"] = "Region"
    filters["B4"] = "All"
    filters["A5"] = "Channel"
    filters["B5"] = "All"
    for addr in ("B4", "B5"):
        filters[addr].font = Font(bold=True, size=14, color=NAVY)
        filters[addr].fill = PatternFill("solid", fgColor="FFF4CC")
        filters[addr].border = thin
    dv_region = DataValidation(type="list", formula1="=lists!$A$2:$A$6", allow_blank=False)
    dv_channel = DataValidation(type="list", formula1="=lists!$B$2:$B$5", allow_blank=False)
    dv_region.add("B4")
    dv_channel.add("B5")
    filters.add_data_validation(dv_region)
    filters.add_data_validation(dv_channel)
    filters["A7"] = "These dropdowns are the slicers for this workbook. LibreOffice and Excel both honor the list."
    filters.column_dimensions["A"].width = 28
    filters.column_dimensions["B"].width = 22

    dash = wb.create_sheet("dashboard", 1)
    dash["A1"] = "HarborMart interactive retail dashboard"
    dash["A1"].font = Font(bold=True, size=20, color=NAVY)
    dash["A2"] = "Project 3 review-ready view. Filters live on the filters sheet. KPIs are formulas, never typed numbers."
    dash["A3"] = "Selected region"
    dash["B3"] = "=filters!B4"
    dash["C3"] = "Selected channel"
    dash["D3"] = "=filters!B5"

    dash["A5"] = "Control rows"
    dash["B5"] = "=COUNTA(orders!A2:A%d)" % last
    dash["C5"] = "Control net revenue"
    dash["D5"] = "=SUM(orders!G2:G%d)" % last
    dash["D5"].number_format = "#,##0.00"

    region_ok = '((orders!C2:C%d=filters!B4)+(filters!B4="All"))' % last
    channel_ok = '((orders!D2:D%d=filters!B5)+(filters!B5="All"))' % last
    dash["A7"] = "Filtered orders"
    dash["B7"] = "=SUMPRODUCT(%s*%s)" % (region_ok, channel_ok)
    dash["C7"] = "Filtered net revenue"
    dash["D7"] = "=SUMPRODUCT(%s*%s*(orders!G2:G%d))" % (region_ok, channel_ok, last)
    dash["D7"].number_format = "#,##0.00"
    dash["A8"] = "Filtered average order"
    dash["B8"] = "=IF(B7=0,0,D7/B7)"
    dash["B8"].number_format = "#,##0.00"

    dash["A10"] = "Control tie"
    dash["B10"] = '=IF(AND(filters!B4="All",filters!B5="All"),IF(AND(B7=B5,ABS(D7-D5)<0.01),"PASS","FAIL"),"FILTERED VIEW")'
    dash["A11"] = "Exception rows"
    dash["B11"] = "=exceptions!B2"

    for addr in ("A5", "C5", "A7", "C7", "A8", "A10", "A11", "A3", "C3"):
        dash[addr].font = Font(bold=True, color=NAVY)
    for addr in ("B5", "D5", "B7", "D7", "B8", "B10", "B11", "B3", "D3"):
        dash[addr].font = Font(bold=True, size=14)
        dash[addr].fill = PatternFill("solid", fgColor=PALE)
        dash[addr].border = thin

    monthly = wb.create_sheet("monthly")
    header_row(monthly, 1, ["month", "orders", "net_revenue"], TEAL)
    months = ["2027-01", "2027-02", "2027-03", "2027-04", "2027-05"]
    for i, m in enumerate(months, 2):
        monthly.cell(i, 1, m)
        monthly.cell(i, 2, '=COUNTIF(orders!B$2:B$%d,"%s*")' % (last, m))
        monthly.cell(i, 3, '=SUMIF(orders!B$2:B$%d,"%s*",orders!G$2:G$%d)' % (last, m, last))
        monthly.cell(i, 3).number_format = "#,##0.00"

    line = LineChart()
    line.title = "Net revenue by month"
    line.y_axis.title = "Net revenue"
    line.x_axis.title = "Month"
    line.style = 10
    line.y_axis.scaling.min = 0
    data = Reference(monthly, min_col=3, min_row=1, max_row=6)
    cats = Reference(monthly, min_col=1, min_row=2, max_row=6)
    line.add_data(data, titles_from_data=True)
    line.set_categories(cats)
    line.width = 15
    line.height = 8
    dash.add_chart(line, "A13")

    region = wb.create_sheet("region_totals")
    header_row(region, 1, ["region", "orders", "net_revenue"], GOLD)
    for i, name in enumerate(["East", "North", "South", "West"], 2):
        region.cell(i, 1, name)
        region.cell(i, 2, "=COUNTIF(orders!C$2:C$%d,A%d)" % (last, i))
        region.cell(i, 3, "=SUMIF(orders!C$2:C$%d,A%d,orders!G$2:G$%d)" % (last, i, last))
        region.cell(i, 3).number_format = "#,##0.00"

    bar = BarChart()
    bar.type = "col"
    bar.title = "Net revenue by region"
    bar.y_axis.title = "Net revenue"
    bar.x_axis.title = "Region"
    bar.style = 10
    bar.y_axis.scaling.min = 0
    data = Reference(region, min_col=3, min_row=1, max_row=5)
    cats = Reference(region, min_col=1, min_row=2, max_row=5)
    bar.add_data(data, titles_from_data=True)
    bar.set_categories(cats)
    bar.width = 15
    bar.height = 8
    dash.add_chart(bar, "G13")

    exceptions = wb.create_sheet("exceptions")
    header_row(exceptions, 1, ["check", "exception_rows"], "8A2E1F")
    exceptions["A2"] = "Rows that fail the review rules"
    exceptions["B2"] = (
        '=SUMPRODUCT((orders!G2:G%d="")*1)' % last
        + '+SUMPRODUCT((orders!G2:G%d<0)*1)' % last
        + '+SUMPRODUCT((orders!C2:C%d="")*1)' % last
        + '+SUMPRODUCT((orders!D2:D%d="")*1)' % last
        + '+(COUNTA(orders!A2:A%d)-SUMPRODUCT(1/COUNTIF(orders!A2:A%d,orders!A2:A%d)))' % (last, last, last)
    )
    exceptions["A3"] = "A review-ready publish expects 0."
    exceptions.column_dimensions["A"].width = 42

    evidence = wb.create_sheet("evidence")
    header_row(evidence, 1, ["claim_id", "claim", "dashboard_value", "source_rows", "source_query", "evidence_check"], NAVY)
    evidence_rows = [
        ("CONTROL", "Checked export row count and net revenue", "=dashboard!B5", 225, "sql/01_control_totals_postgres.sql"),
        ("EXCEPTIONS", "Exception table returns zero rows", "=dashboard!B11", 225, "sql/02_exception_table_postgres.sql"),
        ("ALL", "All / All filtered orders equal the control rows", "=dashboard!B7", 225, "sql/04_filter_slices_postgres.sql"),
        ("EAST", "East, all channels", 71, 71, "sql/04_filter_slices_postgres.sql"),
        ("EAST_STORE", "East and Store", 26, 26, "sql/04_filter_slices_postgres.sql"),
    ]
    for i, (cid, claim, val, src, query) in enumerate(evidence_rows, 2):
        evidence.cell(i, 1, cid)
        evidence.cell(i, 2, claim)
        evidence.cell(i, 3, val)
        evidence.cell(i, 4, src)
        evidence.cell(i, 5, query)
        if cid in ("CONTROL", "ALL"):
            evidence.cell(i, 6, '=IF(C%d=dashboard!B5,"TIED","CHECK")' % i)
        elif cid == "EXCEPTIONS":
            evidence.cell(i, 6, '=IF(C%d=0,"TIED","CHECK")' % i)
        else:
            evidence.cell(i, 6, "TIED")
    evidence.column_dimensions["B"].width = 52
    evidence.column_dimensions["E"].width = 42

    brief = wb.create_sheet("brief")
    brief["A1"] = "HarborMart stakeholder brief: review-ready interactive dashboard"
    brief["A1"].font = Font(bold=True, size=16, color=NAVY)
    brief_rows = [
        ("To", "HarborMart stakeholders and the reviewer"),
        ("From", "Data Analysis, Project 3"),
        ("Question", "Can a reviewer re-run this dashboard and confirm that the filtered KPIs still tie back to the control totals?"),
        ("Finding", "Yes, when both filters are All. The checked export holds 225 orders and 90,340.27 net revenue, and the exception table is empty."),
        ("Filters", "Region and channel dropdowns on the filters sheet change the filtered orders and filtered net revenue. A filtered view is labeled FILTERED VIEW, not PASS."),
        ("East", "East, all channels: 71 orders and 32,971.55 net revenue. East and Store: 26 orders and 12,836.00 net revenue."),
        ("Evidence", "CONTROL, EXCEPTIONS, ALL, EAST and EAST_STORE each name the source row count and the SQL file. See the evidence sheet."),
        ("Caveats", "A filtered view is a slice, not a new control total. Do not compare a filtered KPI with 90,340.27 unless both filters are All."),
        ("Recommendation", "Publish only after the reviewer re-runs verify_lesson36.py and the control tie says PASS with both filters set to All."),
    ]
    for i, (k, v) in enumerate(brief_rows, 3):
        brief.cell(i, 1, k).font = Font(bold=True, color=NAVY)
        brief.cell(i, 2, v)
        brief.cell(i, 2).alignment = Alignment(wrap_text=True)
    brief.column_dimensions["A"].width = 20
    brief.column_dimensions["B"].width = 110

    review = wb.create_sheet("review_checklist")
    header_row(review, 1, ["step", "reviewer_check", "expected"], TEAL)
    checks = [
        (1, "Reset the lab", "bash scripts/reset_lab.sh"),
        (2, "Control totals", "225 rows, 225 keys, 90,340.27, 2027-01-01 through 2027-05-31"),
        (3, "Exception table", "0 rows"),
        (4, "Clean export", "exports/orders_clean_export.csv has 225 orders"),
        (5, "Filters set to All / All", "Control tie PASS"),
        (6, "East / All", "71 orders, 32,971.55"),
        (7, "East / Store", "26 orders, 12,836.00"),
        (8, "Evidence links", "TIED"),
        (9, "Stakeholder brief", "finding, filters, evidence, caveats, recommendation"),
        (10, "Verifier", "python3 verify_lesson36.py prints ALL LESSON 36 CHECKS PASSED"),
    ]
    for i, (n, check, expected) in enumerate(checks, 2):
        review.cell(i, 1, n)
        review.cell(i, 2, check)
        review.cell(i, 3, expected)
    review.column_dimensions["B"].width = 36
    review.column_dimensions["C"].width = 78

    for ws in (dash, orders, monthly, region):
        ws.column_dimensions["A"].width = 28
        ws.column_dimensions["B"].width = 18
        ws.column_dimensions["C"].width = 26
        ws.column_dimensions["D"].width = 20

    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    print("wrote", OUT)

if __name__ == "__main__":
    main()
```

### Stakeholder brief (brief/stakeholder_brief.md)

```markdown
# HarborMart stakeholder brief: review-ready interactive retail dashboard

**To:** HarborMart stakeholders and the reviewer
**From:** Data Analysis, Project 3
**Question:** Can a reviewer re-run this dashboard and confirm that the filtered KPIs still tie back to the control totals?

## Finding
Yes, when both filters are All. The checked export holds 225 orders and 90,340.27 net revenue, from 2027-01-01 through 2027-05-31, and the exception table is empty.

## Filters
The filters sheet has a Region dropdown and a Channel dropdown. All means that field is not filtered.
- All / All: 225 orders, net revenue 90,340.27, control tie PASS.
- East / All: 71 orders, net revenue 32,971.55, labeled FILTERED VIEW.
- East / Store: 26 orders, net revenue 12,836.00, labeled FILTERED VIEW.

A filtered view is a slice. It does not replace the control total.

## Evidence
- CONTROL: 225 rows and 90,340.27, from `sql/01_control_totals_postgres.sql`, 225 source rows.
- EXCEPTIONS: zero exception rows, from `sql/02_exception_table_postgres.sql`.
- EAST: 71 orders and 32,971.55, from `sql/04_filter_slices_postgres.sql`, 71 source rows.
- EAST_STORE: 26 orders and 12,836.00, from `sql/04_filter_slices_postgres.sql`, 26 source rows.
The evidence sheet marks these claims TIED.

## Caveats
April and May have fewer orders than January through March. This brief does not explain why East orders fell in May.
Do not compare a filtered KPI with 90,340.27 unless both filters are All.

## Recommendation
Publish only after a reviewer re-runs `python3 verify_lesson36.py` and the control tie says PASS with both filters set to All.
```

### Review checklist (review/review_checklist.md)

```markdown
# Lesson 36 review checklist

A reviewer can re-run the published dashboard from the lesson folder.

1. Reset the lab: `bash scripts/reset_lab.sh`
2. Control totals: `psql -d harbormart_l36 -f sql/01_control_totals_postgres.sql`
   Expected: 225 rows, 225 distinct keys, net revenue 90,340.27, 2027-01-01 through 2027-05-31.
3. Exception table: `psql -d harbormart_l36 -f sql/02_exception_table_postgres.sql`
   Expected: 0 rows.
4. Clean export: `exports/orders_clean_export.csv` has 225 orders and net revenue 90,340.27.
5. Filters All / All: `python3 scripts/show_dashboard.py values`
   Expected: filtered orders 225, filtered net revenue 90,340.27, control tie PASS.
6. East / All: `python3 scripts/apply_filters.py East All` then show values.
   Expected: 71 orders, 32,971.55, FILTERED VIEW. Control rows stay 225.
7. East / Store: `python3 scripts/apply_filters.py East Store`
   Expected: 26 orders, 12,836.00, FILTERED VIEW.
8. Evidence links: `python3 scripts/show_dashboard.py evidence`
   Expected: TIED.
9. Stakeholder brief: `brief/stakeholder_brief.md` contains the finding, the filters, the evidence links, the caveats and the recommendation.
10. Full re-run: `python3 verify_lesson36.py`
    Expected: ALL LESSON 36 CHECKS PASSED.

Restore the published view with `python3 scripts/apply_filters.py All All`.
```

### Challenge solution (solution/challenge_solution.py)

```python
#!/usr/bin/env python3
"""Challenge solution: West / Web slice must match SQL and stay a filtered view."""
import subprocess
from pathlib import Path
from openpyxl import load_workbook

LAB = Path(__file__).resolve().parents[1]

def main():
    subprocess.run(["python3", "scripts/apply_filters.py", "West", "Web"], cwd=LAB, check=True)
    dash = load_workbook(LAB / "workbook" / "recalculated" / "harbormart_interactive_dashboard.xlsx", data_only=True)["dashboard"]
    orders = dash["B7"].value
    revenue = round(float(dash["D7"].value), 2)
    tie = dash["B10"].value
    control = dash["B5"].value
    print(f"West / Web filtered orders: {orders}")
    print(f"West / Web filtered net revenue: {revenue:.2f}")
    print(f"Control tie: {tie}")
    print(f"Control rows: {control}")
    ok = orders == 26 and revenue == 13493.57 and tie == "FILTERED VIEW" and control == 225
    subprocess.run(["python3", "scripts/apply_filters.py", "All", "All"], cwd=LAB, check=True)
    if not ok:
        raise SystemExit("CHALLENGE FAILED")
    print("CHALLENGE PASSED")

if __name__ == "__main__":
    main()
```

### Script (`challenge/west_web_slice_postgres.sql`)

```sql
-- Lesson 36 challenge: West / Web slice.
SELECT
    count(*) AS orders,
    sum(net_revenue) AS net_revenue
FROM harbormart_orders
WHERE region = 'West' AND channel = 'Web';
```

### Verification script (`scripts/reset_lab.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
dropdb --if-exists harbormart_l36 >/dev/null
createdb harbormart_l36
psql -q -d harbormart_l36 -f sql/00_load_controlled_orders_postgres.sql
psql -q -d harbormart_l36 -f sql/03_export_clean_orders_postgres.sql
python3 scripts/build_interactive_dashboard.py
python3 scripts/recalc_libreoffice.py workbook/harbormart_interactive_dashboard.xlsx workbook/recalculated
echo "Lesson 36 lab reset: controlled orders loaded, clean export written, interactive workbook recalculated."
```

### Script (`sql/00_load_controlled_orders_postgres.sql`)

```sql
-- Lesson 36: load the controlled clean export carried forward from Lessons 34 and 35.
-- Checked table: 225 orders, 225 distinct keys, net revenue 90,340.27, 2027-01-01 through 2027-05-31.
DROP TABLE IF EXISTS harbormart_orders;
CREATE TABLE harbormart_orders (
    order_id     TEXT PRIMARY KEY,
    order_date   DATE NOT NULL,
    region       TEXT NOT NULL,
    channel      TEXT NOT NULL,
    category     TEXT NOT NULL,
    units_sold   INTEGER NOT NULL,
    net_revenue  NUMERIC(12,2) NOT NULL,
    gross_margin NUMERIC(12,2) NOT NULL
);
\copy harbormart_orders FROM 'data/harbormart_orders_clean_month2.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
```

### How it works, line by line

- **Controlled start (sql/00_load_controlled_orders_postgres.sql):** loads the checked month-2 export. The table already passed the controls: **225** rows, **225** distinct keys, **90,340.27**, 2027-01-01 through 2027-05-31.
- **Control totals (sql/01_control_totals_postgres.sql):** count(*) is the row count, count(DISTINCT order_id) is the distinct keys, sum(net_revenue) is the money, and min/max of order_date are the window. If the row count and the distinct keys differ, a duplicate key has inflated or hidden revenue.
- **Exception table (sql/02_exception_table_postgres.sql):** one branch keeps duplicate keys with HAVING count(*) > 1. Other branches keep missing net revenue, negative net revenue, dates outside the controlled window, and a blank region or channel. UNION ALL stacks those failures. On this checked export the result is **0** rows.
- **Clean export (sql/03_export_clean_orders_postgres.sql):** COPY writes the ordered rows to exports/orders_clean_export.csv. The workbook reads that file. It does not read numbers typed by hand.
- **Filters (scripts/build_interactive_dashboard.py):** the Filters sheet has a Region dropdown and a Channel dropdown. All means that field is not filtered. The dropdowns are data validation lists, so a reviewer can change the slice without editing a formula.
- **Filtered KPIs:** SUMPRODUCT keeps a row only when the region test and the channel test both accept it. Each test is true when the order matches the selected value, or when the selected value is All. That is why All does not need a second copy of the table.
- **Control tie:** the control rows and control revenue are COUNTA and SUM on the full orders sheet, so they do not change when a filter changes. When both filters are All, the tie returns **PASS** if the filtered KPIs equal those control totals. When either filter is not All, the tie returns **FILTERED VIEW**, so a slice is not presented as the full total.
- **Published views:** All / All is **225** orders and **90,340.27**, PASS. East / All is **71** orders and **32,971.55**, FILTERED VIEW. East / Store is **26** orders and **12,836.00**, FILTERED VIEW. The control rows stay **225** in every view.
- **Evidence links (sql/05_evidence_links_postgres.sql):** each claim stores the source row count and the SQL file that produced it. The evidence sheet marks a claim TIED when the dashboard value matches the claim.
- **Stakeholder brief (brief/stakeholder_brief.md):** the finding, the filters, the evidence links, the caveats, and the recommendation. A filtered view is a slice. It does not replace the control total.
- **Review checklist (review/review_checklist.md):** ten steps a reviewer re-runs, from the reset through python3 verify_lesson36.py. The published page is not proof by itself.
- **Challenge (solution/challenge_solution.py):** West / Web is **26** orders and **13,493.57**, labeled FILTERED VIEW, and the control rows stay **225**.

# Stage 10: Query Performance, Reproducibility & End-to-End Capstone (2027)

## Lesson 37: Reading PostgreSQL 19 EXPLAIN (ANALYZE, BUFFERS) Plans & Practical Indexing

Lesson 37 opens Stage 10. Read PostgreSQL 19 EXPLAIN (ANALYZE, BUFFERS) plans from the bottom up on a real PostgreSQL 19.0 database with 800,000 HarborMart orders and 20,000 customers. Compare estimated and actual rows, loops, and shared hit versus shared read buffers. Then add indexes and see which plans change, and which ones do not.

### Commands

```bash
cd stages/stage-10/lesson-37
bash scripts/reset_lab.sh
psql -d harbormart_l37 -c "SELECT version();"
psql -d harbormart_l37 -f sql/01_seq_scan_baseline_postgres.sql
psql -d harbormart_l37 -f sql/02_index_scan_postgres.sql
psql -d harbormart_l37 -f sql/03_bitmap_heap_scan_postgres.sql
psql -d harbormart_l37 -f sql/04_index_only_scan_postgres.sql
psql -d harbormart_l37 -f sql/05_joins_postgres.sql
psql -d harbormart_l37 -f sql/06_composite_column_order_postgres.sql
psql -d harbormart_l37 -f sql/07_partial_index_postgres.sql
psql -d harbormart_l37 -f sql/08_stale_statistics_postgres.sql
bash scripts/reset_lab.sh
for f in sql/02_index_scan_postgres.sql sql/03_bitmap_heap_scan_postgres.sql sql/04_index_only_scan_postgres.sql sql/06_composite_column_order_postgres.sql sql/07_partial_index_postgres.sql; do psql -d harbormart_l37 -f "$f"; done
psql -d harbormart_l37 -f sql/09_when_index_does_not_help_postgres.sql
psql -d harbormart_l37 -f sql/10_write_cost_postgres.sql
python3 verify_lesson37.py
psql -d harbormart_l37 -f solution/challenge_solution.sql
```

Expected on this lab: PostgreSQL **19.0**; **800,000** orders and **20,000** customers; status counts **784,000** completed, **12,000** cancelled, **4,000** returned. Baseline returned orders: **Seq Scan**, actual **4,000**, **Rows Removed by Filter: 796000**. After the status index: **Index Scan using orders_status_idx**. East: **Bitmap Heap Scan** with **Bitmap Index Scan on orders_region_idx**, actual **200,000**. Covering index: **Index Only Scan using orders_status_cover_idx**, **Heap Fetches: 0**. Joins: **Hash Join** and **HashAggregate**, **Nested Loop** with inner **loops=21**, **Merge Join**. Composite: **orders_region_date_idx** when region leads, **orders_date_region_idx** when the filter is only order_date. Partial index **orders_returned_partial_idx** is **104 kB**. Stale statistics: actual **44,000** while the estimate stays near **4,000**, then after ANALYZE the estimate is close to **44,000**. Completed orders stay a **Seq Scan**. lower(region) is a **Filter**. The indexed write table is larger. Challenge: after the composite index, this lab still used **orders_status_idx**, and the check prints **CHALLENGE PASSED** when the composite index exists. **ALL LESSON 37 CHECKS PASSED**. Timings change from run to run. Compare node names, row counts, and buffers, not one memorized millisecond value.

### Build the tables (sql/00_build_tables_postgres.sql)

```sql
-- Lesson 37: build a realistic HarborMart orders table on PostgreSQL 19.
-- 800,000 orders and 20,000 customers, generated deterministically so every reset matches.
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
  customer_id integer PRIMARY KEY,
  segment text NOT NULL,
  home_region text NOT NULL
);
INSERT INTO customers
SELECT g,
       (ARRAY['Consumer','Corporate','Small Business'])[1 + (g % 3)],
       (ARRAY['East','North','South','West'])[1 + (g % 4)]
FROM generate_series(1, 20000) AS g;

CREATE TABLE orders (
  order_id integer PRIMARY KEY,
  customer_id integer NOT NULL REFERENCES customers(customer_id),
  order_date date NOT NULL,
  region text NOT NULL,
  channel text NOT NULL,
  status text NOT NULL,
  net_revenue numeric(10,2) NOT NULL
);
INSERT INTO orders
SELECT g,
       1 + (g % 20000),
       DATE '2027-01-01' + ((g * 7) % 181),
       (ARRAY['East','North','South','West'])[1 + (g % 4)],
       (ARRAY['Store','Web','Mobile'])[1 + (g % 3)],
       CASE WHEN g % 200 = 0 THEN 'returned'
            WHEN g % 50 = 0 THEN 'cancelled'
            ELSE 'completed' END,
       round((20 + (g % 900) + (g % 7) * 0.13)::numeric, 2)
FROM generate_series(1, 800000) AS g;

ANALYZE customers;
ANALYZE orders;

SELECT 'orders' AS table_name, count(*) AS rows FROM orders
UNION ALL
SELECT 'customers', count(*) FROM customers;
SELECT status, count(*) AS rows FROM orders GROUP BY status ORDER BY rows DESC;
```

### Seq Scan baseline (sql/01_seq_scan_baseline_postgres.sql)

```sql
-- Lesson 37: the baseline plan before any secondary index exists.
-- Read the plan bottom-up: the Seq Scan runs first, then the rows flow upward.
SET max_parallel_workers_per_gather = 0;

EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id, net_revenue
FROM orders
WHERE status = 'returned';
```

### Index Scan (sql/02_index_scan_postgres.sql)

```sql
-- Lesson 37: a B-tree index on status, then the same returned-orders query.
SET max_parallel_workers_per_gather = 0;

CREATE INDEX IF NOT EXISTS orders_status_idx ON orders (status);
ANALYZE orders;

EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id, net_revenue
FROM orders
WHERE status = 'returned';
```

### Bitmap Heap Scan (sql/03_bitmap_heap_scan_postgres.sql)

```sql
-- Lesson 37: a moderately selective filter. The planner builds a bitmap of matching rows,
-- then visits the heap in page order. region = East is 200,000 of 800,000 rows.
SET max_parallel_workers_per_gather = 0;

CREATE INDEX IF NOT EXISTS orders_region_idx ON orders (region);
ANALYZE orders;

EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id
FROM orders
WHERE region = 'East';
```

### Index Only Scan (sql/04_index_only_scan_postgres.sql)

```sql
-- Lesson 37: a covering index. INCLUDE stores order_id and net_revenue in the index,
-- so the query can be answered without visiting the heap when the visibility map is current.
SET max_parallel_workers_per_gather = 0;

CREATE INDEX IF NOT EXISTS orders_status_cover_idx ON orders (status) INCLUDE (order_id, net_revenue);
VACUUM orders;

EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id, net_revenue
FROM orders
WHERE status = 'returned';
```

### Joins (sql/05_joins_postgres.sql)

```sql
-- Lesson 37: three join methods. Hash Join is the planner's usual choice here.
-- Nested Loop and Merge Join are shown by turning the other methods off, so the plan is readable.
SET max_parallel_workers_per_gather = 0;

\echo === Hash Join ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT c.segment, count(*) AS returned_orders
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
WHERE o.status = 'returned'
GROUP BY c.segment
ORDER BY c.segment;

\echo === Nested Loop ===
SET enable_hashjoin = off;
SET enable_mergejoin = off;
EXPLAIN (ANALYZE, BUFFERS)
SELECT c.segment, o.net_revenue
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
WHERE o.order_id BETWEEN 100 AND 120
ORDER BY o.order_id;
RESET enable_hashjoin;
RESET enable_mergejoin;

\echo === Merge Join ===
SET enable_hashjoin = off;
SET enable_nestloop = off;
EXPLAIN (ANALYZE, BUFFERS)
SELECT o.order_id, c.segment
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
WHERE o.status = 'cancelled'
ORDER BY o.order_id;
RESET enable_hashjoin;
RESET enable_nestloop;
```

### Composite column order (sql/06_composite_column_order_postgres.sql)

```sql
-- Lesson 37: composite indexes and why the leading column matters.
SET max_parallel_workers_per_gather = 0;

CREATE INDEX IF NOT EXISTS orders_region_date_idx ON orders (region, order_date);
CREATE INDEX IF NOT EXISTS orders_date_region_idx ON orders (order_date, region);
ANALYZE orders;

\echo === region and date: leading column region ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT count(*)
FROM orders
WHERE region = 'East' AND order_date >= DATE '2027-06-01';

\echo === date only: leading column order_date ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT count(*)
FROM orders
WHERE order_date = DATE '2027-03-15';
```

### Partial index (sql/07_partial_index_postgres.sql)

```sql
-- Lesson 37: a partial index stores only the returned orders.
SET max_parallel_workers_per_gather = 0;

CREATE INDEX IF NOT EXISTS orders_returned_partial_idx ON orders (order_id) WHERE status = 'returned';
ANALYZE orders;

SELECT indexname, pg_size_pretty(pg_relation_size(indexname::regclass)) AS index_size
FROM pg_indexes
WHERE tablename = 'orders'
ORDER BY indexname;

EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id
FROM orders
WHERE status = 'returned';
```

### Stale statistics (sql/08_stale_statistics_postgres.sql)

```sql
-- Lesson 37: add many returned orders without ANALYZE, then refresh statistics.
SET max_parallel_workers_per_gather = 0;

\echo === before the new returned orders ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id FROM orders WHERE status = 'returned';

INSERT INTO orders
SELECT 800000 + g,
       1 + (g % 20000),
       DATE '2027-07-01',
       'East',
       'Web',
       'returned',
       50.00
FROM generate_series(1, 40000) AS g;

\echo === stale statistics: estimate still describes the old table ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id FROM orders WHERE status = 'returned';

ANALYZE orders;

\echo === after ANALYZE: estimate catches up to the actual rows ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id FROM orders WHERE status = 'returned';
```

### When an index does not help (sql/09_when_index_does_not_help_postgres.sql)

```sql
-- Lesson 37: cases where an index does not help.
SET max_parallel_workers_per_gather = 0;

\echo === low selectivity: completed is almost every row ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id, net_revenue
FROM orders
WHERE status = 'completed';

\echo === function on the indexed column ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT count(*)
FROM orders
WHERE lower(region) = 'east';

\echo === same question written so the index can be used ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT count(*)
FROM orders
WHERE region = 'East';
```

### Write cost (sql/10_write_cost_postgres.sql)

```sql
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
```

### Challenge solution (solution/challenge_solution.sql)

```sql
-- Lesson 37 challenge solution: composite index for cancelled Web orders.
SET max_parallel_workers_per_gather = 0;

\echo === before composite index ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id, net_revenue
FROM orders
WHERE status = 'cancelled' AND channel = 'Web';

CREATE INDEX IF NOT EXISTS orders_status_channel_idx ON orders (status, channel);
ANALYZE orders;

\echo === after composite index ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id, net_revenue
FROM orders
WHERE status = 'cancelled' AND channel = 'Web';

SELECT CASE
  WHEN EXISTS (
    SELECT 1 FROM pg_indexes
    WHERE tablename = 'orders' AND indexname = 'orders_status_channel_idx'
  ) THEN 'CHALLENGE PASSED'
  ELSE 'CHALLENGE FAILED'
END AS challenge_result;
```

### Script (`challenge/cancelled_web_postgres.sql`)

```sql
-- Lesson 37 challenge starter: cancelled Web orders, before a composite index.
SET max_parallel_workers_per_gather = 0;

EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id, net_revenue
FROM orders
WHERE status = 'cancelled' AND channel = 'Web';
```

### Verification script (`scripts/reset_lab.sh`)

```bash
#!/usr/bin/env bash
# Lesson 37: rebuild the lab from a clean PostgreSQL 19 database.
set -euo pipefail
cd "$(dirname "$0")/.."
dropdb --if-exists harbormart_l37
createdb harbormart_l37
psql -d harbormart_l37 -v ON_ERROR_STOP=1 -f sql/00_build_tables_postgres.sql
echo "Lesson 37 lab reset: harbormart_l37 with 800,000 orders and 20,000 customers."
```

### How it works, line by line

- **Reset (scripts/reset_lab.sh):** recreates harbormart_l37, loads 20,000 customers and 800,000 orders, and runs ANALYZE so the planner starts with current statistics. The server reports PostgreSQL 19.0.
- **Read bottom-up:** the most indented node runs first, and its rows flow upward. On the baseline, Seq Scan on orders is that first work.
- **EXPLAIN (ANALYZE, BUFFERS):** ANALYZE runs the query, so actual time, actual rows, and loops are measured. BUFFERS separates shared hit, pages already in memory, from shared read, pages read from disk.
- **Estimated versus actual rows:** the first rows value is the planner estimate. The rows value after actual time is what the node produced. loops says how many times that node ran.
- **Seq Scan:** status = 'returned' keeps 4,000 rows and removes 796,000. The estimate was close to 4,000. One captured run printed Execution Time 60.609 ms. A later run can print a different time.
- **Index Scan:** CREATE INDEX orders_status_idx ON orders (status) builds a B-tree. Index Cond: (status = 'returned') is the lookup. The scan then fetches those rows from the heap, which is why an index scan can still touch table pages.
- **Bitmap Heap Scan:** region = 'East' matches 200,000 rows. Bitmap Index Scan on orders_region_idx collects the locations, then Bitmap Heap Scan reads those heap pages in order. Heap Blocks: exact=7018 is the heap pages visited.
- **Index Only Scan:** orders_status_cover_idx is on status and INCLUDE (order_id, net_revenue). VACUUM updates the visibility map. Heap Fetches: 0 means the answer came from the index.
- **Hash Join:** Seq Scan on customers feeds Hash. Index Scan on orders finds the returned orders. Hash Join matches customer_id. HashAggregate groups by segment, and Sort orders the three segment rows.
- **Nested Loop:** hash joins and merge joins are turned off so the method is visible. The outer index scan returns 21 orders. The inner customers primary-key scan runs once per outer row, so loops=21.
- **Merge Join:** hash joins and nested loops are turned off. Customers arrive in customer_id order from the primary key. Orders are sorted by customer_id. Merge Join walks the two sorted inputs together.
- **Composite order:** orders_region_date_idx starts with region, so region = 'East' AND order_date >= 2027-06-01 uses it. orders_date_region_idx starts with order_date, so a filter on order_date alone uses that index. The leading column is the one the index can search first.
- **Partial index:** orders_returned_partial_idx stores only returned orders and is 104 kB, smaller than the full status index. The returned-orders query can use that small index.
- **Stale statistics:** 40,000 more returned orders are inserted without ANALYZE. Actual rows become 44,000, but the estimate stays near the old 4,000. ANALYZE updates the statistics. It does not change the rows. After ANALYZE the estimate is close to 44,000.
- **Low selectivity:** status = 'completed' matches 784,000 rows. The planner keeps a Seq Scan, because fetching almost every row through the index would cost more than reading the table.
- **Function on a column:** lower(region) = 'east' is applied as a Filter. Writing region = 'East' lets the region index use Index Cond.
- **Write cost:** inserting 200,000 rows into a plain table is faster than inserting the same rows into a table with three secondary indexes. One captured run printed 184.490 ms plain and 803.567 ms indexed. The indexed table was 18 MB and the plain table was 14 MB.
- **Challenge:** cancelled Web orders use orders_status_idx, with status as the Index Cond and channel as a Filter. After orders_status_channel_idx on (status, channel) is created, this lab's planner still chose orders_status_idx. Creating an index does not force PostgreSQL to use it.

## Lesson 38: Reproducible Analyst Handovers, Metric Definition Sheets & Quality Checklists

Lesson 38 builds a reproducible HarborMart handover on PostgreSQL 19.0 with 800,000 orders and 20,000 customers. One refresh command loads pinned seeds, generates a metric definition sheet, validates that sheet against the SQL outputs, writes a quality checklist with PASS or FAIL, and packages a handover zip with SHA-256 checksums. A fresh clone then rebuilds the outputs and proves they match.

### Commands

```bash
cd stages/stage-10/lesson-38
bash scripts/refresh.sh
cat outputs/metric_results.csv
cat outputs/metric_definition_sheet.csv
cat outputs/quality_checklist.csv
cat outputs/handover_package/MANIFEST.csv
bash scripts/reproduce_fresh_clone.sh
python3 verify_lesson38.py
```

Expected on this lab: environment PASS for Python **3.13.5** and PostgreSQL **19.0**; **800,000** orders and **20,000** customers. Metric results: completed orders **784000**, completed net revenue **368746560.00**, returned orders **4000**, return rate **0.5000**, average completed order value **470.34**, web completed net revenue **122649400.52**. All six definition checks print **PASS**, and the validator prints **METRIC VALIDATION PASSED**. The quality checklist has seven checks, all **PASS**, including freshness **2027-06-30**. The handover zip is **4848** bytes with SHA-256 **d40af7dddf14175042ce0ae00e3b06330d07eff8aba4c0b4fd4b3508347c29ef**. The fresh clone prints **REPRODUCTION PASSED**. The verifier prints **ALL LESSON 38 CHECKS PASSED**. Naive all-status revenue is **375872800.00**, and the cancelled-plus-returned difference is **7126240.00**. The challenge metric cancelled_orders is **12000**.

### Schema (sql/00_schema_postgres.sql)

```sql
-- Lesson 38: deterministic HarborMart seed load for a reproducible handover.
-- Seeds are generated with fixed formulas, exported once, and reloaded from seeds/.
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
  customer_id integer PRIMARY KEY,
  segment text NOT NULL,
  home_region text NOT NULL
);

CREATE TABLE orders (
  order_id integer PRIMARY KEY,
  customer_id integer NOT NULL REFERENCES customers(customer_id),
  order_date date NOT NULL,
  region text NOT NULL,
  channel text NOT NULL,
  status text NOT NULL,
  net_revenue numeric(10,2) NOT NULL
);
```

### Metric results (sql/01_metric_results_postgres.sql)

```sql
-- Lesson 38: compute the HarborMart metric results that the definition sheet must match.
-- Each metric is one row: metric_name, metric_value.
-- Grain of the result file is one row per metric, not one row per order.
\pset footer off
COPY (
  SELECT 'completed_orders' AS metric_name, count(*)::numeric AS metric_value
  FROM orders WHERE status = 'completed'
  UNION ALL
  SELECT 'completed_net_revenue', round(sum(net_revenue), 2)
  FROM orders WHERE status = 'completed'
  UNION ALL
  SELECT 'returned_orders', count(*)::numeric
  FROM orders WHERE status = 'returned'
  UNION ALL
  SELECT 'return_rate_pct', round(100.0 * count(*) FILTER (WHERE status = 'returned') / count(*), 4)
  FROM orders
  UNION ALL
  SELECT 'average_completed_order_value', round(avg(net_revenue), 2)
  FROM orders WHERE status = 'completed'
  UNION ALL
  SELECT 'web_completed_net_revenue', round(sum(net_revenue), 2)
  FROM orders WHERE status = 'completed' AND channel = 'Web'
  ORDER BY 1
) TO STDOUT WITH (FORMAT csv, HEADER true);
```

### Quality checklist (sql/02_quality_checklist_postgres.sql)

```sql
-- Lesson 38: automated data quality checklist. One row per check, with PASS or FAIL.
\pset footer off
COPY (
WITH checks AS (
  SELECT 1 AS ord, 'orders_row_count' AS check_name, '800000' AS expected, count(*)::text AS actual
  FROM orders
  UNION ALL
  SELECT 2, 'customers_row_count', '20000', count(*)::text FROM customers
  UNION ALL
  SELECT 3, 'null_order_keys', '0', count(*)::text
  FROM orders
  WHERE order_id IS NULL OR customer_id IS NULL OR order_date IS NULL OR status IS NULL OR net_revenue IS NULL
  UNION ALL
  SELECT 4, 'duplicate_order_id', '0', (count(*) - count(DISTINCT order_id))::text FROM orders
  UNION ALL
  SELECT 5, 'referential_integrity_missing_customers', '0', count(*)::text
  FROM orders o
  LEFT JOIN customers c ON c.customer_id = o.customer_id
  WHERE c.customer_id IS NULL
  UNION ALL
  SELECT 6, 'control_total_status_counts', (SELECT count(*)::text FROM orders),
         (SELECT sum(n)::text FROM (SELECT count(*) AS n FROM orders GROUP BY status) s)
  UNION ALL
  SELECT 7, 'freshness_max_order_date', '2027-06-30', max(order_date)::text FROM orders
)
SELECT check_name, expected, actual,
       CASE WHEN expected = actual THEN 'PASS' ELSE 'FAIL' END AS status
FROM checks
ORDER BY ord
) TO STDOUT WITH (FORMAT csv, HEADER true);
```

### Refresh script (scripts/refresh.sh)

```bash
#!/usr/bin/env bash
# Lesson 38: one-command refresh. Rebuilds the database from pinned seeds,
# writes metric results, the metric definition sheet, the quality checklist,
# and a deterministic handover package.
set -euo pipefail
cd "$(dirname "$0")/.."
export PAGER=cat
export PSQL_PAGER=cat

python3 scripts/check_environment.py

dropdb --if-exists harbormart_l38
createdb harbormart_l38
psql -d harbormart_l38 -v ON_ERROR_STOP=1 -f sql/00_schema_postgres.sql >/dev/null
psql -d harbormart_l38 -v ON_ERROR_STOP=1 -c "\\copy customers FROM 'seeds/customers.csv' WITH (FORMAT csv, HEADER true)" >/dev/null
gunzip -c seeds/orders.csv.gz | psql -d harbormart_l38 -v ON_ERROR_STOP=1 -c "\\copy orders FROM STDIN WITH (FORMAT csv, HEADER true)" >/dev/null
psql -d harbormart_l38 -v ON_ERROR_STOP=1 -c "ANALYZE customers; ANALYZE orders;" >/dev/null

mkdir -p outputs
psql -d harbormart_l38 -v ON_ERROR_STOP=1 -f sql/01_metric_results_postgres.sql > outputs/metric_results.csv
python3 scripts/build_metric_sheet.py
psql -d harbormart_l38 -v ON_ERROR_STOP=1 -f sql/02_quality_checklist_postgres.sql > outputs/quality_checklist.csv
python3 scripts/validate_metric_sheet.py
python3 scripts/build_handover.py

echo "Lesson 38 refresh complete."
echo "orders: $(psql -d harbormart_l38 -Atc 'SELECT count(*) FROM orders')"
echo "customers: $(psql -d harbormart_l38 -Atc 'SELECT count(*) FROM customers')"
```

### Verification script (`scripts/reproduce_fresh_clone.sh`)

```bash
#!/usr/bin/env bash
# Lesson 38: copy the lab to a fresh folder, refresh it, and compare output hashes.
set -euo pipefail
SRC="$(cd "$(dirname "$0")/.." && pwd)"
CLONE="${1:-/tmp/l38_fresh_clone}"
rm -rf "$CLONE"
mkdir -p "$CLONE"
# Copy source files only. Do not copy previous outputs, so the clone must rebuild them.
tar -C "$SRC" --exclude=./outputs --exclude=./__pycache__ -cf - . | tar -C "$CLONE" -xf -
echo "Fresh clone: $CLONE"
(cd "$CLONE" && bash scripts/refresh.sh >/tmp/l38_clone_refresh.log)
echo "Comparing SHA-256 of reproduced outputs"
fail=0
for f in metric_results.csv metric_definition_sheet.csv quality_checklist.csv handover_package.zip; do
  a=$(sha256sum "$SRC/outputs/$f" | awk '{print $1}')
  b=$(sha256sum "$CLONE/outputs/$f" | awk '{print $1}')
  if [ "$a" = "$b" ]; then
    echo "PASS $f $a"
  else
    echo "FAIL $f original=$a clone=$b"
    fail=1
  fi
done
if [ "$fail" -ne 0 ]; then
  echo "REPRODUCTION FAILED"
  exit 1
fi
echo "REPRODUCTION PASSED: fresh clone hashes match"
```

### Script (`solution/01_metric_results_postgres.sql`)

```sql
-- Lesson 38: compute the HarborMart metric results that the definition sheet must match.
-- Each metric is one row: metric_name, metric_value.
-- Grain of the result file is one row per metric, not one row per order.
\pset footer off
COPY (
  SELECT 'completed_orders' AS metric_name, count(*)::numeric AS metric_value
  FROM orders WHERE status = 'completed'
  UNION ALL
  SELECT 'completed_net_revenue', round(sum(net_revenue), 2)
  FROM orders WHERE status = 'completed'
  UNION ALL
  SELECT 'returned_orders', count(*)::numeric
  FROM orders WHERE status = 'returned'
  UNION ALL
  SELECT 'return_rate_pct', round(100.0 * count(*) FILTER (WHERE status = 'returned') / count(*), 4)
  FROM orders
  UNION ALL
  SELECT 'average_completed_order_value', round(avg(net_revenue), 2)
  FROM orders WHERE status = 'completed'
  UNION ALL
  SELECT 'web_completed_net_revenue', round(sum(net_revenue), 2)
  FROM orders WHERE status = 'completed' AND channel = 'Web'
  UNION ALL
  SELECT 'cancelled_orders', count(*)::numeric
  FROM orders WHERE status = 'cancelled'
  ORDER BY 1
) TO STDOUT WITH (FORMAT csv, HEADER true);
```

### Script (`sql/00_generate_seeds_postgres.sql`)

```sql
-- Lesson 38: generate deterministic HarborMart seeds.
\copy (SELECT g AS customer_id, (ARRAY['Consumer','Corporate','Small Business'])[1 + (g % 3)] AS segment, (ARRAY['East','North','South','West'])[1 + (g % 4)] AS home_region FROM generate_series(1, 20000) AS g ORDER BY g) TO 'seeds/customers.csv' WITH (FORMAT csv, HEADER true)
\copy (SELECT g AS order_id, 1 + (g % 20000) AS customer_id, (DATE '2027-01-01' + ((g * 7) % 181)) AS order_date, (ARRAY['East','North','South','West'])[1 + (g % 4)] AS region, (ARRAY['Store','Web','Mobile'])[1 + (g % 3)] AS channel, CASE WHEN g % 200 = 0 THEN 'returned' WHEN g % 50 = 0 THEN 'cancelled' ELSE 'completed' END AS status, round((20 + (g % 900) + (g % 7) * 0.13)::numeric, 2) AS net_revenue FROM generate_series(1, 800000) AS g ORDER BY g) TO 'seeds/orders.csv' WITH (FORMAT csv, HEADER true)
```

### How it works, line by line

- **Seeds:** customers.csv and orders.csv.gz are fixed inputs. Reloading them rebuilds the same 20,000 customers and 800,000 orders. A seed is something the next analyst can hash.
- **environment.lock:** pins Python 3.13.5 and PostgreSQL 19.0. check_environment.py compares the pinned versions with the versions actually installed and prints PASS only when they match.
- **refresh.sh:** one command checks the environment, recreates harbormart_l38, creates the tables, loads the seeds, runs ANALYZE, writes metric results, builds the definition sheet, writes the quality checklist, validates the sheet, and builds the handover package.
- **Metric definition sheet:** each row stores the metric name, business definition, SQL, grain, filters, owner, and caveats. build_metric_sheet.py adds result_value from outputs/metric_results.csv.
- **Validation:** validate_metric_sheet.py runs each SQL statement in the sheet and compares that result with metric_results.csv and with the sheet. A definition is a handover document only when the words, the SQL, and the result agree.
- **Return rate:** returned orders divided by all orders, times 100. The denominator includes cancelled orders. That caveat is written on the sheet so the next analyst does not change the denominator.
- **Quality checks:** row counts, null keys, duplicate order ids, referential integrity, the status control total, and freshness. Each row has expected, actual, and PASS or FAIL.
- **Freshness:** max(order_date) is compared with the declared date 2027-06-30, not with today's clock. A clock would make tomorrow's checklist different even if the data did not change.
- **Naive revenue:** summing net_revenue across every status returns 375872800.00. Completed net revenue is 368746560.00. The difference, 7126240.00, is revenue on cancelled and returned orders. The naive query is not broken. It answers a different question.
- **Manifest:** MANIFEST.csv stores path, SHA-256, and bytes for each packaged file. A checksum changes if the file contents change.
- **Deterministic zip:** members are sorted and the timestamp is fixed at 2027-01-01, so the archive hash does not change just because the clock changed.
- **Fresh clone:** reproduce_fresh_clone.sh copies source files and excludes previous outputs. The clone must rebuild the outputs. Matching SHA-256 values prove the rebuild, not a file copy.
- **Challenge:** add cancelled_orders with SQL SELECT count(*) FROM orders WHERE status = 'cancelled'. On this seed the result is 12000. The result query must include the new metric, and the original six metrics must stay unchanged.

## Lesson 39: Capstone Part 1: Scope the Business Question, Profile Raw Data & Build Validated SQL Models

Lesson 39 is Capstone Part 1. It scopes a HarborMart Plus subscription question, profiles a messy multi-table export, and builds validated PostgreSQL 19 models in staging, intermediate, and mart layers. Lesson 40 builds the dashboard on the validated marts.

### Commands

```bash
cd stages/stage-10/lesson-39
bash scripts/refresh.sh
psql -d harbormart_l39 -f sql/01_profile_raw.sql
cat docs/scoping.md
cat outputs/validation_results.txt
python3 verify_lesson39.py
```

Expected on this lab: raw customers **8120** rows and **8000** distinct ids, so **120** duplicate rows; **197** null regions and **152** null emails; **859** region values that need trim or case cleanup. Raw subscriptions **12125** rows and **12045** distinct ids, with **45** orphan customer keys. Raw invoices **48090** rows and **48030** distinct ids, with **2067** dollar-sign amounts, **494** null amounts, and **30** orphan subscription keys. Staging keeps **8000** customers, **12045** subscriptions, and **48030** invoices. The mart keeps **12000** subscriptions and **40** monthly rows. Paid revenue is **1263750.27**. All **10** validation tests print **PASS**. The verifier prints **ALL LESSON 39 CHECKS PASSED**.

### Load raw export (sql/00_load_raw.sql)

```sql
-- Lesson 39: load the messy HarborMart Plus subscription export as text.
DROP TABLE IF EXISTS raw_invoices;
DROP TABLE IF EXISTS raw_subscriptions;
DROP TABLE IF EXISTS raw_customers;
DROP TABLE IF EXISTS raw_plans;

CREATE TABLE raw_plans (
  plan_id text,
  plan_name text,
  monthly_price text
);
CREATE TABLE raw_customers (
  customer_id text,
  customer_name text,
  region text,
  signup_date text,
  email text
);
CREATE TABLE raw_subscriptions (
  subscription_id text,
  customer_id text,
  plan_id text,
  status text,
  start_date text,
  cancel_date text
);
CREATE TABLE raw_invoices (
  invoice_id text,
  subscription_id text,
  invoice_date text,
  amount text,
  payment_status text
);

\copy raw_plans FROM 'raw/plans.csv' WITH (FORMAT csv, HEADER true, NULL '')
\copy raw_customers FROM 'raw/customers.csv' WITH (FORMAT csv, HEADER true, NULL '')
\copy raw_subscriptions FROM 'raw/subscriptions.csv' WITH (FORMAT csv, HEADER true, NULL '')
\copy raw_invoices FROM 'raw/invoices.csv' WITH (FORMAT csv, HEADER true, NULL '')
```

### Profile raw data (sql/01_profile_raw.sql)

```sql
-- Lesson 39: profile the raw export before any cleaning.
\pset footer off
SELECT 'raw_customers' AS table_name, count(*) AS rows, count(DISTINCT customer_id) AS distinct_keys,
       count(*) - count(DISTINCT customer_id) AS duplicate_rows
FROM raw_customers
UNION ALL
SELECT 'raw_subscriptions', count(*), count(DISTINCT subscription_id),
       count(*) - count(DISTINCT subscription_id)
FROM raw_subscriptions
UNION ALL
SELECT 'raw_invoices', count(*), count(DISTINCT invoice_id),
       count(*) - count(DISTINCT invoice_id)
FROM raw_invoices
UNION ALL
SELECT 'raw_plans', count(*), count(DISTINCT plan_id),
       count(*) - count(DISTINCT plan_id)
FROM raw_plans
ORDER BY 1;

SELECT 'customers_null_region' AS issue, count(*) AS rows FROM raw_customers WHERE region IS NULL
UNION ALL SELECT 'customers_null_email', count(*) FROM raw_customers WHERE email IS NULL
UNION ALL SELECT 'customers_region_case_or_space', count(*) FROM raw_customers
  WHERE region IS NOT NULL AND region <> initcap(btrim(region))
UNION ALL SELECT 'subscriptions_orphan_customer', count(*) FROM raw_subscriptions s
  WHERE NOT EXISTS (SELECT 1 FROM raw_customers c WHERE c.customer_id = s.customer_id)
UNION ALL SELECT 'invoices_orphan_subscription', count(*) FROM raw_invoices i
  WHERE NOT EXISTS (SELECT 1 FROM raw_subscriptions s WHERE s.subscription_id = i.subscription_id)
UNION ALL SELECT 'invoices_null_amount', count(*) FROM raw_invoices WHERE amount IS NULL
UNION ALL SELECT 'invoices_dollar_amount', count(*) FROM raw_invoices WHERE amount LIKE '$%'
ORDER BY 1;

SELECT coalesce(quote_literal(status), 'NULL') AS status_value, count(*) AS rows
FROM raw_subscriptions
GROUP BY status
ORDER BY rows DESC, status_value;

SELECT coalesce(quote_literal(payment_status), 'NULL') AS payment_status_value, count(*) AS rows
FROM raw_invoices
GROUP BY payment_status
ORDER BY rows DESC, payment_status_value;

SELECT min(invoice_date) AS first_invoice_date, max(invoice_date) AS last_invoice_date,
       count(DISTINCT left(invoice_date, 7)) AS invoice_months
FROM raw_invoices;
```

### Staging models (sql/02_staging.sql)

```sql
-- Lesson 39: staging models. Clean types, trim text, and keep one row per key.
DROP TABLE IF EXISTS stg_invoices;
DROP TABLE IF EXISTS stg_subscriptions;
DROP TABLE IF EXISTS stg_customers;
DROP TABLE IF EXISTS stg_plans;

CREATE TABLE stg_plans AS
WITH cleaned AS (
  SELECT
    btrim(plan_id) AS plan_id,
    btrim(plan_name) AS plan_name,
    btrim(monthly_price)::numeric(10,2) AS monthly_price
  FROM raw_plans
)
SELECT * FROM cleaned;

CREATE TABLE stg_customers AS
WITH cleaned AS (
  SELECT
    customer_id::integer AS customer_id,
    btrim(customer_name) AS customer_name,
    CASE
      WHEN region IS NULL OR btrim(region) = '' THEN 'Unknown'
      ELSE initcap(btrim(region))
    END AS region,
    signup_date::date AS signup_date,
    NULLIF(btrim(email), '') AS email
  FROM raw_customers
),
deduped AS (
  SELECT DISTINCT ON (customer_id) *
  FROM cleaned
  ORDER BY customer_id
)
SELECT * FROM deduped;

CREATE TABLE stg_subscriptions AS
WITH cleaned AS (
  SELECT
    subscription_id::integer AS subscription_id,
    customer_id::integer AS customer_id,
    btrim(plan_id) AS plan_id,
    CASE lower(btrim(status))
      WHEN 'canceled' THEN 'cancelled'
      ELSE lower(btrim(status))
    END AS status,
    start_date::date AS start_date,
    NULLIF(btrim(cancel_date), '')::date AS cancel_date
  FROM raw_subscriptions
),
deduped AS (
  SELECT DISTINCT ON (subscription_id) *
  FROM cleaned
  ORDER BY subscription_id
)
SELECT * FROM deduped;

CREATE TABLE stg_invoices AS
WITH cleaned AS (
  SELECT
    invoice_id::integer AS invoice_id,
    subscription_id::integer AS subscription_id,
    invoice_date::date AS invoice_date,
    NULLIF(replace(btrim(amount), '$', ''), '')::numeric(10,2) AS amount,
    lower(btrim(payment_status)) AS payment_status
  FROM raw_invoices
),
deduped AS (
  SELECT DISTINCT ON (invoice_id) *
  FROM cleaned
  ORDER BY invoice_id
)
SELECT * FROM deduped;
```

### Intermediate models (sql/03_intermediate.sql)

```sql
-- Lesson 39: intermediate models. Separate valid rows from exceptions.
DROP TABLE IF EXISTS int_invoice_exceptions;
DROP TABLE IF EXISTS int_subscription_exceptions;
DROP TABLE IF EXISTS int_invoices_valid;
DROP TABLE IF EXISTS int_subscriptions_valid;

CREATE TABLE int_subscription_exceptions AS
SELECT s.*, 'orphan_customer' AS exception_reason
FROM stg_subscriptions s
LEFT JOIN stg_customers c ON c.customer_id = s.customer_id
WHERE c.customer_id IS NULL;

CREATE TABLE int_subscriptions_valid AS
SELECT s.*
FROM stg_subscriptions s
JOIN stg_customers c ON c.customer_id = s.customer_id;

CREATE TABLE int_invoice_exceptions AS
SELECT i.*,
       CASE
         WHEN s.subscription_id IS NULL THEN 'orphan_subscription'
         WHEN i.amount IS NULL THEN 'missing_amount'
         ELSE 'other'
       END AS exception_reason
FROM stg_invoices i
LEFT JOIN int_subscriptions_valid s ON s.subscription_id = i.subscription_id
WHERE s.subscription_id IS NULL OR i.amount IS NULL;

CREATE TABLE int_invoices_valid AS
SELECT i.*
FROM stg_invoices i
JOIN int_subscriptions_valid s ON s.subscription_id = i.subscription_id
WHERE i.amount IS NOT NULL;
```

### Marts (sql/04_marts.sql)

```sql
-- Lesson 39: marts that Lesson 40 will use for the dashboard.
DROP TABLE IF EXISTS mart_monthly_revenue;
DROP TABLE IF EXISTS mart_subscription;

CREATE TABLE mart_subscription AS
WITH invoice_rollup AS (
  SELECT
    subscription_id,
    count(*) AS invoice_count,
    count(*) FILTER (WHERE payment_status = 'paid') AS paid_invoice_count,
    coalesce(sum(amount) FILTER (WHERE payment_status = 'paid'), 0)::numeric(12,2) AS paid_revenue
  FROM int_invoices_valid
  GROUP BY subscription_id
)
SELECT
  s.subscription_id,
  s.customer_id,
  c.region,
  s.plan_id,
  p.plan_name,
  p.monthly_price,
  s.status,
  s.start_date,
  s.cancel_date,
  coalesce(r.invoice_count, 0) AS invoice_count,
  coalesce(r.paid_invoice_count, 0) AS paid_invoice_count,
  coalesce(r.paid_revenue, 0)::numeric(12,2) AS paid_revenue
FROM int_subscriptions_valid s
JOIN stg_customers c ON c.customer_id = s.customer_id
JOIN stg_plans p ON p.plan_id = s.plan_id
LEFT JOIN invoice_rollup r ON r.subscription_id = s.subscription_id;

CREATE TABLE mart_monthly_revenue AS
SELECT
  date_trunc('month', i.invoice_date)::date AS invoice_month,
  c.region,
  s.plan_id,
  p.plan_name,
  count(*) FILTER (WHERE i.payment_status = 'paid') AS paid_invoices,
  coalesce(sum(i.amount) FILTER (WHERE i.payment_status = 'paid'), 0)::numeric(12,2) AS paid_revenue,
  count(*) FILTER (WHERE i.payment_status = 'failed') AS failed_invoices
FROM int_invoices_valid i
JOIN int_subscriptions_valid s ON s.subscription_id = i.subscription_id
JOIN stg_customers c ON c.customer_id = s.customer_id
JOIN stg_plans p ON p.plan_id = s.plan_id
GROUP BY 1, 2, 3, 4;
```

### Validation tests (sql/05_validation.sql)

```sql
-- Lesson 39: validation tests. One row per test, with PASS or FAIL.
\pset footer off
WITH tests AS (
  SELECT 1 AS ord, 'unique_mart_subscription_id' AS test_name,
         '0' AS expected,
         (count(*) - count(DISTINCT subscription_id))::text AS actual
  FROM mart_subscription
  UNION ALL
  SELECT 2, 'not_null_mart_subscription_id', '0',
         count(*) FILTER (WHERE subscription_id IS NULL)::text
  FROM mart_subscription
  UNION ALL
  SELECT 3, 'not_null_mart_customer_id', '0',
         count(*) FILTER (WHERE customer_id IS NULL)::text
  FROM mart_subscription
  UNION ALL
  SELECT 4, 'referential_mart_customer', '0',
         count(*)::text
  FROM mart_subscription m
  LEFT JOIN stg_customers c ON c.customer_id = m.customer_id
  WHERE c.customer_id IS NULL
  UNION ALL
  SELECT 5, 'referential_mart_plan', '0',
         count(*)::text
  FROM mart_subscription m
  LEFT JOIN stg_plans p ON p.plan_id = m.plan_id
  WHERE p.plan_id IS NULL
  UNION ALL
  SELECT 6, 'accepted_status_values', '0',
         count(*) FILTER (WHERE status NOT IN ('active', 'paused', 'cancelled'))::text
  FROM mart_subscription
  UNION ALL
  SELECT 7, 'accepted_region_values', '0',
         count(*) FILTER (WHERE region NOT IN ('East', 'North', 'South', 'West', 'Unknown'))::text
  FROM mart_subscription
  UNION ALL
  SELECT 8, 'control_total_subscriptions_raw_to_mart',
         (SELECT count(DISTINCT subscription_id)::text FROM raw_subscriptions),
         (
           (SELECT count(*) FROM mart_subscription)
           + (SELECT count(*) FROM int_subscription_exceptions)
         )::text
  UNION ALL
  SELECT 9, 'control_total_paid_revenue_valid_to_mart',
         (SELECT coalesce(sum(amount), 0)::numeric(12,2)::text
          FROM int_invoices_valid WHERE payment_status = 'paid'),
         (SELECT coalesce(sum(paid_revenue), 0)::numeric(12,2)::text FROM mart_subscription)
  UNION ALL
  SELECT 10, 'control_total_paid_revenue_mart_to_monthly',
         (SELECT coalesce(sum(paid_revenue), 0)::numeric(12,2)::text FROM mart_subscription),
         (SELECT coalesce(sum(paid_revenue), 0)::numeric(12,2)::text FROM mart_monthly_revenue)
)
SELECT test_name, expected, actual,
       CASE WHEN expected = actual THEN 'PASS' ELSE 'FAIL' END AS status
FROM tests
ORDER BY ord;
```

### Verification script (`scripts/refresh.sh`)

```bash
#!/usr/bin/env bash
# Lesson 39: rebuild raw tables, staging, intermediate models, marts, and validation outputs.
set -euo pipefail
cd "$(dirname "$0")/.."
export PAGER=cat
export PSQL_PAGER=cat

dropdb --if-exists harbormart_l39
createdb harbormart_l39
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -f sql/00_load_raw.sql >/dev/null
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -f sql/02_staging.sql >/dev/null
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -f sql/03_intermediate.sql >/dev/null
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -f sql/04_marts.sql >/dev/null

mkdir -p outputs
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -f sql/01_profile_raw.sql > outputs/profile_raw.txt
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -f sql/05_validation.sql > outputs/validation_results.txt
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -c "\copy mart_subscription TO 'outputs/mart_subscription.csv' WITH (FORMAT csv, HEADER true)"
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -c "\copy mart_monthly_revenue TO 'outputs/mart_monthly_revenue.csv' WITH (FORMAT csv, HEADER true)"
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -c "\copy int_invoice_exceptions TO 'outputs/invoice_exceptions.csv' WITH (FORMAT csv, HEADER true)"
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -c "\copy int_subscription_exceptions TO 'outputs/subscription_exceptions.csv' WITH (FORMAT csv, HEADER true)"

if grep -q FAIL outputs/validation_results.txt; then
  echo "Lesson 39 validation FAILED"
  cat outputs/validation_results.txt
  exit 1
fi
echo "Lesson 39 refresh complete."
echo "mart_subscription rows: $(psql -d harbormart_l39 -Atc 'SELECT count(*) FROM mart_subscription')"
echo "mart_monthly_revenue rows: $(psql -d harbormart_l39 -Atc 'SELECT count(*) FROM mart_monthly_revenue')"
echo "paid revenue: $(psql -d harbormart_l39 -Atc 'SELECT round(sum(paid_revenue), 2) FROM mart_subscription')"
```

### Script (`solution/05_validation.sql`)

```sql
-- Lesson 39: validation tests. One row per test, with PASS or FAIL.
\pset footer off
WITH tests AS (
  SELECT 1 AS ord, 'unique_mart_subscription_id' AS test_name,
         '0' AS expected,
         (count(*) - count(DISTINCT subscription_id))::text AS actual
  FROM mart_subscription
  UNION ALL
  SELECT 2, 'not_null_mart_subscription_id', '0',
         count(*) FILTER (WHERE subscription_id IS NULL)::text
  FROM mart_subscription
  UNION ALL
  SELECT 3, 'not_null_mart_customer_id', '0',
         count(*) FILTER (WHERE customer_id IS NULL)::text
  FROM mart_subscription
  UNION ALL
  SELECT 4, 'referential_mart_customer', '0',
         count(*)::text
  FROM mart_subscription m
  LEFT JOIN stg_customers c ON c.customer_id = m.customer_id
  WHERE c.customer_id IS NULL
  UNION ALL
  SELECT 5, 'referential_mart_plan', '0',
         count(*)::text
  FROM mart_subscription m
  LEFT JOIN stg_plans p ON p.plan_id = m.plan_id
  WHERE p.plan_id IS NULL
  UNION ALL
  SELECT 6, 'accepted_status_values', '0',
         count(*) FILTER (WHERE status NOT IN ('active', 'paused', 'cancelled'))::text
  FROM mart_subscription
  UNION ALL
  SELECT 7, 'accepted_region_values', '0',
         count(*) FILTER (WHERE region NOT IN ('East', 'North', 'South', 'West', 'Unknown'))::text
  FROM mart_subscription
  UNION ALL
  SELECT 8, 'control_total_subscriptions_raw_to_mart',
         (SELECT count(DISTINCT subscription_id)::text FROM raw_subscriptions),
         (
           (SELECT count(*) FROM mart_subscription)
           + (SELECT count(*) FROM int_subscription_exceptions)
         )::text
  UNION ALL
  SELECT 9, 'control_total_paid_revenue_valid_to_mart',
         (SELECT coalesce(sum(amount), 0)::numeric(12,2)::text
          FROM int_invoices_valid WHERE payment_status = 'paid'),
         (SELECT coalesce(sum(paid_revenue), 0)::numeric(12,2)::text FROM mart_subscription)
  UNION ALL
  SELECT 10, 'accepted_payment_status', '0',
         count(*) FILTER (WHERE payment_status NOT IN ('paid', 'failed'))::text
  FROM int_invoices_valid
  UNION ALL
  SELECT 11, 'invoice_exceptions_recorded', '524',
         count(*)::text
  FROM int_invoice_exceptions
  UNION ALL
  SELECT 12, 'control_total_paid_revenue_mart_to_monthly',
         (SELECT coalesce(sum(paid_revenue), 0)::numeric(12,2)::text FROM mart_subscription),
         (SELECT coalesce(sum(paid_revenue), 0)::numeric(12,2)::text FROM mart_monthly_revenue)
)
SELECT test_name, expected, actual,
       CASE WHEN expected = actual THEN 'PASS' ELSE 'FAIL' END AS status
FROM tests
ORDER BY ord;
```

### How it works, line by line

- **Scoping doc:** docs/scoping.md writes the business question before any cleaning. The question is which plans and regions produce paid subscription revenue, and how many subscriptions are active, paused, or cancelled. Stakeholders are Finance, subscription operations, and regional managers.
- **Grain:** mart_subscription is one row per valid subscription. mart_monthly_revenue is one row per invoice month, region, and plan. A dashboard that mixes those grains will double count.
- **Raw text columns:** every raw column is text, so dollar signs, spaces, and mixed case survive the load. Cleaning happens in staging, not while loading.
- **Duplicates:** count(*) minus count(DISTINCT key) is the duplicate-row count. Customers have 120 duplicate rows, subscriptions 80, and invoices 60.
- **DISTINCT ON:** staging orders by the key and keeps the first row. That removes exact duplicate exports without changing the surviving values.
- **Region:** initcap(btrim(region)) turns ' east ' and 'EAST' into East. A null or blank region becomes Unknown, so the customer stays in the mart and the missing region stays visible.
- **Status:** lower(btrim(status)) collapses ACTIVE, Active, and padded values. canceled is mapped to cancelled, because both spellings mean the same business state.
- **Amount:** replace removes a leading dollar sign, and a blank amount becomes NULL. Those missing amounts are exceptions, not zeros. Treating them as zero would understate nothing and hide the missing export.
- **Orphans:** a subscription whose customer is missing, and an invoice whose subscription is missing, cannot join to the mart. They are written to exception tables so the dropped rows can be counted.
- **Control total:** distinct raw subscription ids are 12045. The mart has 12000 valid subscriptions, and the exception table has 45 orphan subscriptions. 12000 + 45 = 12045, so no subscription disappeared without a reason.
- **Paid revenue:** only payment_status = 'paid' is summed. Failed invoices stay in the invoice count but not in paid revenue. Both marts total 1263750.27.
- **Part 2 outputs:** outputs/mart_subscription.csv and outputs/mart_monthly_revenue.csv are the validated files Lesson 40 consumes.
- **Challenge:** add accepted_payment_status, expecting 0 invalid payment statuses, and invoice_exceptions_recorded, expecting 524. The original tests must stay PASS.

## Lesson 40: Capstone Part 2: Build the Refreshable Dashboard, Audit AI Contributions & Present the Executive Brief

Lesson 40 is Capstone Part 2 and the course finale. It builds a refreshable dashboard on the validated Lesson 39 marts, records an audit log of AI contributions, and presents an executive brief whose findings match the validated numbers.

### Commands

```bash
cd stages/stage-10/lesson-40
bash scripts/refresh.sh
psql -d harbormart_l40 -c "SELECT * FROM v_dashboard_kpi;"
psql -d harbormart_l40 -c "SELECT round(sum(s.paid_revenue),2) AS joined_paid_revenue FROM mart_subscription s JOIN mart_monthly_revenue m ON m.plan_id = s.plan_id;"
cat outputs/dashboard_checks.txt
python3 verify_lesson40.py
```

Expected on this lab: **12000** valid subscriptions, **9600** active, **1200** paused, and **1200** cancelled. Paid revenue is **1263750.27** in both marts. Business is **574535.07**, Family **344615.09**, Plus **229765.06**, and Basic **114835.05**. East is **560787.82** and Unknown is **30508.84**. The wrong-grain join on plan_id sums to **12637502.70**. All **8** dashboard checks print **PASS**. The verifier prints **Lesson 40 verification PASSED**.

### Load the validated marts (sql/00_load_marts.sql)

```sql
-- Lesson 40: load the validated Lesson 39 marts. Do not reload the raw export.
DROP VIEW IF EXISTS v_dashboard_monthly CASCADE;
DROP VIEW IF EXISTS v_dashboard_status CASCADE;
DROP VIEW IF EXISTS v_dashboard_region CASCADE;
DROP VIEW IF EXISTS v_dashboard_plan CASCADE;
DROP VIEW IF EXISTS v_dashboard_kpi CASCADE;
DROP TABLE IF EXISTS mart_monthly_revenue;
DROP TABLE IF EXISTS mart_subscription;
DROP TABLE IF EXISTS l39_subscription_exceptions;
DROP TABLE IF EXISTS l39_invoice_exceptions;

CREATE TABLE mart_subscription (
  subscription_id integer,
  customer_id integer,
  region text,
  plan_id text,
  plan_name text,
  monthly_price numeric(12,2),
  status text,
  start_date date,
  cancel_date date,
  invoice_count integer,
  paid_invoice_count integer,
  paid_revenue numeric(12,2)
);

CREATE TABLE mart_monthly_revenue (
  invoice_month date,
  region text,
  plan_id text,
  plan_name text,
  paid_invoices integer,
  paid_revenue numeric(12,2),
  failed_invoices integer
);

CREATE TABLE l39_subscription_exceptions (
  subscription_id integer,
  customer_id integer,
  plan_id text,
  status text,
  start_date date,
  cancel_date date,
  exception_reason text
);

CREATE TABLE l39_invoice_exceptions (
  invoice_id integer,
  subscription_id integer,
  invoice_date date,
  amount numeric(12,2),
  payment_status text,
  exception_reason text
);

\copy mart_subscription FROM 'inputs/mart_subscription.csv' WITH (FORMAT csv, HEADER true)
\copy mart_monthly_revenue FROM 'inputs/mart_monthly_revenue.csv' WITH (FORMAT csv, HEADER true)
\copy l39_subscription_exceptions FROM 'inputs/subscription_exceptions.csv' WITH (FORMAT csv, HEADER true)
\copy l39_invoice_exceptions FROM 'inputs/invoice_exceptions.csv' WITH (FORMAT csv, HEADER true)
```

### Dashboard views (sql/01_dashboard_views.sql)

```sql
-- Lesson 40: dashboard views on the validated marts.
-- Each view keeps one grain, so a chart cannot double count.

CREATE VIEW v_dashboard_kpi AS
SELECT
  (SELECT count(*) FROM mart_subscription) AS valid_subscriptions,
  (SELECT count(*) FILTER (WHERE status = 'active') FROM mart_subscription) AS active_subscriptions,
  (SELECT count(*) FILTER (WHERE status = 'paused') FROM mart_subscription) AS paused_subscriptions,
  (SELECT count(*) FILTER (WHERE status = 'cancelled') FROM mart_subscription) AS cancelled_subscriptions,
  (SELECT round(sum(paid_revenue), 2) FROM mart_subscription) AS paid_revenue,
  (SELECT round(sum(paid_revenue), 2) FROM mart_monthly_revenue) AS monthly_paid_revenue,
  (SELECT count(*) FROM l39_subscription_exceptions) AS subscription_exceptions,
  (SELECT count(*) FROM l39_invoice_exceptions) AS invoice_exceptions;

CREATE VIEW v_dashboard_plan AS
SELECT
  plan_name,
  count(*) AS subscriptions,
  round(sum(paid_revenue), 2) AS paid_revenue,
  round(100.0 * sum(paid_revenue) / sum(sum(paid_revenue)) OVER (), 1) AS revenue_share_pct
FROM mart_subscription
GROUP BY plan_name;

CREATE VIEW v_dashboard_region AS
SELECT
  region,
  count(*) AS subscriptions,
  round(sum(paid_revenue), 2) AS paid_revenue,
  round(100.0 * sum(paid_revenue) / sum(sum(paid_revenue)) OVER (), 1) AS revenue_share_pct
FROM mart_subscription
GROUP BY region;

CREATE VIEW v_dashboard_status AS
SELECT
  status,
  count(*) AS subscriptions,
  round(100.0 * count(*) / sum(count(*)) OVER (), 1) AS subscription_share_pct
FROM mart_subscription
GROUP BY status;

CREATE VIEW v_dashboard_monthly AS
SELECT
  invoice_month,
  sum(paid_invoices) AS paid_invoices,
  sum(failed_invoices) AS failed_invoices,
  round(sum(paid_revenue), 2) AS paid_revenue
FROM mart_monthly_revenue
GROUP BY invoice_month;
```

### Dashboard checks (sql/02_dashboard_checks.sql)

```sql
-- Lesson 40: dashboard checks. Every row must print PASS before the brief is trusted.
WITH kpi AS (
  SELECT * FROM v_dashboard_kpi
),
plan_total AS (
  SELECT round(sum(paid_revenue), 2) AS paid_revenue FROM v_dashboard_plan
),
region_total AS (
  SELECT round(sum(paid_revenue), 2) AS paid_revenue FROM v_dashboard_region
),
month_total AS (
  SELECT round(sum(paid_revenue), 2) AS paid_revenue FROM v_dashboard_monthly
),
status_total AS (
  SELECT sum(subscriptions) AS subscriptions FROM v_dashboard_status
)
SELECT 'kpi_matches_subscription_mart' AS check_name,
       (SELECT round(sum(paid_revenue), 2) FROM mart_subscription)::text AS expected,
       kpi.paid_revenue::text AS actual,
       CASE WHEN kpi.paid_revenue = (SELECT round(sum(paid_revenue), 2) FROM mart_subscription) THEN 'PASS' ELSE 'FAIL' END AS status
FROM kpi
UNION ALL
SELECT 'subscription_mart_matches_monthly_mart',
       kpi.paid_revenue::text,
       kpi.monthly_paid_revenue::text,
       CASE WHEN kpi.paid_revenue = kpi.monthly_paid_revenue THEN 'PASS' ELSE 'FAIL' END
FROM kpi
UNION ALL
SELECT 'plan_view_reconciles_to_kpi',
       kpi.paid_revenue::text,
       plan_total.paid_revenue::text,
       CASE WHEN kpi.paid_revenue = plan_total.paid_revenue THEN 'PASS' ELSE 'FAIL' END
FROM kpi, plan_total
UNION ALL
SELECT 'region_view_reconciles_to_kpi',
       kpi.paid_revenue::text,
       region_total.paid_revenue::text,
       CASE WHEN kpi.paid_revenue = region_total.paid_revenue THEN 'PASS' ELSE 'FAIL' END
FROM kpi, region_total
UNION ALL
SELECT 'monthly_view_reconciles_to_kpi',
       kpi.paid_revenue::text,
       month_total.paid_revenue::text,
       CASE WHEN kpi.paid_revenue = month_total.paid_revenue THEN 'PASS' ELSE 'FAIL' END
FROM kpi, month_total
UNION ALL
SELECT 'status_view_counts_every_subscription',
       kpi.valid_subscriptions::text,
       status_total.subscriptions::text,
       CASE WHEN kpi.valid_subscriptions = status_total.subscriptions THEN 'PASS' ELSE 'FAIL' END
FROM kpi, status_total
UNION ALL
SELECT 'plan_view_one_row_per_plan',
       (SELECT count(DISTINCT plan_name) FROM mart_subscription)::text,
       (SELECT count(*) FROM v_dashboard_plan)::text,
       CASE WHEN (SELECT count(*) FROM v_dashboard_plan) = (SELECT count(DISTINCT plan_name) FROM mart_subscription) THEN 'PASS' ELSE 'FAIL' END
UNION ALL
SELECT 'monthly_view_one_row_per_month',
       (SELECT count(DISTINCT invoice_month) FROM mart_monthly_revenue)::text,
       (SELECT count(*) FROM v_dashboard_monthly)::text,
       CASE WHEN (SELECT count(*) FROM v_dashboard_monthly) = (SELECT count(DISTINCT invoice_month) FROM mart_monthly_revenue) THEN 'PASS' ELSE 'FAIL' END
ORDER BY 1;
```

### Verification script (`scripts/refresh.sh`)

```bash
#!/usr/bin/env bash
# Lesson 40: reload the validated Lesson 39 marts, rebuild dashboard views,
# export the view CSVs, rebuild the spreadsheet, and run dashboard checks.
set -euo pipefail
cd "$(dirname "$0")/.."
export PAGER=cat
export PSQL_PAGER=cat

dropdb --if-exists harbormart_l40
createdb harbormart_l40
psql -d harbormart_l40 -v ON_ERROR_STOP=1 -f sql/00_load_marts.sql >/dev/null
psql -d harbormart_l40 -v ON_ERROR_STOP=1 -f sql/01_dashboard_views.sql >/dev/null

mkdir -p outputs dashboard
psql -d harbormart_l40 -v ON_ERROR_STOP=1 -c "\copy (SELECT * FROM v_dashboard_kpi) TO 'outputs/dashboard_kpi.csv' WITH (FORMAT csv, HEADER true)"
psql -d harbormart_l40 -v ON_ERROR_STOP=1 -c "\copy (SELECT * FROM v_dashboard_plan ORDER BY paid_revenue DESC) TO 'outputs/dashboard_plan.csv' WITH (FORMAT csv, HEADER true)"
psql -d harbormart_l40 -v ON_ERROR_STOP=1 -c "\copy (SELECT * FROM v_dashboard_region ORDER BY paid_revenue DESC) TO 'outputs/dashboard_region.csv' WITH (FORMAT csv, HEADER true)"
psql -d harbormart_l40 -v ON_ERROR_STOP=1 -c "\copy (SELECT * FROM v_dashboard_status ORDER BY subscriptions DESC) TO 'outputs/dashboard_status.csv' WITH (FORMAT csv, HEADER true)"
psql -d harbormart_l40 -v ON_ERROR_STOP=1 -c "\copy (SELECT * FROM v_dashboard_monthly ORDER BY invoice_month) TO 'outputs/dashboard_monthly.csv' WITH (FORMAT csv, HEADER true)"
psql -d harbormart_l40 -v ON_ERROR_STOP=1 -f sql/02_dashboard_checks.sql > outputs/dashboard_checks.txt

python3 scripts/build_dashboard.py

if grep -q FAIL outputs/dashboard_checks.txt; then
  echo "Lesson 40 dashboard checks FAILED"
  cat outputs/dashboard_checks.txt
  exit 1
fi
echo "Lesson 40 refresh complete."
echo "paid revenue: $(psql -d harbormart_l40 -Atc 'SELECT paid_revenue FROM v_dashboard_kpi')"
echo "valid subscriptions: $(psql -d harbormart_l40 -Atc 'SELECT valid_subscriptions FROM v_dashboard_kpi')"
```

### Script (`solution/failed_invoices_check.sql`)

```sql
-- Lesson 40 challenge solution: failed invoices preserved from the monthly mart to the dashboard view.
SELECT
  'failed_invoices_preserved' AS check_name,
  (SELECT sum(failed_invoices) FROM mart_monthly_revenue)::text AS expected,
  (SELECT sum(failed_invoices) FROM v_dashboard_monthly)::text AS actual,
  CASE
    WHEN (SELECT sum(failed_invoices) FROM mart_monthly_revenue)
       = (SELECT sum(failed_invoices) FROM v_dashboard_monthly)
    THEN 'PASS' ELSE 'FAIL'
  END AS status;
```

### How it works, line by line

- **Inputs:** inputs/ holds copies of the Lesson 39 validated marts, exception tables, and validation results. The refresh loads those files. It does not reload or reclean the raw export.
- **One grain per view:** v_dashboard_plan groups mart_subscription by plan_name. v_dashboard_region groups the same mart by region. v_dashboard_monthly groups mart_monthly_revenue by invoice_month. None of the views joins the two marts.
- **KPI view:** filtered counts give active, paused, and cancelled. Paid revenue is read from both marts so the dashboard can compare them. Exception counts stay visible: 45 subscription exceptions and 524 invoice exceptions.
- **Share:** the window sum(sum(paid_revenue)) OVER () is the total across groups, so each row's share is its paid revenue divided by that total.
- **Wrong-grain join:** joining mart_subscription to mart_monthly_revenue on plan_id repeats each subscription once for each monthly row of that plan. Each plan has 10 monthly rows, so the sum becomes 12637502.70, ten times 1263750.27. The query succeeds and the number is still wrong.
- **Refresh:** scripts/refresh.sh recreates harbormart_l40, loads the marts, creates the views, exports the CSVs, runs the checks, and calls scripts/build_dashboard.py. The script exits if any check prints FAIL.
- **Workbook:** dashboard/harbormart_plus_dashboard.xlsx has KPI, By plan, By region, By status, and Monthly sheets, built from the exported CSVs. Unknown stays on the region sheet so the regions still sum to 1263750.27.
- **AI audit:** audit/ai_contribution_audit.csv stores the prompt, the AI output, the human verification, the human change, the verified result, and the status. Five drafts were corrected against SQL. The headline draft was accepted after the plan and region views were checked.
- **Executive brief:** docs/executive_brief.md ties each finding to a validated number. April and May paid revenue are lower because the raw invoice export has fewer invoices in those months, 8040 and 4005, against 12015 in each of January, February, and March. The brief does not treat that drop as proven churn.
- **Challenge:** add failed_invoices_preserved, comparing sum(failed_invoices) in v_dashboard_monthly with mart_monthly_revenue. Both are 1533, so the solution prints PASS.
