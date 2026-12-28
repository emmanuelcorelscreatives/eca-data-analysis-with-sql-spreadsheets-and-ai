# Lesson 37 challenge solution

solution/challenge_solution.sql explains the cancelled Web query, creates the composite index orders_status_channel_idx on (status, channel), analyzes the table, and explains the query again.

Before the composite index, the plan uses orders_status_idx with Index Cond: (status = 'cancelled') and applies channel = 'Web' as a Filter.

After the composite index is created, this lab's planner still chose orders_status_idx. The channel test stayed a Filter, and the actual rows stayed the cancelled Web orders. Creating an index does not force PostgreSQL to use it. Compare the node names and the row counts, not a memorized millisecond value. The check prints CHALLENGE PASSED when orders_status_channel_idx exists.
