# Lesson 35 Challenge: Is the May drop concentrated in one channel?

Leadership now asks a second question: **Did the May net revenue drop come from one sales channel?**

Use the same controlled table loaded by `sql/00_load_controlled_orders_postgres.sql`.

## Your task
1. Run `challenge/channel_april_may_postgres.sql`, or write the same query yourself.
2. Compare April and May net revenue for Web, Mobile and Store.
3. Name the channel with the largest drop.
4. Check that the three channel changes add up to the dashboard change of -3,830.04.
5. Write a short recommendation that does not claim a cause the data does not show.

## Expected shape
The result has one row per channel, with April orders, April revenue, May orders, May revenue, and revenue change.

Do not open `solution/` until you have your own answer.
