#Sort, rename, round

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

def sort_alphabetic(dataframe: pd.DataFrame, column: str) -> pd.DataFrame:
    try:
        data = dataframe.sort_values(by=column, ascending=True)
        return data
    except Exception as e:
        logging.error(f"Problem sorting the column")
        raise

def rename_columns(dataframe: pd.DataFrame, column_names: dict) -> pd.DataFrame: 
    try:
        return dataframe.rename(columns=column_names, copy = False)                     #Recibe mapperdict-like or function
    except Exception as e:
        logging.error(f"Problem renaming the columns: {e}")

def round_column(df: pd.DataFrame, decimals: int = 2) -> pd.DataFrame:
    try:
        df[df.select_dtypes(include='number').columns] = df.select_dtypes(include='number').round(decimals)
        return df
    except Exception as e:
        logging.error(f"Problem rounding: {e}")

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
            logging.error(f"Usage: <script.py> <input_file> <output_file>")
            sys.exit(1)
        input = sys.argv[1]
        output = sys.argv[2]
        data = load_csv_to_dataframe(input)
        data = sort_alphabetic(data, "Country or region")
        data = rename_columns(data, {"Country or region" : "Country", "Score_2022" : "Happines Score"})
        data = round_column(data, 2)
        save_dataframe_to_csv(data, output)
    except Exception:
        raise

    
