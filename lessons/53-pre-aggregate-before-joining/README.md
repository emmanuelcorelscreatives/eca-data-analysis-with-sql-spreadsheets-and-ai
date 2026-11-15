# 53. Pre-Aggregate Before Joining

Emmanuel Corels Academy

Aggregate multiple return events to the required item grain before joining.

[Course repository](https://github.com/emmanuelcorelscreatives/eca-data-analysis-with-sql-spreadsheets-and-ai)

## Compare raw and pre-aggregated return joins

Load the [basic practice kit](../../practice/README.md#local-setup), read the [return-event grain](../../practice/DATA_DICTIONARY.md) and complete [exercise 5](../../practice/EXERCISES.md). Run [the read-only comparison](resources/01-compare-return-joins.sql) in your local practice database. It compares the same items and all recorded refund events; no event-date filter or deduction from a different reporting population is implied.

Expected raw join: **13 rows**, **12 distinct items**, apparent gross **387.50**, refunds **32.50**, apparent net **355.00**. Expected pre-aggregated join: **12 rows**, **12 distinct items**, gross **375.00**, refunds **32.50**, net after these recorded events **342.50**. L101's two events multiply its line revenue in the raw join. Aggregate monetary refunds at `order_item_id` grain before subtracting them; event count is not returned-unit count. Compare actual query results with these source-derived checks; this net convention does not establish profit or the revenue for a separate return-date period.
