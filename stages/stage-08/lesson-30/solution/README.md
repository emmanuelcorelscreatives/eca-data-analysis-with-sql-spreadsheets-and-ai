# Lesson 30 Challenge Solution

Run `python3 solution/challenge_solution.py` from the `lesson30/lab/` folder.
It verifies that:
- Stripping `$` before numeric conversion yields zero `NaN` revenue rows.
- Using half-open intervals (`>= 2027-02-01` and `< 2027-03-01`) captures every February timestamp, whereas `<= "2027-02-28"` silently drops any order placed after midnight on February 28.
- `Jan_2027 + Feb_2027` and `SUM(by_channel)` both reconcile to `Total_Revenue` with `$0.00` variance.
