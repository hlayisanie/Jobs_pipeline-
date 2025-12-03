3 Recruitment Data pipeline - Greenhouse Job board(Offerzen)
This project implements an end-to-end data ingestion and analytics pipeline
to track historical and current job postings from the OfferZen Greenhouse job board.

The pipeline follows the Medallion Architecture (Bronze → Silver → Gold) and
uses Python + DBT + SQLite (as an embedded warehouse for local execution)
# project structure 
/data
offerzen_jobs_history_raw.csv
offerzen_jobs_history_clean.csv
offerzen_jobs_current_raw.json
/pipeline
process_history.py
ingest_greenhouse.py
load_to_sqlite.py
/dbt_project
/models
/bronze
jobs_bronze.sql
/silver
jobs_silver.sql
/gold
jobs_gold.sql
/sql
analytics_queries.sql
README.md
SOLUTION.md
---

# How to Run the Pipeline Locally

- 1. Create a Python virtual environment
