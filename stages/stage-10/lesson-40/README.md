# Lesson 40: Capstone Part 2: Build the Refreshable Dashboard, Audit AI Contributions & Present the Executive Brief

**Stage 10: Query Performance, Reproducibility & End-to-End Capstone (2027)**

This lab builds a refreshable dashboard on the validated Lesson 39 marts, records an audit log of AI contributions, and writes an executive brief whose findings match the validated numbers.

## Project layout
- inputs/: copies of the Lesson 39 validated marts, exception tables, and validation results
- sql/00_load_marts.sql: load those marts into harbormart_l40
- sql/01_dashboard_views.sql: KPI, plan, region, status, and monthly views, each at one grain
- sql/02_dashboard_checks.sql: eight PASS or FAIL checks that the dashboard reconciles to the marts
- scripts/refresh.sh: reload, rebuild views, export CSVs, rebuild the workbook, and run the checks
- scripts/build_dashboard.py: write dashboard/harbormart_plus_dashboard.xlsx
- outputs/: exported dashboard views and check results
- audit/ai_contribution_audit.csv: prompts, AI outputs, human verification, and changes
- docs/executive_brief.md: findings tied to validated numbers

## Run steps
bash scripts/refresh.sh
python3 verify_lesson40.py

## What to notice
A join from mart_subscription to mart_monthly_revenue on plan_id multiplies paid revenue. Each plan has 10 monthly rows, and that join sums to 12,637,502.70, ten times the validated 1,263,750.27. The dashboard views avoid that by grouping one mart at one grain.

## Challenge
challenge/ asks you to add a failed-invoice check and keep the brief reconciled. The solution is in solution/.
