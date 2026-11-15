# 40. Text Functions for Consistent Labels

Emmanuel Corels Academy

Derive consistent labels with TRIM, LOWER, and concatenation.

[Course repository](https://github.com/emmanuelcorelscreatives/eca-data-analysis-with-sql-spreadsheets-and-ai)

## Derive labels without changing source values

Load the [basic retailer kit](../../practice/README.md#local-setup), not Project 2. Run [the read-only label query](resources/01-derived-product-labels.sql). Compare the original `product_name` with `LOWER(TRIM(product_name))` and the ID/name display label. Expected first row: P001, `Desk Lamp`, `desk lamp`, `P001: Desk Lamp`. The four original product rows must remain unchanged; inspect `Café Mug` and `Pen, Blue` too, rather than deleting accents or punctuation as if they were errors.

The final independent expression shows that PostgreSQL text concatenation with `NULL` returns `NULL`; an empty string is different and produces `ID: `. Preserve that distinction when choosing a fallback. These are derived labels, not approved category remapping rules. Record your observed results.
