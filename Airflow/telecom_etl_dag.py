from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

default_args = {
    "owner": "admin",
}

with DAG(
    dag_id="telecom_churn_etl",
    default_args=default_args,
    start_date=datetime(2026, 12, 13),
    schedule="@daily",
    catchup=False,
) as dag:

    ingest_task = BashOperator(
        task_id="ingest_data",
        bash_command="""
        cd /mnt/c/Users/Admin/Desktop/telecom-churn-analytics &&
        python src/ingest.py
        """
    )

    analysis_task = BashOperator(
        task_id="analyze_data",
        bash_command="""
        cd /mnt/c/Users/Admin/Desktop/telecom-churn-analytics &&
        python src/analysis.py
        """
    )

    ingest_task >> analysis_task
