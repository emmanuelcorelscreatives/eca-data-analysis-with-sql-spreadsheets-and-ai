# Lesson 38: Reproducible Analyst Handovers, Metric Definition Sheets & Quality Checklists

**Stage 10: Query Performance, Reproducibility & End-to-End Capstone (2027)**

This lab builds a HarborMart handover that another analyst can rerun from the pinned seeds and get the same outputs. The data is 800,000 orders and 20,000 customers on PostgreSQL 19.0.

## Project layout
- `seeds/`: deterministic `customers.csv` and `orders.csv.gz`
- `environment.lock`: pinned Python 3.13.5 and PostgreSQL 19.0
- `requirements.txt`: standard library only
- `scripts/refresh.sh`: one-command refresh
- `metrics/metric_definitions.csv`: metric name, business definition, SQL, grain, filters, owner, and caveats
- `outputs/`: generated metric results, definition sheet, quality checklist, and handover package
- `scripts/reproduce_fresh_clone.sh`: rebuilds in a fresh folder and compares SHA-256 hashes

## Run steps
```bash
bash scripts/refresh.sh
bash scripts/reproduce_fresh_clone.sh
python3 verify_lesson38.py
```

`refresh.sh` checks the pinned environment, recreates `harbormart_l38`, loads the seeds, writes the metric results, generates the metric definition sheet, runs the quality checklist, validates each definition's SQL against the live result, and builds `outputs/handover_package.zip` with `MANIFEST.csv` checksums.

## What the outputs prove
- The metric definition sheet is generated from the definitions file and the SQL results, then each SQL statement is executed again and compared.
- The quality checklist reports row counts, nulls, duplicate order ids, referential integrity, the status control total, and freshness of the maximum order date, each as PASS or FAIL.
- The handover zip is written with a fixed timestamp and sorted members, so a fresh clone can reproduce the same SHA-256.

## Challenge
`challenge/` asks you to add a metric definition for cancelled orders and prove that the sheet, the checklist, and the fresh-clone hashes still agree. The solution is in `solution/`.
