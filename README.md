# Local Data Lakehouse Project

A fully local data lakehouse built from scratch using open-source tools, implementing the medallion architecture (Bronze → Silver → Gold) on 2.7 million NYC Taxi records.

## Dashboard Preview

> Built with Streamlit + DuckDB on top of the Gold layer

| Metric | Value |
|--------|-------|
| Total Trips | 2,723,791 |
| Avg Daily Trips | 85,118 |
| Avg Fare | $18.57 |
| Busiest Day | 2024-01-27 |

## Architecture
```
Raw Data (NYC Taxi Parquet)
        ↓
   [Python Ingest Script]
        ↓
  Bronze Layer (MinIO)
  Raw parquet files, untouched
        ↓
   [PySpark Cleaning Job]
        ↓
  Silver Layer
  Cleaned, typed, filtered
        ↓
   [PySpark Aggregation Job]
        ↓
  Gold Layer
  Daily + hourly aggregations
        ↓
   [DuckDB + Streamlit]
        ↓
  Interactive Dashboard
```

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Ingestion scripts |
| Apache Spark (PySpark) | Data transformation and aggregation |
| MinIO | Local S3-compatible object storage |
| Apache Airflow | Pipeline scheduling and orchestration |
| DuckDB | SQL query engine on parquet files |
| Streamlit + Plotly | Interactive dashboard |
| Docker Compose | Containerized infrastructure |

## Medallion Layers

| Layer | Description | Records |
|-------|-------------|---------|
| Bronze | Raw NYC Taxi parquet files, untouched | 2,964,624 |
| Silver | Cleaned data — nulls dropped, bad rows filtered | 2,723,805 |
| Gold | Daily and hourly aggregations ready to query | 31 + 24 rows |

## Dataset

NYC Yellow Taxi Trip Data — January 2024 (47.6MB)  
Source: NYC Taxi and Limousine Commission (TLC)

## Key Insights from the Data

- Busiest day: Jan 27 with 102,260 trips
- Peak hour: 6pm with 195,918 trips
- Highest avg fare: 5am at $27.58 (airport runs)
- Lowest avg fare: 2am at $16.36

## Services

| Service | URL |
|---------|-----|
| MinIO Console | http://localhost:9001 |
| Spark Master UI | http://localhost:8080 |
| Airflow UI | http://localhost:8082 |
| Trino UI | http://localhost:8081 |
| Streamlit Dashboard | http://localhost:8501 |

## How to Run

### Prerequisites
- Docker Desktop
- Python 3.x
- Java 17

### 1. Clone the repo
```bash
git clone https://github.com/Rushishah19/lakehouse-project.git
cd lakehouse-project
```

### 2. Create virtual environment
```bash
python3 -m venv .venv
.venv/bin/pip install minio pyspark duckdb pandas numpy streamlit plotly
```

### 3. Start the Docker stack
```bash
docker compose up -d
```

### 4. Download the dataset
```bash
curl -L "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet" \
  -o data/raw/yellow_tripdata_2024-01.parquet
```

### 5. Run the pipeline
```bash
# Ingest raw data to Bronze
.venv/bin/python spark/jobs/ingest_bronze.py

# Clean and transform to Silver
.venv/bin/python spark/jobs/transform_silver.py

# Aggregate to Gold
.venv/bin/python spark/jobs/transform_gold.py
```

### 6. Query with DuckDB SQL
```bash
.venv/bin/python notebooks/query_gold.py
```

### 7. Launch the Streamlit dashboard
```bash
.venv/bin/streamlit run notebooks/dashboard.py
```

## Project Structure
```
LakeHouse/
├── airflow/
│   └── dags/
│       └── lakehouse_pipeline.py    # Airflow DAG definition
├── data/
│   ├── raw/                         # Bronze source files
│   ├── silver/                      # Cleaned parquet files
│   └── gold/                        # Aggregated parquet files
├── spark/
│   └── jobs/
│       ├── ingest_bronze.py         # Upload raw data to MinIO
│       ├── transform_silver.py      # PySpark cleaning job
│       └── transform_gold.py        # PySpark aggregation job
├── notebooks/
│   ├── query_gold.py                # DuckDB SQL queries
│   └── dashboard.py                 # Streamlit dashboard
├── trino/
│   └── catalog/
│       └── lakehouse.properties     # Trino connector config
├── docker-compose.yml               # Full stack definition
└── README.md
```

## Airflow Pipeline

The pipeline is orchestrated as an Airflow DAG with three sequential tasks:
```
ingest_bronze → transform_silver → transform_gold
```

Scheduled to run daily. Access the Airflow UI at http://localhost:8082 with credentials `admin` / `admin`.

## Author

Rushi Shah  
[GitHub](https://github.com/Rushishah19) · [LinkedIn](https://www.linkedin.com/in/rushi-shah)
