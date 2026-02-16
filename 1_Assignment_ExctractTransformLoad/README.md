# Extract, Transform, Load

## Requirements
- **Python package:** `xlrd` and all in the presented `requirements.txt`

## Procedure

### 1. Extract
We will extract **five different datasets** to prepare in the data warehouse for a potential analysis of whether **happiness is correlated with GDP growth** and how **immigration** and **government expenditure** influence this relationship.

#### Datasets & Extraction Commands:

- **GDP**  
  Extracts a World Bank GDP dataset and saves it as a CSV file.  
  ```sh
  python extract_scripts/extract_GDP.py \
    https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.KD.ZG?downloadformat=excel \
    ex_files/GDP.csv
  ```

- **Unemployment**  
  Extracts a World Bank unemployment dataset and saves it as a CSV file.  
  ```sh
  python extract_scripts/extract_unemployment.py \
    https://api.worldbank.org/v2/en/indicator/SL.UEM.TOTL.NE.ZS?downloadformat=excel \
    ex_files/UNEMPLOYMENT.csv
  ```

- **Expenditure on Education**  
  Extracts a World Bank education expenditure dataset and saves it as a CSV file.  
  ```sh
  python extract_scripts/extract_educationpay.py \
    https://api.worldbank.org/v2/en/indicator/SE.XPD.TOTL.GB.ZS?downloadformat=excel \
    ex_files/EDUCATION.csv
  ```

- **Happiness**  
  Extracts a happiness dataset from Kaggle and saves it as a CSV file.  
  ```sh
  python extract_scripts/extract_happines.py "https://www.kaggle.com/datasets/anas123siddiqui/happiness-index-data/download?datasetVersionNumber=1" ex_files/HAPPINESS.csv
  ```

- **Immigration (Web Scraping)**  
  Scrapes immigration data from Wikipedia and saves it as a CSV file.  
  ```sh
  python extract_scripts/extract_immigration.py \
    https://en.wikipedia.org/wiki/List_of_sovereign_states_by_immigrant_and_emigrant_population \
    ex_files/IMMIGRATION.csv
  ```

---

### 2. Transform
We apply **nine different transformations** across the datasets: 
- **Join**
- **Drop**
- **Sort**
- **Rename**
- **Round**
- **Project**
- **Filter**

#### Transformation Scripts & Commands:

- **Transform World Bank datasets (GDP, Education, Unemployment)**
  - Applies **rename** and **round** transformations to format these datasets.
  ```sh
  python transform_scripts/transform_worldbank.py ex_files/GDP.csv tr_files/trGDP.csv
  python transform_scripts/transform_worldbank.py ex_files/EDUCATION.csv tr_files/trEDUCATION.csv
  python transform_scripts/transform_worldbank.py ex_files/UNEMPLOYMENT.csv tr_files/trUNEMPLOYMENT.csv
  ```

- **Transform Immigration dataset**
  - Uses **projection** and **rename** transformations.
  ```sh
  python transform_scripts/transform_immigration.py ex_files/IMMIGRATION.csv tr_files/trIMMIGRATION.csv
  ```

- **Transform Happiness dataset**
  - Uses **sorting**, **rename**, and **round** transformations.
  ```sh
  python transform_scripts/transform_happines.py ex_files/HAPPINES.csv tr_files/trHAPPINES.csv
  ```

- **Join all transformed datasets**
  - Uses **drop**, **normalize** and **join** transformations to create the fact table.
  ```sh
  python transform_scripts/transform_joinall.py tr_files/all.txt res_files/joined_facttable.csv
  ```

- **Create Dimension Table**
  - Uses **projection** and **filter** transformations.
  ```sh
  python transform_scripts/transform_dimtable.py tr_files/trGDP.csv res_files/joined_facttable.csv res_files/dimtable.csv
  ```
---

### 3. Load
Two different load scripts are used:

- **Load Dimension Table (`dimtable.csv`)** (row-by-row method)
  ```sh
  python load_scripts/load_dim.py config_file.csv res_files/dimtable.csv
  ```

- **Load Fact Table (`joined_facttable.csv`)** (bulk method)
  ```sh
  python load_scripts/load_fact.py config_file.csv res_files/joined_facttable.csv
  ```

---

## Summary
This process extracts, transforms, and loads datasets related to GDP growth, unemployment, education expenditure, happiness, and immigration. The goal is to analyze the correlation between GDP growth and happiness while considering additional factors such as immigration and government spending.

Each script follows a structured execution order, ensuring a clean data pipeline from extraction to loading into a database.

---

### Notes
- Ensure you have `xlrd` installed: `pip install xlrd`
- Update the Happiness dataset download URL as needed.
- Output files are stored in `ex_files/`, `tr_files/`, and `res_files/` directories.

