import csv          
import logging      
import sys          
import zipfile
import io
import requests    

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")    #Se muestran mensajes INFO o superior

def fetch_zip_content(url: str) -> bytes:                                      
    try: 
        response = requests.get(url) 
        response.raise_for_status()  
        return response.content  
    except requests.exceptions.RequestException as e:  
        logging.error(f"Error downloading file from URL: {e}") 
        raise
  
def extract_csv_from_zip(zip_data: bytes) -> str:
    try:
        with zipfile.ZipFile(io.BytesIO(zip_data)) as zf:
            file_name = zf.namelist()[0]  # Obtener el nombre del primer archivo dentro del ZIP
            with zf.open(file_name) as f:
                return f.read()  # Lee contenido CSV
    except Exception as e:
        logging.error(f"Error extracting CSV from ZIP: {e}")
        raise

def save_as_csv(data: bytes, filename: str) -> None:                          
    try:
        decoded_data = data.decode("utf-8")
        csv_reader = csv.DictReader(decoded_data.splitlines())

        # Guardar solo las columnas 'Country or region' y 'Score_2022'
        with open(filename, mode='w', newline='', encoding='utf-8') as f:
            csv_writer = csv.writer(f)
            # Escribimos los encabezados
            csv_writer.writerow(['Country or region', 'Score_2022'])
            # Escribimos las filas con solo las columnas necesarias
            for row in csv_reader:
                country = row.get("Country or region", "N/A")  # "N/A" si no existe la columna
                score_2022 = row.get("Score_2022", "N/A")
                csv_writer.writerow([country, score_2022])

    except Exception as e:
        logging.error(f"Error saving columns to CSV: {e}")
        raise

if __name__ == "__main__": 
    if len(sys.argv) != 3:                                                     
        logging.error("Usage: python script.py <url> <output_file_path>")       
        sys.exit(1) 
    url = sys.argv[1] 
    output_file_path = sys.argv[2] 
    try: 
        zip_content = fetch_zip_content(url) 
        file_content = extract_csv_from_zip(zip_content)
        save_as_csv(file_content, output_file_path) 
        logging.info("File was successfully saved as " + output_file_path) 
    except Exception: 
        logging.error("Failed to download file content.")
