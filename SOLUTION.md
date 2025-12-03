# SOLUTION.md — Technical Architecture and Design

## Business Need

The goal is to track historical and current job postings from the Greenhouse Job Board to enable recruitment analytics, including trend reporting, job distribution, and time-to-fill analysis.



# 1. Architecture Overview

The solution uses:

- Python for ingestion and processing  
- SQLite as the local data warehouse  
- DBT for transformations and modeling  
- Medallion Architecture (Bronze → Silver → Gold)



# 2. Technology Choices

### Python
Used for data ingestion, API integration, validation, and cleaning.

### SQLite
Chosen instead of PostgreSQL to avoid setup complexity and allow the project to run immediately on any device.

Trade-offs:
- Not ideal for large scale  
- Limited concurrency  

### DBT
Used for transformation logic, documentation, and testing.


# 3. Medallion Architecture

### Bronze Layer
- Raw union of historical CSV and API job list
- No transformations applied

### Silver Layer
- Cleaned dataset
- Typed columns (dates, strings)
- Removed invalid or null job IDs
- Standardized fields

### Gold Layer
- Aggregated metrics for analytics
- Department and location reporting
- Average time-to-fill calculations



# 4. Data Quality and Cleaning

Cleaning steps include:

- Enforcing correct date formats  
- Removing rows with missing primary keys  
- Fixing inconsistent casing  
- Deduplication  
- Validating expected departments and locations  



# 5. Pipeline Orchestration

### Scheduling Options
- Cron for simple daily automation
- Airflow for enterprise workflows
- Prefect for cloud-managed orchestration

### Failure Handling
- API retry logic  
- Local logging  
- Validation before loading  
- DBT tests to detect anomalies  

### Monitoring
- Row count checks  
- Schema tests  
- Alerts for zero or unexpected counts  



# 6. Metrics Implemented

- Current open job count  
- Historical job distribution  
- Average time-to-fill  
- Job counts by:
  - Department
  - Location  



# 7. Alternatives Considered

- PostgreSQL instead of SQLite  
- Full orchestration using Airflow  
- Using DuckDB for in-process analytics  
- Using Spark, rejected due to dataset size  



# 8. Trade-Offs

- SQLite improves portability but limits advanced SQL features  
- DBT with SQLite requires adapter configurations  
- Python pipeline is simple but lacks distributed execution  



# 9. Conclusion

This solution delivers an end-to-end, reproducible recruitment analytics pipeline with ingestion, cleaning, transformation, modeling, and analytics queries. It adheres to the recommended architecture and can be extended to production environments with minimal additional tooling.
