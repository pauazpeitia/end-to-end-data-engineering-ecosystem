#filter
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

def project_columns(dataframe: pd.DataFrame, columns: list) -> pd.DataFrame: 
    try:
        return dataframe[columns]
    except Exception as e:
        logging.error(f"Problem projecting columns: {e}")
        raise

def filter_countries(df1: pd.DataFrame, df2: pd.DataFrame) -> pd.DataFrame:
    try: 
        filtered_df = df1[df1['Code'].isin(df2['Code'])]
        return filtered_df
    except Exception as e:
       logging.error(f"Problem filtering the countries")
       raise

def save_dataframe_to_csv(dataframe: pd.DataFrame, file_path: str) -> None: 
    try:
        dataframe.to_csv(file_path, index=False)
        logging.info(f"Dataframe saved as {file_path}")
    except Exception as e:
        logging.error(f"Error saving the dataframe to csv: {e}")
        raise

if __name__ == "__main__":
    if len(sys.argv) != 4:
        logging.error(f"Usage: <input_path1> <input_path2> <output_path>")
        sys.exit(1)
    try:
        input1 = sys.argv[1]
        input2 = sys.argv[2]
        output = sys.argv[3]
        data = load_csv_to_dataframe(input1)
        data2 = load_csv_to_dataframe(input2)
        data = project_columns(data, ["Country", "Code"])
        data = filter_countries(data, data2)
        save_dataframe_to_csv(data, output)
    except Exception as e:
        logging.error(f"Error in transforming the dataset")
        raise