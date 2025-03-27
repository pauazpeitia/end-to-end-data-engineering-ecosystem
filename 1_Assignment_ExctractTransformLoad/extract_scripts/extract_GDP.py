import csv          
import logging      
import sys          
import requests  
from typing import Any, Dict, List  
from io import BytesIO 
import pandas as pd 
  
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")    

def fetch_content(url: str) -> BytesIO:                                      
    try: 
        response = requests.get(url) 
        response.raise_for_status()                                             
        return BytesIO(response.content)                                                 
    except requests.exceptions.RequestException as e:                            
        logging.error(f"Error downloading file from URL: {e}") 
        raise 
  
def create_header() -> Dict[str, List[Any]]: 
    return {"Country Name": [], "Code": [], "GDP": []}

def append_data(data: Dict[str, List[Any]], input_content: BytesIO) -> None:    #'*': Adaptarse al excel determinado
    try:
        df = pd.read_excel(input_content, header=None)  # Lee el archivo Excel sin considerar ninguna fila como encabezado
        df = pd.read_excel(input_content, skiprows=4)   # Vuelve a leer el Excel, skip primeras 3 filas *
        country_column = df.iloc[:, 0]  # A (Country Name)
        code_column = df.iloc[:, 1]     # B (Code)
        gdp_column = df.iloc[:, 55]     # BO (GDP 2022)
        data["Country Name"].extend(country_column)
        data["Code"].extend(code_column)
        data["GDP"].extend(gdp_column)
    except Exception as e:
        logging.error(f"Error appending the data: {e}")
        raise

def save_as_csv(data: Dict[str, List[Any]], filename: str) -> None:
    try:
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(data.keys())
            rows = zip(*data.values())  # Transpone las listas para agrupar los valores de "Country Name", "Code", "GDP" en filas.
            writer.writerows(rows)
        
    except Exception as e:
        logging.error(f"Error saving data as CSV file: {e}")
        raise

if __name__ == "__main__":
    if len(sys.argv) != 3:
            logging.error("Usage: python script.py <url> <output_file_path>")
            sys.exit(1)
    try:
        url = sys.argv[1]
        output_file_path = sys.argv[2]
        data = create_header()
        content = fetch_content(url)
        append_data(data, content)
        save_as_csv(data, output_file_path)
        logging.info("File was successfully saved as " + output_file_path)
    except Exception as e:
        logging.error(f"Error in the process {e}")
        raise 
