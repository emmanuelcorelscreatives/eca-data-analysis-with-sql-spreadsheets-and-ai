# Lesson 38 challenge solution

Copy `solution/metric_definitions.csv` over `metrics/metric_definitions.csv`, and copy `solution/01_metric_results_postgres.sql` over `sql/01_metric_results_postgres.sql`.

Then run:

```bash
bash scripts/refresh.sh
python3 scripts/validate_metric_sheet.py
bash scripts/reproduce_fresh_clone.sh
```

The added metric is `cancelled_orders`. On this HarborMart seed it is 12000. The original six metrics stay unchanged. The fresh clone must still reproduce identical SHA-256 hashes.
