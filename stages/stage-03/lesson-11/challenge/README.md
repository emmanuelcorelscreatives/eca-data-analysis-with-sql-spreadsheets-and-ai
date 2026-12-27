# Lesson 11 Mini-Challenge: Support Tickets & CSAT Chart Audit

An executive deck claims two alarming conclusions from support_tickets_l11.csv:
1. "Shipping CSAT crushed Technical CSAT by more than 2x in Q4!" (Their bar chart started the Y-axis at **90.0%**.)
2. "Support ticket volume collapsed **-73.5%** in January 2027!" (They plotted 2027-01 as a solid line after 2026-12.)

## Your Task
1. Compute the exact Q4 weighted CSAT by queue and the true percentage-point gap between Shipping and Technical.
2. Compute the **Lie Factor** caused by truncating the CSAT bar chart Y-axis at 90.0%.
3. Compute monthly ticket totals across 2026-10 through 2027-01 and explain why the -73.5% drop is a partial-month artifact (period_status = 'PARTIAL_MTD').
4. Sketch or build an honest executive chart spec: action title, zero-baseline bar (or dot plot with explicit range), dashed partial period, and verified source footer.

Check your numbers against ../solution/verify_challenge.sql.
