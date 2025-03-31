#RowbyRow
import logging
import sys
import pandas as pd
from psycopg2 import Error, connect

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def read_config_file(config_file: str) -> dict:
    try:
        config_df = pd.read_csv(config_file, dtype=str)
        if config_df.empty or len(config_df) > 1:
            raise ValueError("Config file must contain exactly one row of data.")
        
        # Convert the first row into a dictionary
        config = config_df.iloc[0].to_dict()
        return config
    except FileNotFoundError:
        logging.error(f"Config file '{config_file}' not found.")
        raise
    except Exception as e:
        logging.error(f"An error occurred while reading config file: {e}")
        raise


def read_data_from_file(file_path: str) -> pd.DataFrame:
    try:
        data_df = pd.read_csv(file_path, dtype=str)
    except FileNotFoundError:
        logging.error(f"File '{file_path}' not found.")
        raise
    except Exception as e:
        logging.error(f"An error occurred while reading data from file: {e}")
        raise
    return data_df


def execute_ddl(conn_params: dict, ddl_statement: str) -> None:
    conn = None
    cur = None
    try:
        conn = connect(**conn_params)
        cur = conn.cursor()
        cur.execute(ddl_statement)
        conn.commit()
    except Error as e:
        logging.error(f"Error executing DDL statement: {e}")
        raise
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


def insert_data(conn_params: dict, insert_query: str, data_df: pd.DataFrame) -> None:
    try:
        conn = connect(**conn_params)
        cur = conn.cursor()
        for _, row in data_df.iterrows():
            cur.execute(insert_query, tuple(row))
            conn.commit()
    except Error as e:
        logging.error(f"Error inserting data: {e}")
        raise
    finally:
        cur.close()
        conn.close()


class DimCountriesQueries:
    """
    SQL queries for managing the dim_countriescodes table.
    """

    drop_table_query = """
    DROP TABLE IF EXISTS dim_countriescodes;
    """

    create_table_query = """
    CREATE TABLE dim_countriescodes (
        country_code CHAR(3) PRIMARY KEY,
        country_name VARCHAR(255) NOT NULL
    );
    """

    insert_query = """
    INSERT INTO dim_countriescodes (country_name, country_code)
    VALUES (%s, %s);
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
        execute_ddl(conn_params, DimCountriesQueries.drop_table_query)
        execute_ddl(conn_params, DimCountriesQueries.create_table_query)
        insert_data(conn_params, DimCountriesQueries.insert_query, data_df)
        logging.info("Data insertion completed successfully.")
    except Exception as e:
        logging.error(f"An unexpected error occurred: {e}")
