# Lesson 10 Mini-Challenge Solution

Run from `solution/`:
```bash
duckdb < verify_challenge.sql
```
Expected reconciled totals:
- **16 shipments**, **3 text-typed rows cleaned**, **5 distinct regions** (`East`, `North`, `South`, `Southwest`, `West`).
- **Reconciled Freight Total:** `$5,100.00` (`$0.00` variance vs Pivot Table grand total).
