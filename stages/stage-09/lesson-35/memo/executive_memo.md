# HarborMart memo: May net revenue versus April

**To:** HarborMart leadership
**From:** Data Analysis, controlled month-2 refresh
**Question:** May net revenue is lower than April. Is each order smaller, or are there fewer orders, and which region explains the drop?

## Finding
May net revenue fell because there were fewer orders, not because orders got smaller. The drop is concentrated in East.

## Numbers
- April: 27 orders, net revenue 17,209.73, average order 637.40.
- May: 18 orders, net revenue 13,379.69, average order 743.32.
- Change: -3,830.04, or -22.26%.
- East change: -4,500.96, from 10 orders to 4.
- North change: +1,450.68, with 4 orders in both months.

## Evidence
The source is the Lesson 34 controlled export, loaded by `sql/00_load_controlled_orders_postgres.sql`.
Control totals from `sql/01_control_totals_postgres.sql`: 225 rows, 225 distinct keys, net revenue 90,340.27, dates 2027-01-01 through 2027-05-31.
Monthly metrics come from `sql/02_monthly_decision_metrics_postgres.sql`. April uses 27 rows. May uses 18 rows.
The East change comes from `sql/03_region_april_may_postgres.sql`, using 14 East rows across April and May.
The evidence sheet marks CONTROL, APRIL, MAY, CHANGE, EAST and AOV as TIED to those queries.

## Caveats
April and May have fewer orders than January through March, so this is not a full-year trend.
North rose by 1,450.68, which offsets part of the East drop. The East drop is therefore larger than the net change.
This memo does not explain why East orders fell.

## Recommendation
Review East order volume for May before changing prices. Average order value rose, so a price cut is not supported by these numbers. Ask operations why East fell from 10 orders to 4.
