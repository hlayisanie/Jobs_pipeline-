
WITH silver AS (
    SELECT * FROM {{ ref('jobs_silver') }}
)
SELECT
    department,
    location,
    COUNT(*) AS total_jobs,
    AVG(EXTRACT(DAY FROM (close_date - open_date))) AS avg_time_to_fill
FROM silver
GROUP BY department, location
