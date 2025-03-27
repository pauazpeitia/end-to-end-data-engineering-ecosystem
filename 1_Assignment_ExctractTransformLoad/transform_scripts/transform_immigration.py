#Project only interesting columns

import logging 
import sys 
import pandas as pd 

logging.basicConfig(level = logging.INFO, format="%(levelname)s: %(message)s") 

def load_csv_to_dataframe(file_path: str) -> pd.DataFrame: 
    try:
        return pd.read_csv(file_path)
    except Exception as e:
        logging.error(f"Problem loading the csv file path: {e}")
        raise 

def rename_columns(dataframe: pd.DataFrame, column_names: dict) -> pd.DataFrame: 
    try:
        return dataframe.rename(columns=column_names, copy = False)                     #Recibe mapperdict-like or function
    except Exception as e:
        logging.error(f"Problem renaming the columns: {e}")

def project_columns(dataframe: pd.DataFrame, columns: list) -> pd.DataFrame: 
    try:
        return dataframe[columns]
    except Exception as e:
        logging.error(f"Problem projecting columns: {e}")

def save_dataframe_to_csv(dataframe: pd.DataFrame, file_path: str) -> None: 
    try:
        dataframe.to_csv(file_path, index=False)
        logging.info(f"Dataframe saved as {file_path}")
    except Exception as e:
        logging.error(f"Error saving the dataframe to csv: {e}")
        raise

if __name__ == "__main__":
    try:
        if len(sys.argv) != 3:
            logging.error(f"Usage: <script.py> <input_filepath> <output_filepath>")
            sys.exit(1)
        input = sys.argv[1]
        output = sys.argv[2]
        data = load_csv_to_dataframe(input)
        data = rename_columns(data, {"Percentage  of total population" : "Percentage of immigrants"})
        data = project_columns(data, ["Country", "Percentage of immigrants"])
        data = save_dataframe_to_csv(data, output)
    except Exception:
        raise
