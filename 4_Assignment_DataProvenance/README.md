# Provenance Document Generator for ETL and Data Cube Workflow

This repository contains a Python script that generates a provenance document using the [W3C PROV-O ontology](https://www.w3.org/TR/prov-o/). The document describes an ETL workflow, data cube creation process, and visualization tasks involving various datasets.

---

## System Requirements

- **Python**: 3.8 or higher  
- **pip**: Python package manager

### Required Python Packages

- `rdflib` (>=6.0.0)


## Installation Instructions


1. **Install required packages**:

   ```bash
   pip install rdflib
   ```



## Script Description

### `generate_provenance.py`

This is the main script that creates an RDF graph representing the provenance of:

- Downloaded datasets (GDP, education, unemployment, immigration, happiness)
- ETL processes (via Apache Airflow)
- Data cube creation
- Visualization of results

The script uses RDFLib to model the provenance using terms from PROV-O, including **entities**, **activities**, **agents**, and **qualified relationships**.

---

##  Inputs

No external inputs are required during execution.

All URIs, literals, and provenance relationships are hardcoded based on a predefined workflow and data sources.

---

##  Outputs

A serialized **TriG file** (RDF in TriG format) containing the provenance graph.

### Example usage:

```bash
python generate_provenance.py output_provenance.trig
```

This will generate a file named `output_provenance.trig` in the current directory, containing the full provenance model.

---

## Output Example

The output file includes:

- `prov:Entity` instances for each dataset and visualization artifact
- `prov:Activity` instances for ETL, visualization, and data cube generation
- `prov:Agent` instances for software tools, organizations, and the author
- Use of qualified terms like:
  - `prov:qualifiedUsage`
  - `prov:qualifiedAssociation`
  - `prov:qualifiedGeneration`

---

## 📘 References

- [W3C PROV-O Ontology](https://www.w3.org/TR/prov-o/)
- [RDFLib Documentation](https://rdflib.readthedocs.io/)

---

