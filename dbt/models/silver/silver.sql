WITH bronze AS (
    SELECT * FROM {{ ref('jobs_bronze') }}
)
SELECT
    job_id,
    internal_job_id,
    title,
    department,
    location,
    company_name,
    CAST(open_date AS date) AS open_date,
    CAST(close_date AS date) AS close_date,
    CURRENT_DATE AS load_date
FROM bronze
WHERE job_id IS NOT NULL
