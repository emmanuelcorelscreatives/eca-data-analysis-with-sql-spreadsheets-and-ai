# 79. A Working Query Can Still Be Wrong

Emmanuel Corels Academy

Find a filter, multiplication, or metric-definition error in valid SQL.

[Course repository](https://github.com/emmanuelcorelscreatives/eca-data-analysis-with-sql-spreadsheets-and-ai)

## Diagnose the supplied valid-but-wrong candidate

Use the existing [lesson 76 SQL review kit](../76-generate-and-review-sql/resources/01-Generated-SQL-review-kit.txt). It supplies a fictional schema, an intentionally wrong **unexecuted** candidate, a repaired proposal and independent controls; no AI call is required.

Trace the candidate's `products.product_id = orders.order_id` relationship back to the schema. Explain why a query can be syntactically valid while joining unrelated keys. Compare it with the repaired `products.product_id = order_items.product_id` relationship. Before accepting any category total, state the eligible period/status, item grain, unmatched-product count and independent item count/gross-sales control. Preserve the bad candidate as the teaching example, not an approved answer. No observed result totals are supplied for this illustrative schema, and this page does not claim execution. Do not run its `order_date`/`completed` example against the incompatible `order_ts`/`paid` Project 2 schema.
