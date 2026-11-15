# 27. Create and Audit a Pivot Table

Emmanuel Corels Academy

Produce a month-by-category sales pivot that reconciles to its source.

[Course repository](https://github.com/emmanuelcorelscreatives/eca-data-analysis-with-sql-spreadsheets-and-ai)

- [Month-by-category pivot audit checklist](resources/01-Month-by-category-pivot-audit-checklist.txt)

## Prepare a concrete pivot input

Reuse the eight-row [lesson 25 table](../25-conditional-counts-and-sums/resources/01-Conditional-summaries-practice-sheet.txt) at A1:D9. This is a separate small fixture, not the retailer kit. One row is one sample sales record. The measure is `Amount`, not profit; include **all eight rows and all statuses** for this pivot, including Returned and Pending, so the total is not a completed-sales metric.

Enter `reporting_month` in E1, `=DATE(YEAR(A2),MONTH(A2),1)` in E2 and fill through E9; format these dates as `yyyy-mm`. Use A1:E9 as the pivot source, reporting_month in Rows, Category in Columns and **SUM of Amount** in Values. Expected checks: 8 records, no blank month/category; April Accessories 140, April Apparel 130, May Accessories 80, May Apparel 0 (an empty pivot cell may represent no source rows). April totals 270, May 80; category totals Accessories 220, Apparel 130; grand total **350**. Compare your actual pivot with these independently summed inputs, then apply the checklist. Do not compare this all-status total with lesson 25's narrower Completed-April-Accessories total of 100.
