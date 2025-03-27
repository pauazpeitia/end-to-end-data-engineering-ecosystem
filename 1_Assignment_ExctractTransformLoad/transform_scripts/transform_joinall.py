#join, drop

import logging
import sys

import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

def read_txt_file(file_path: str) -> list:
    try:
        with open(file_path, "r") as file:
            file_paths = [line.strip() for line in file.readlines() if line.strip()]  # Quita espacios y líneas vacías
        return file_paths
    except Exception as e:
        logging.error(f"Error reading the .txt file: {e}")

def load_csv_to_dataframes(file_paths: list) -> list:
    dataframes = []
    for file_path in file_paths:
        try:
            data = pd.read_csv(file_path)
            dataframes.append(data)
        except Exception as e:
            logging.error(f"Error loading CSV {file_path}: {e}")
            raise
    return dataframes

def join(dataframes: list) -> pd.DataFrame:
    try:
        finaldataframe =dataframes[0]
        for dataframe in dataframes[1:]:
            finaldataframe = pd.merge(finaldataframe, dataframe, how="inner") 
        return finaldataframe                                              
    except Exception as e:
        logging.error(f"Error disaggregating columns: {e}")
        raise

def drop_column(dataframe: pd.DataFrame, column: str) -> pd.DataFrame:
    try:
        if column in dataframe.columns:  # Verifica si la columna existe
            dataframe = dataframe.drop(columns=[column])
        else:
            logging.error(f"Column: {column} does not exist")
        return dataframe  
    except Exception as e:
        logging.error(f"Problem droping the column: {e}")

def save_to_csv(data: pd.DataFrame, file_path: str) -> None:
    try:
        data.to_csv(file_path, index=False)
        logging.info(f"Result has been saved to the file: {file_path}")
    except Exception as e:
        logging.error(f"Failed to save the result to CSV file: {e}")
        raise

if __name__ == "__main__":
    try:
        if len(sys.argv) != 3:
            logging.error(f"Usage: <pyscript> <dataframes_list.txt> <output_filepath>")
            sys.exit(1)
        input_list = sys.argv[1]
        output_filepath = sys.argv[2]
        file_pathlist = read_txt_file(input_list)
        csv_list = load_csv_to_dataframes(file_pathlist)
        finaltable = join(csv_list)
        finaltable = drop_column(finaltable, "Country")
        save_to_csv(finaltable, output_filepath)
    except Exception:
        raise