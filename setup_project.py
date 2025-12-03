# setup_project.py
import os

# Directories
dirs = [
    "data",
    "pipeline",
    "dbt/models/bronze",
    "dbt/models/silver",
    "dbt/models/gold",
    "sql"
]

# Files
files = [
    "data/offerzen_jobs_history_raw.csv",
    "pipeline/ingest_greenhouse.py",
    "pipeline/process_history.py",
    "pipeline/load_to_postgres.py",
    "pipeline/utils.py",
    "dbt/dbt_project.yml",
    "sql/star_schema.sql",
    "sql/analytics_queries.sql",
    "README.md",
    "SOLUTION.md",
    "requirements.txt"
]

# Create directories
for d in dirs:
    os.makedirs(d, exist_ok=True)

# Create empty files
for f in files:
    open(f, "a").close()

print("Project structure created successfully!")
