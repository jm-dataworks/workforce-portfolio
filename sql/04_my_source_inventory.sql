-- Independent SQL source inventory
-- Synthetic workforce development data

WITH source_inventory AS (
    SELECT
        'participants' AS dataset,
        COUNT(*) AS total_rows,
        COUNT(DISTINCT participant_id) AS unique_ids
    FROM participants

    UNION ALL

   SELECT
        'providers',
        COUNT(*),
        COUNT(DISTINCT provider_id)
    FROM providers

    UNION ALL

    SELECT
        'enrollments',
        COUNT(*),
        COUNT(DISTINCT enrollment_id)
    FROM enrollments

    UNION ALL

    SELECT
        'outcomes',
        COUNT(*),
        COUNT(DISTINCT followup_id)
    FROM outcomes
)

SELECT
    dataset,
    total_rows,
    unique_ids,
    total_rows - unique_ids AS excess_records,
    ROUND(
        100.0 * (total_rows - unique_ids)
        / NULLIF(total_rows, 0),
        2
    ) AS excess_pct
FROM source_inventory
ORDER BY excess_records DESC;