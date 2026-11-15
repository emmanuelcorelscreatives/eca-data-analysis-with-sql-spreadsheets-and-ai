# 51. One-to-Many and Many-to-Many Joins

Emmanuel Corels Academy

Predict expected item expansion and detect accidental row multiplication.

[Course repository](https://github.com/emmanuelcorelscreatives/eca-data-analysis-with-sql-spreadsheets-and-ai)

- [Join-grain check](resources/01-Join-grain-check.txt)

The resource's 6/7/12 rows and 180/220/410 sums describe a separate demonstration with adjustment events; its original input fixture is not included here. They are **not starter-kit expected results**. Do not invent adjustment records or alter the retailer kit to force those numbers. For executable repository practice, use the existing basic kit and [raw-versus-pre-aggregated return comparison](../53-pre-aggregate-before-joining/README.md): predict L101's expansion from two refund events, then check 13 raw joined rows versus 12 pre-aggregated rows and reconcile the original 375.00 gross. Reuse the checklist's grain/key reasoning for each stage; the independent demonstration's exact totals remain unverified here.
