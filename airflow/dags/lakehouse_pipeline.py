from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

default_args = {
    "owner": "rushi",
    "start_date": datetime(2024, 1, 1),
    "retries": 1,
}

with DAG(
    dag_id="lakehouse_pipeline",
    default_args=default_args,
    schedule="@daily",
    catchup=False,
    description="Bronze → Silver → Gold lakehouse pipeline"
) as dag:

    ingest_bronze = BashOperator(
        task_id="ingest_bronze",
        bash_command="cd /opt/airflow && python /opt/airflow/dags/jobs/ingest_bronze.py"
    )

    transform_silver = BashOperator(
        task_id="transform_silver",
        bash_command="cd /opt/airflow && python /opt/airflow/dags/jobs/transform_silver.py"
    )

    transform_gold = BashOperator(
        task_id="transform_gold",
        bash_command="cd /opt/airflow && python /opt/airflow/dags/jobs/transform_gold.py"
    )

    ingest_bronze >> transform_silver >> transform_gold