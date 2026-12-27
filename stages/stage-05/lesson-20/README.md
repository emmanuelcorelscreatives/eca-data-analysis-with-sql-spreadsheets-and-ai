# Stage 5, Lesson 20 — Pre-Aggregating Before Joining & Reconciling Revenue Control Totals

Continues the HarborMart dataset from Lesson 19 (`249` orders, `$45,095.24` revenue control total, `277` shipment parcels totaling `$2,818.00`, `6` SKU promotions across `4` SKUs).

## Lab Scripts
- `sql/01_setup_reconciliation_schema.sql` — loads the `lesson20` PostgreSQL 19 schema and prints baseline control totals.
- `sql/02_preaggregate_and_reconcile.sql` — fixes the 1:N shipment fan-out (`ship_per_order` CTE) and M:N promotion fan-out (`promo_per_sku` CTE), builds a 4-table executive channel report, and runs an automated `RECONCILED_OK` control-total check.
- `sql/03_duckdb_parity_check.sql` — verifies identical reconciled totals in DuckDB 2.0.1 LTS (`$0.00` variance).
- `challenge/README.md` & `solution/challenge_solution.sql` — reconciled region-manager pack.
- `verify_lesson20.py` — automated verification across PostgreSQL 19 and DuckDB 2.0.1 LTS.
- `Lesson_20_Cheat_Sheet.pdf` — one-page quick reference.
