# Local Data Lakehouse Project

A fully local data lakehouse built from scratch using open-source tools, implementing the medallion architecture (Bronze → Silver → Gold).

## Architecture

- **MinIO** — Local S3-compatible object storage
- **Apache Spark** — Data transformation engine
- **Apache Airflow** — Pipeline orchestration
- **DuckDB** — SQL query layer
- **Docker** — Containerized infrastructure

## Medallion Layers

| Layer | Description | Records |
|-------|-------------|---------|
| Bronze | Raw NYC Taxi parquet files, untouched | 2,964,624 |
| Silver | Cleaned data, nulls dropped, bad rows filtered | 2,723,805 |
| Gold | Daily and hourly aggregations ready to query | 31 + 24 rows |

## Dataset

NYC Yellow Taxi Trip Data — January 2024 (47.6MB)

## How to Run

### 1. Start the stack
```bash
docker compose up -d
```

### 2. Download the dataset
```bash
curl -L "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet" -o data/raw/yellow_tripdata_2024-01.parquet
```

### 3. Run the pipeline
```bash
# Ingest to Bronze
python spark/jobs/ingest_bronze.py

# Transform to Silver
python spark/jobs/transform_silver.py

# Aggregate to Gold
python spark/jobs/transform_gold.py
```

### 4. Query the Gold layer
```bash
python notebooks/query_gold.py
```

## Key Insights from the Data

- Busiest day: Jan 27 with 102,260 trips
- Peak hour: 6pm with 195,918 trips
- Highest avg fare: 5am at $27.58 (airport runs)

## Services

| Service | URL |
|---------|-----|
| MinIO | http://localhost:9001 |
| Spark Master | http://localhost:8080 |
| Airflow | http://localhost:8082 |
| Trino | http://localhost:8081 |
