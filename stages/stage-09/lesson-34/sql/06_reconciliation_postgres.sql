-- Lesson 34: reconciliation after the fix.
-- Accepted rows + rejected rows must equal the raw file rows.
-- Late rows are accepted, so they are counted inside accepted rows, not added again.
WITH raw AS (
    SELECT count(*) AS raw_rows FROM month2_raw
),
rejected AS (
    SELECT count(*) AS rejected_rows FROM month2_exceptions WHERE disposition = 'REJECTED'
),
late AS (
    SELECT count(*) AS late_rows FROM month2_exceptions WHERE disposition = 'ACCEPTED_LATE'
),
loaded AS (
    SELECT count(*) AS loaded_rows
    FROM month2_raw r
    WHERE NOT EXISTS (
        SELECT 1 FROM month2_exceptions e
        WHERE e.source_row = r.source_row AND e.disposition = 'REJECTED'
    )
)
SELECT raw.raw_rows,
       loaded.loaded_rows AS accepted_rows,
       rejected.rejected_rows,
       late.late_rows,
       loaded.loaded_rows + rejected.rejected_rows AS accepted_plus_rejected,
       CASE WHEN loaded.loaded_rows + rejected.rejected_rows = raw.raw_rows
            THEN 'RECONCILED' ELSE 'NOT RECONCILED' END AS reconciliation
FROM raw, rejected, late, loaded;

SELECT source_row, order_id, rule, disposition, explanation
FROM month2_exceptions
ORDER BY exception_id;
