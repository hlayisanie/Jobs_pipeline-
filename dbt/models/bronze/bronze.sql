SELECT * FROM {{ source('postgres', 'jobs_history') }}
UNION ALL
SELECT * FROM {{ source('postgres', 'jobs_current') }}
