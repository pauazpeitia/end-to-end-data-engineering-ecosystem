# ETL DAG for Country-Level Indicators

This project contains an Apache Airflow DAG that performs an ETL (Extract, Transform, Load) pipeline for various country-level indicators such as GDP, education expenditure, happiness score, immigration, and unemployment. Data is fetched from online sources (World Bank, Kaggle, Wikipedia), transformed into a standardized format, and loaded into a PostgreSQL database.

---

## System Requirements

- **Python Libraries**:
  - `pandas`
  - `requests`
  - `beautifulsoup4`
  - `openpyxl`
  - `psycopg2`
- **Airflow Connection**:
  - Set up an Airflow connection with `Conn Id`: `postgres_webik` pointing to your PostgreSQL instance

---

## Installation Instructions

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Airflow**:
   - Initialize Airflow and set up the connection `postgres_webik`.
   - Add the DAG file `dag_etl.py` to your `dags/` folder.

3. **Start Airflow services**
---

## Description of `dag_etl.py`

This script defines an ETL workflow using Airflow's DAG framework with `@dag`, `@task`, and `@task_group` decorators.

### Pipeline Stages

#### 1. **Extract**
Downloads datasets from:
- World Bank (education, GDP, unemployment)
- Kaggle (happiness index)
- Wikipedia (immigration)

Each source is parsed, processed, and stored as a CSV file in `ex_files/`.

#### 2. **Transform**
Processes raw CSVs:
- Renames, rounds, filters, and joins data
- Outputs cleaned CSVs to `tr_files/` and `res_files/`

Includes the creation of:
- A dimensional table with country codes
- A fact table joining all indicators

#### 3. **Load**
Loads data into PostgreSQL:
- Drops and recreates `dim_table` and `joined_facttable`
- Bulk inserts data using `COPY` commands via `PostgresHook`

---

## 📦 Output Tables

- `dim_table`: Contains reference data for countries and codes
- `joined_facttable`: Fact table aggregating multiple country indicators

---
