# 31. Understand Tables, Keys and Schemas

Emmanuel Corels Academy

Identify primary keys, foreign keys, and one-to-many relationships in the retail schema.

[Course repository](https://github.com/emmanuelcorelscreatives/eca-data-analysis-with-sql-spreadsheets-and-ai)

- [Relationship diagram reading worksheet](resources/01-Relationship-diagram-reading-worksheet.txt)

For the repository exercise, use the actual [starter-kit DDL](../../practice/sql/schema.sql) and [data dictionary](../../practice/DATA_DICTIONARY.md) as the authoritative inputs; no diagram download is required. Sketch the relationships declared by `REFERENCES` and record nullability separately. In particular, `order_items.product_id` is deliberately **not** a foreign key in this kit: null and absent product keys are exercise cases. Do not turn an illustrative relationship into a declared database constraint.
