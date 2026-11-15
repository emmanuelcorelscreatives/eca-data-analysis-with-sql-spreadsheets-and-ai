# 15. Relative and Absolute References

Emmanuel Corels Academy

Copy a formula while keeping an assumptions-cell reference fixed.

[Course repository](https://github.com/emmanuelcorelscreatives/eca-data-analysis-with-sql-spreadsheets-and-ai)

## Practice with existing checked values

Use the [calculated-sales table instructions](../18-build-a-small-calculated-table/resources/01-Calculated-sales-table-practice.txt) to prepare A1:F7 and the hand-check constants in H1:I5. For this reference-copying exercise only, choose the first checked line value, I2 = 25.00, as a fixed comparison baseline; this is not a tax, discount or new sales measure.

Enter `relative_to_first_line` in J1 and `=E2/$I$2` in J2. Fill J2 through J5, covering only the four numeric checked rows. The numerator must move to E3, E4 and E5 while `$I$2` stays fixed. Expected J2:J5 values are **1, 0.864, 0.7996, 0**. Check them independently from 25.00, 21.60, 19.99 and 0.00 divided by 25.00. On a copy, remove the dollar signs, refill and inspect how the baseline address moves; then restore the absolute reference. Do not overwrite the original source values or hide the later blank/error cases. Compare these expectations with your actual spreadsheet output.
