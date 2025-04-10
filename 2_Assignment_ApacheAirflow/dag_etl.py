import logging
from datetime import datetime, timedelta
from typing import Dict, List
#Exctract scripts
import utils.extract_scripts.extract_educationpay as extract_educationscript
import utils.extract_scripts.extract_GDP as extract_gdpscript
import utils.extract_scripts.extract_happines as extract_happinesscript
import utils.extract_scripts.extract_immigration as extract_immigrationscript
import utils.extract_scripts.extract_unemployment as extract_unemploymentscript
#Transform scripts
import utils.transform_scripts.transform_dimtable as transform_dimtablescript
import utils.transform_scripts.transform_happines as transform_happinesscript
import utils.transform_scripts.transform_immigration as transform_immigrationscript
import utils.transform_scripts.transform_joinall as transform_joinallscript
import utils.transform_scripts.transform_worldbank as transform_worldbankscript
#Load scripts
import utils.load_scripts.load_dim as load_dimscript
import utils.load_scripts.load_fact as load_factscript

from airflow.decorators import dag, task, task_group
from airflow.hooks.postgres_hook import PostgresHook

default_args = {
    "owner": "koupil",
    "retries": 3,
    "retry_delay": timedelta(minutes=5),
}


@dag(
    dag_id="dag_etl",
    default_args=default_args,
    start_date=datetime(2024, 3, 25),
    schedule_interval="@daily",
    catchup=False,
)
def etl_countries():
    @task_group(group_id="extract")
    def extract() -> Dict[str, str]:
        @task()
        def extract_educationpay(url: str) -> str:
            try:
                output_file_path = "ex_files/EDUCATION.csv"
                data = extract_educationscript.create_header()
                content = extract_educationscript.fetch_content(url)
                extract_educationscript.append_data(data, content)
                extract_educationscript.save_as_csv(data, output_file_path)
                logging.info("File was successfully saved as " + output_file_path)
                return output_file_path
            except Exception:
                logging.error("Failed to download file content.")
                raise
        @task()
        def extract_GDP(url: str) -> str:
            try:
                output_file_path = "ex_files/GDP.csv"
                data = extract_gdpscript.create_header()
                content = extract_gdpscript.fetch_content(url)
                extract_gdpscript.append_data(data, content)
                extract_gdpscript.save_as_csv(data, output_file_path)
                logging.info("File was successfully saved as " + output_file_path)
                return output_file_path
            except Exception:
                logging.error("Failed to download file content.")
                raise
        @task()
        def extract_happines(url: str) -> str:
            try: 
                output_file_path = "ex_files/HAPPINESS.csv" 
                zip_content = extract_happinesscript.fetch_zip_content(url) 
                file_content = extract_happinesscript.extract_csv_from_zip(zip_content)
                extract_happinesscript.save_as_csv(file_content, output_file_path) 
                logging.info("File was successfully saved as " + output_file_path)
                return output_file_path
            except Exception:
                logging.error("Failed to download file content.")
                raise
        @task()
        def extract_immigration(url: str) -> str:
            try:
                output_file_path = "ex_files/IMMIGRATION.csv"
                html_content = extract_immigrationscript.fetch_html_content(url)
                table = extract_immigrationscript.extract_table(html_content)
                extract_immigrationscript.save_as_csv(table, output_file_path)
                logging.info("File was successfully saved as " + output_file_path)
                return output_file_path
            except Exception:
                logging.error("Failed to download file content.")
                raise
        @task()
        def extract_unemployment(url: str) -> str:
            try:
                output_file_path = "ex_files/UNEMPLOYMENT.csv"
                data = extract_unemploymentscript.create_header()
                content = extract_unemploymentscript.fetch_content(url)
                extract_unemploymentscript.append_data(data, content)
                extract_unemploymentscript.save_as_csv(data, output_file_path)
                logging.info("File was successfully saved as " + output_file_path)
                return output_file_path
            except Exception:
                logging.error("Failed to download file content.")
                raise
    
        educationpay_df = extract_educationpay("https://api.worldbank.org/v2/en/indicator/SE.XPD.TOTL.GB.ZS?downloadformat=excel")
        gdp_df = extract_GDP("https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.KD.ZG?downloadformat=excel")
        happines_df = extract_happines("https://www.kaggle.com/datasets/anas123siddiqui/happiness-index-data/download?datasetVersionNumber=1")
        immigration_df = extract_immigration("https://en.wikipedia.org/wiki/List_of_sovereign_states_by_immigrant_and_emigrant_population")
        unemployment_df = extract_unemployment("https://api.worldbank.org/v2/en/indicator/SL.UEM.TOTL.NE.ZS?downloadformat=excel")

        return {
            "educationpay_df" : educationpay_df,
            "gdp_df" : gdp_df,
            "happines_df" : happines_df, 
            "immigration_df" : immigration_df,
            "unemployment_df" : unemployment_df
        }

    @task_group(group_id="transform")
    def transform(datasets: Dict[str, str]):
        @task
        def transform_worldbank_datasets(input_file_path: str, output_file_path: str) -> str:
            try:
                input = input_file_path
                output = output_file_path
                data = transform_worldbankscript.load_csv_to_dataframe(input)
                data = transform_worldbankscript.rename_columns(data, {"Country Name" : "Country"})
                data = transform_worldbankscript.round_column(data, 2)
                data = transform_worldbankscript.save_dataframe_to_csv(data, output)
                return output_file_path
            except Exception as e:
                logging.error(f"Failed to process the data: {e}")
                raise
        @task()
        def transform_immigration_dataset(input_file_path: str, output_file_path: str) -> str:
            try:
                input = input_file_path
                output = output_file_path
                data = transform_immigrationscript.load_csv_to_dataframe(input)
                data = transform_immigrationscript.rename_columns(data, {"Percentage  of total population" : "Percentage of immigrants"})
                data = transform_immigrationscript.project_columns(data, ["Country", "Percentage of immigrants"])
                data = transform_immigrationscript.save_dataframe_to_csv(data, output)
                return output_file_path
            except Exception as ex:
                logging.error(f"Failed to process the data: {ex}")
                raise

        @task
        def transform_happines_dataset(input_file_path: str, output_file_path: str) -> str:
            try:
                input = input_file_path
                output = output_file_path
                data = transform_happinesscript.load_csv_to_dataframe(input)
                data = transform_happinesscript.sort_alphabetic(data, "Country or region")
                data = transform_happinesscript.rename_columns(data, {"Country or region" : "Country", "Score_2022" : "Happines Score"})
                data = transform_happinesscript.round_column(data, 2)
                transform_happinesscript.save_dataframe_to_csv(data, output)
                return output_file_path
            except Exception as e:
                logging.error(f"Failed to process the data: {e}")
                raise
        
        @task
        def transform_joinall_datasets(input_file_list: str, output_file_path: str) -> str:
            try:
                input_list = input_file_list
                output = output_file_path
                file_pathlist = transform_joinallscript.read_txt_file(input_list)
                csv_list = transform_joinallscript.load_csv_to_dataframes(file_pathlist)
                finaltable = transform_joinallscript.join(csv_list)
                finaltable = transform_joinallscript.drop_column(finaltable, "Country")
                transform_joinallscript.save_to_csv(finaltable, output)
                return output_file_path
            except Exception as e:
                logging.error(f"Failed to process the data: {e}")
                raise
        @task
        def transform_allpaths(file_paths: list, output_file_path: str) -> str:
            try:
                transform_joinallscript.write_paths_to_txt(file_paths, output_file_path)
                return output_file_path
            except Exception as e:
                logging.error(f"Failed to save DataFrames to CSV files: {e}")
                raise

        @task
        def transform_dimtable_dataset(input_file_path1: str, input_file_path2: str, output_file_path: str) -> str:
            try:
                input1 = input_file_path1
                input2 = input_file_path2
                output = output_file_path
                data = transform_dimtablescript.load_csv_to_dataframe(input1)
                data2 = transform_dimtablescript.load_csv_to_dataframe(input2)
                data = transform_dimtablescript.project_columns(data, ["Country", "Code"])
                data = transform_dimtablescript.filter_countries(data, data2)
                transform_dimtablescript.save_dataframe_to_csv(data, output)
                return output_file_path
            except Exception as e:
                logging.error(f"Failed to save DataFrames to CSV files: {e}")
                raise

        tr_gdp = transform_worldbank_datasets("ex_files/GDP.csv", "tr_files/trGDP.csv")
        tr_education = transform_worldbank_datasets("ex_files/EDUCATION.csv", "tr_files/trEDUCATION.csv")
        tr_unemployment = transform_worldbank_datasets("ex_files/UNEMPLOYMENT.csv", "tr_files/trUNEMPLOYMENT.csv")
        tr_immigration = transform_immigration_dataset("ex_files/IMMIGRATION.csv", "tr_files/trIMMIGRATION.csv")
        tr_happines = transform_happines_dataset("ex_files/HAPPINES.csv", "tr_files/trHAPPINES.csv")
        all_trfiles = transform_allpaths([tr_gdp, tr_education, tr_unemployment, tr_immigration, tr_happines], "tr_files/all.txt")
        joined_facttable = transform_joinall_datasets(all_trfiles, "res_files/joined_facttable.csv")
        dim_table = transform_dimtable_dataset("tr_files/trGDP.csv" , "res_files/joined_facttable.csv", "res_files/dimtable.csv")
        
        return {
            "joined_facttable" : joined_facttable,
            "dim_table" : dim_table
        }

    @task_group(group_id="load")
    def load(datasets: Dict[str, str]):
        def drop_table(ddl_statement: str) -> None:
            hook = PostgresHook(postgres_conn_id="postgres_webik")
            hook.run(ddl_statement)

        def create_table(ddl_statement: str) -> None:
            hook = PostgresHook(postgres_conn_id="postgres_webik")
            hook.run(ddl_statement)

        def alter_table(ddl_statement: str) -> None:
            hook = PostgresHook(postgres_conn_id="postgres_webik")
            hook.run(ddl_statement)

        def insert_data(table_name: str, file_path: str) -> None:
            try:
                hook = PostgresHook(postgres_conn_id="postgres_webik")
                with open(file_path, "r") as f:
                    columns = f.readline().strip().split(",")
                    # Assuming first line contains column names
                    copy_sql = f"COPY {table_name} ({', '.join(columns)}) FROM STDIN WITH CSV HEADER"
                    hook.copy_expert(copy_sql, f.name)
            except FileNotFoundError:
                logging.error(f"File '{file_path}' not found.")
                raise
            except Exception as e:
                logging.error(f"An error occurred while reading data from file: {e}")
                raise

        @task
        def drop_tables(datasets: Dict[str, str]) -> Dict[str, str]:
            drop_table(load_factscript.FactCountriesQueries.drop_table_query)
            drop_table(load_dimscript.DimCountriesQueries.drop_table_query)
            return datasets

        @task
        def create_tables(datasets: Dict[str, str]) -> Dict[str, str]:
            create_table(load_factscript.FactCountriesQueries.create_table_query)
            create_table(load_dimscript.DimCountriesQueries.create_table_query)
            return datasets

        @task
        def bulk_loading(datasets: Dict[str, str]) -> Dict[str, str]:
            insert_data("joined_facttable", datasets["joined_facttable"])
            insert_data("dim_table", datasets["dim_table"])
            return datasets

        datasets = drop_tables(datasets)
        datasets = create_tables(datasets)
        datasets = bulk_loading(datasets)

    initial_datasets = extract()
    clean_datasets = transform(initial_datasets)
    load(clean_datasets)

dag_etl_countries = etl_countries()
