# Log Parser ETL Pipeline

## Overview

This project is an end-to-end ETL (Extract, Transform, Load) pipeline built with Python, Apache Airflow, Pandas, and Google BigQuery.

The pipeline processes raw transaction log data stored in JSON format, extracts relevant fields, parses embedded XML responses, transforms the data into an analytics-friendly structure, and loads the cleaned dataset into BigQuery.

---

## Architecture

Raw JSON Logs

↓

Ingestion Layer

↓

Transformation Layer

* Extract top-level fields
* Parse XML responses
* Data type conversion
* Data cleaning

↓

Parquet Storage

↓

Apache Airflow Orchestration

↓

Google BigQuery

---

## Technologies Used

* Python
* Pandas
* Apache Airflow
* Google BigQuery
* PyArrow
* JSON
* XML

---

## Project Structure

```text
airflow_log_pipeline/
│
├── dags/
│   └── log_pipeline_dag.py
│
├── src/
│   ├── ingest.py
│   ├── transform.py
│   └── load.py
│
├── data/
│   └── transformed_output.parquet
│
├── keys/
│   └── service-account-key.json
│
├── README.md
```

## Pipeline Steps

### 1. Ingest

Reads raw JSON log files and stores them for processing.

### 2. Transform

* Extracts top-level fields from JSON records
* Parses XML payloads embedded in the response field
* Converts data types
* Produces a structured Parquet dataset

### 3. Load

* Reads the transformed Parquet file
* Authenticates using a Google Cloud service account
* Loads data into BigQuery

---

## Airflow DAG

The workflow is orchestrated using Apache Airflow:

```text
ingest → transform → load
```

---

## Results

Successfully processed and loaded over 212,000 records into BigQuery.

---
