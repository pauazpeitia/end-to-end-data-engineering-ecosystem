# End-to-End Data Engineering Portfolio

###  Data Engineering Course – Charles University

This repository contains a comprehensive collection of projects developed during the **Data Engineering** course at **Charles University (CUNI)**.

It demonstrates the implementation of the **full data lifecycle**: from initial extraction and orchestration to multidimensional analysis, metadata management, and data governance.

---

##  Project Modules

Each module represents a critical stage in the data engineering pipeline. Please refer to the specific `README` within each folder for technical details.

### 1. Extract, Transform, Load (ETL)
**Core Pipeline:** Implementation of data integration from heterogeneous sources (World Bank API, Kaggle, Web Scraping via Wikipedia).
* *Focus:* Data cleaning, schema unification, and Python-based transformations (`pandas`, `xlrd`).

### 2. Orchestration (Apache Airflow)
**ETL DAG for Indicators:** Automated workflow management for the country-level datasets.
* *Focus:* DAG design, task scheduling, and dependency management.

### 3. Analytics & OLAP
**Data Cube Construction:** Multidimensional analysis structures built for aggregating metrics (e.g., GDP vs. Happiness).
* *Focus:* Roll-up/Drill-down operations and OLAP cube design.

### 4. Data Provenance
**Lineage Tracking:** Generation of provenance documentation using the **PROV-O** ontology.
* *Focus:* Ensuring reproducibility and tracking the history of data transformations through the pipeline.

### 5. Metadata & Semantics
**DCAT Catalog & SPARQL:** Implementation of a Data Catalog using DCAT vocabulary.
* *Focus:* Asset discoverability, RDF serialization (Turtle), and SPARQL querying endpoints.

### 6. Data Governance
**Data Catalog Documentation:** Comprehensive documentation on data integrity constraints and quality assurance.
* *Focus:* Schema validation, referential integrity, and metadata standards.

---

## Tech Stack
* **Languages:** Python, SQL, SPARQL
* **Orchestration:** Apache Airflow
* **Libraries:** Pandas, BeautifulSoup, RDFLib
* **Concepts:** ETL, OLAP, Linked Data (Semantic Web), Data Governance

---

*For detailed instructions on how to run each specific module, please navigate to the corresponding folder.*