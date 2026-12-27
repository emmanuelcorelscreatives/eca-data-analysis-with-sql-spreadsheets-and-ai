# Lesson 31: Generating, Reviewing & Debugging PostgreSQL/DuckDB SQL with Minimal Examples

**Stage 8: Checked AI-Assisted Analysis in 2027**

## What You Will Learn
When an AI assistant drafts a 60-line SQL query over real tables, bugs hide behind huge row counts. In this hands-on lab, you will build **tiny, hand-verifiable Minimal Reproducible Examples (MREs)** and run every single trap and fix live on **both PostgreSQL 19 and DuckDB 2.0 LTS**:
1. **Join Fan-Out & Grain Inflation (`01_mre_join_fanout_and_grain.sql`):** How a 1-to-many join inflates `$450.00` of orders into `$750.00`—and how `EXPLAIN` + pre-aggregating in a CTE restores exact `$450.00`.
2. **`NULL` in `NOT IN` & Integer Division (`02_mre_null_not_in_and_int_div.sql`):** Why a single `NULL` makes `NOT IN` return **0 rows** instead of **3** (fix: `NOT EXISTS`), and why `3 / 4` returns **`0` in PostgreSQL 19** vs **`0.75` in DuckDB 2.0** (fix: explicit `DECIMAL` cast + `NULLIF`).
3. **Window Frame Defaults (`03_mre_window_frame_and_timezone.sql`):** Why default `RANGE` clumps tied dates (`100, 200, 200, 400`) while explicit `ROWS` with a tie-breaker produces true running totals (`100, 150, 200, 400`).
4. **Timezone & `DATE_TRUNC` Boundaries (`04_mre_timezone_and_ratio.sql`):** Why `'2027-02-01 01:30:00+00'` lands in February in UTC but **January 2027** in `America/Chicago`.

## Quick Start
```bash
python3 verify_lesson31.py
```
