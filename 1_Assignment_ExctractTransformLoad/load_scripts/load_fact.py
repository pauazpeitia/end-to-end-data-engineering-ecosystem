#Bulk
import logging
import sys
import pandas as pd
from psycopg2 import Error, connect
from psycopg2.extras import execute_values

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

def read_config_file(config_file: str) -> dict:
    try:
        config_df = pd.read_csv(config_file, dtype=str)
        if config_df.empty or len(config_df) > 1:
            raise ValueError("Config file must contain exactly one row of data.")
        return config_df.iloc[0].to_dict()
    except FileNotFoundError:
        logging.error(f"Config file '{config_file}' not found.")
        raise
    except Exception as e:
        logging.error(f"An error occurred while reading config file: {e}")
        raise

def read_data_from_file(file_path: str) -> pd.DataFrame:
    try:
        data_df = pd.read_csv(file_path, dtype=str)
        data_df = data_df.where(pd.notna(data_df), None)  # Reemplaza NaN con None
        return data_df
    except FileNotFoundError:
        logging.error(f"File '{file_path}' not found.")
        raise
    except Exception as e:
        logging.error(f"An error occurred while reading data from file: {e}")
        raise

def execute_ddl(conn_params: dict, ddl_statement: str) -> None:
    try:
        conn = connect(**conn_params)
        cur = conn.cursor()
        cur.execute(ddl_statement)
        conn.commit()
    except Error as e:
        logging.error(f"Error executing DDL statement: {e}")
        raise
    finally:
        cur.close()
        conn.close()

def insert_data(conn_params: dict, insert_query: str, data_df: pd.DataFrame) -> None:
    try:
        conn = connect(**conn_params)
        cur = conn.cursor()

        data_tuples = [tuple(row) for _, row in data_df.iterrows()]
        execute_values(cur, insert_query, data_tuples)
        conn.commit()
    except Error as e:
        logging.error(f"Error inserting data: {e}")
        raise
    finally:
        cur.close()
        conn.close()

class FactCountriesQueries:
    """
    SQL queries for managing the fact_countries table.
    """

    drop_table_query = """
    DROP TABLE IF EXISTS fact_countries;
    """

    create_table_query = """
    CREATE TABLE fact_countries (
        country_code CHAR(3) PRIMARY KEY,
        education_expenditure FLOAT,
        gdp FLOAT NOT NULL,
        happiness_score FLOAT NOT NULL,
        percentage_of_immigrants FLOAT,
        unemployment_rate FLOAT
    );
    """

    insert_query = """
    INSERT INTO fact_countries (country_code, education_expenditure, gdp, happiness_score, percentage_of_immigrants, unemployment_rate)
    VALUES %s;
    """

if __name__ == "__main__":
    if len(sys.argv) != 3:
        logging.error("Usage: python script.py <config_file.csv> <dataset_file.csv>")
        sys.exit(1)

    config_file = sys.argv[1]
    dataset_file = sys.argv[2]

    try:
        conn_params = read_config_file(config_file)
        data_df = read_data_from_file(dataset_file)
        execute_ddl(conn_params, FactCountriesQueries.drop_table_query)
        execute_ddl(conn_params, FactCountriesQueries.create_table_query)
        insert_data(conn_params, FactCountriesQueries.insert_query, data_df)
        logging.info("Data insertion completed successfully.")
    except Exception as e:
        logging.error(f"An unexpected error occurred: {e}")