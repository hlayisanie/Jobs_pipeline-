-- 1. Current open jobs
SELECT *
FROM jobs_silver
WHERE close_date IS NULL OR close_date > CURRENT_DATE;

-- 2. Historical job count by department
SELECT department, COUNT(*) AS total_jobs
FROM jobs_silver
GROUP BY department;

-- 3. Job counts by location
SELECT location, COUNT(*) AS total_jobs
FROM jobs_silver
GROUP BY location;

-- 4. Average time-to-fill
SELECT 
    AVG(JULIANDAY(close_date) - JULIANDAY(open_date)) AS avg_days_to_fill
FROM jobs_silver
WHERE close_date IS NOT NULL;

-- 5. Time-to-fill by department
SELECT 
    department,
    AVG(JULIANDAY(close_date) - JULIANDAY(open_date)) AS avg_days_to_fill
FROM jobs_silver
WHERE close_date IS NOT NULL
GROUP BY department;
