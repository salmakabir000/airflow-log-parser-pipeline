import pandas as pd
from google.cloud import bigquery
import os
import logging

def load_task():
    try:
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = (
            "/home/userl42_salma/airflow_log_pipeline/keys/service-account-key.json"
        )

        file_path = "/home/userl42_salma/airflow_log_pipeline/data/transformed_output.parquet"
        df = pd.read_parquet(file_path)

        logging.info(f"Loaded dataframe: {df.shape}")

        client = bigquery.Client()

        table_id = "project-8605d464-749e-4e80-a2e.log_parser_pipeline.clean_logs"

        job = client.load_table_from_dataframe(df, table_id)
        job.result()

        logging.info("BigQuery load successful")

    except Exception as e:
        logging.exception(f"Load task failed: {e}")
        raise
