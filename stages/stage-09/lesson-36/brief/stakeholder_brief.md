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
