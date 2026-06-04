from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

import sys
import os

sys.path.append(os.path.expanduser("~/airflow_log_pipeline"))

from src.ingest import ingest_task
from src.transform import transform_task
from src.load import load_task

default_args = {
    "start_date": datetime(2026, 1, 1),
}

with DAG(
    dag_id="log_parser_pipeline",
    schedule="@daily",
    catchup=False,
    default_args=default_args
) as dag:

    t1 = PythonOperator(
        task_id="ingest",
        python_callable=ingest_task
    )

    t2 = PythonOperator(
        task_id="transform",
        python_callable=transform_task
    )

    t3 = PythonOperator(
        task_id="load",
        python_callable=load_task
    )

    t1 >> t2 >> t3
