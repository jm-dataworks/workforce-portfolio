-- Participant identifier integrity assessment
-- Compare matching before and after standardization

WITH participant_checks AS (
    SELECT
        e.enrollment_id,
        CASE
            WHEN NOT EXISTS (
                SELECT 1
                FROM participants as p
                WHERE p.participant_id = e.participant_id
            )
            THEN 1
            ELSE 0
        END AS unmatched_before,

        CASE
            WHEN NOT EXISTS (
                SELECT 1
                FROM participants AS p
                WHERE UPPER(TRIM(p.participant_id))
                    = UPPER(TRIM(e.participant_id))
            )
            THEN 1
            ELSE 0
        END AS unmatched_after
    FROM enrollments AS e
)

SELECT
    COUNT(*) AS total_records,
    SUM(unmatched_before) AS unmatched_before,
    SUM(unmatched_after) AS unmatched_after,
    SUM(unmatched_before) - SUM(unmatched_after)
        AS resolved_records
FROM participant_checks;