# 17. Logic, Blanks and Formula Errors

Emmanuel Corels Academy

Use IF and explicit blank checks without concealing data errors.

[Course repository](https://github.com/emmanuelcorelscreatives/eca-data-analysis-with-sql-spreadsheets-and-ai)

## Practice blank and invalid inputs

Use the existing [calculated-sales table exercise](../18-build-a-small-calculated-table/resources/01-Calculated-sales-table-practice.txt). Enter its exact A1:D7 inputs, then its E2 line-value and F2 status formulas and fill E2:F2 through row 7.

Inspect O-1004, O-1005 and O-1006 separately: expected line values are **0.00**, an **empty result**, and a **visible calculation error**, respectively. The zero-quantity row is `Ready`; the blank and nonnumeric rows are `Needs review`. Explain why zero, missing input and invalid text are different. Preserve the deliberate visible error; do not wrap the formula in `IFERROR` merely to make the sheet look clean. Record your observed cells before comparing with the supplied checks.
