import csv
import logging
import sys
from typing import List

import requests
from lxml import html

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

def fetch_html_content(url: str) -> html.HtmlElement:
    try:
        response = requests.get(url)
        response.raise_for_status()  
        html_content: bytes = response.content                  #variable type bytes con el codigo html en si
        return html.fromstring(html_content)                    
    except requests.exceptions.RequestException as e:
        logging.error(f"Error fetching URL: {e}")
        raise

def extract_table(tree: html.HtmlElement) -> List[List[str]]:   #Cada sublista es una fila
    try:
        tables = tree.xpath("//table")                          #Lista que contiene todas las tables
        rows = tables[1].xpath(".//tr")                         #Lista de todas las rows (SOLO de la SEGUNDA tabla)
        table_data = []
        for row in rows:                                 
            data = [td.text_content().strip() for td in row.xpath(".//th | .//td")]
            table_data.append(data)
        return table_data
    except IndexError as e:
        logging.error(f"IndexError: {e}")
        raise

def save_as_csv(data: List[List[str]], filename: str) -> None:
    try:
        with open(filename, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            for row in data:
                writer.writerow(row)
    except Exception as e:
        logging.error(f"An unexpected error occurred: {e}")
        raise

if __name__ == "__main__":
    if len(sys.argv) != 3:
        logging.error("Usage: python script.py <url> <output_file_path>")
        sys.exit(1)
    url = sys.argv[1]
    output_file_path = sys.argv[2]
    try:
        html_content = fetch_html_content(url)
        table = extract_table(html_content)
        save_as_csv(table, output_file_path)
        logging.info("File was successfully saved as " + output_file_path)
    except Exception:
        logging.error("Failed to download file content.")
