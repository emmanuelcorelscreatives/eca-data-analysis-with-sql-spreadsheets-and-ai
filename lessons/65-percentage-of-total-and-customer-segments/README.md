# 65. Percentage of Total and Customer Segments

Emmanuel Corels Academy

Calculate each customer's share within an explicitly defined partition.

[Course repository](https://github.com/emmanuelcorelscreatives/eca-data-analysis-with-sql-spreadsheets-and-ai)

## Practice the denominator before adding segments

As a bridge to lesson 66, load the [separate Project 2 kit](../../practice/project2/README.md), not the basic retailer kit. Inspect Q5 in [the six-query script](../../practice/project2/project2_analysis.sql) and its [reference export](../../practice/project2/answers/q05_customer_share.csv). Run Q5 with the supplied `eca_project2` search path and UTC setting. Define the population: exact `paid` orders in January 1 inclusive through April 1 exclusive, 2025 UTC, using quantity times unit price before refunds.

Q5's window has **no PARTITION BY**: its denominator is gross revenue for all qualifying item-bearing customers, **400.00**. Expected customer shares are C201 **0.65**, C203 **0.30**, C202 **0.05**; they sum to **1**. C204 has a qualifying paid order but no item revenue and is absent from Q5; C205/C206 have no qualifying paid orders. Compare actual results with those expectations and the separate exception controls.

Explain why partitioning these already aggregated customer rows by `customer_id` would give each nonzero customer a share of 1, not the share of the whole. A customer-segment share needs an explicitly defined, verified segment attribute and a segment denominator; this small Project 2 schema supplies no segment field, so do not invent one or call Q5 a segmented analysis. State which partition a proposed comparison would use before changing it.
