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
