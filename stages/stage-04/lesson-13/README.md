# Stage 4, Lesson 13: Schemas, Keys & Core Queries (SELECT, WHERE, ORDER BY, LIMIT)

Part of **Data Analysis 2027: SQL, Spreadsheets & AI** by Emmanuel Corels.

## What You Build & Audit
- **Normalized PostgreSQL 19 Schema (sql/01_setup_schema_keys.sql):** Creates lesson13.products (PRIMARY KEY sku_id, 16 SKUs) and lesson13.orders (PRIMARY KEY order_id, FOREIGN KEY sku_id, CHECK constraints, 246 unique orders totaling $45,095.24).
- **Core Queries & Operator Precedence Trap (sql/02_core_queries_and_traps.sql):** Demonstrates OR/AND precedence inflation vs. IN (...), explicit column projection, calculated margin_pct, and deterministic ORDER BY net_amount DESC, order_id ASC LIMIT 5.
- **DuckDB 2.0.1 LTS Parity (sql/03_duckdb_parity.sql):** Confirms identical filtered counts, top-5 rows, and $0.00 revenue variance between PostgreSQL 19 and DuckDB.
- **Verification Script:** Run python3 verify_lesson13.py.
- **Mini-Challenge & Cheat Sheet:** challenge/, solution/, and Lesson_13_Cheat_Sheet.pdf.
