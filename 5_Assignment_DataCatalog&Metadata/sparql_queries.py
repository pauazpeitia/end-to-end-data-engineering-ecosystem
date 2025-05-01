#!/usr/bin/env python3
from rdflib import Graph
import sys

def run_queries(catalog_path: str):
    g = Graph()
    g.parse(catalog_path, format="turtle")

    query1 = """
    SELECT ?datasetTitle ?keyword
    WHERE {
        ?dataset a <http://www.w3.org/ns/dcat#Dataset> ;
                 <http://purl.org/dc/terms/title> ?datasetTitle ;
                 <http://www.w3.org/ns/dcat#keyword> ?keyword .
    }
    """
    print("Query 1: Dataset titles and their keywords")
    for row in g.query(query1):
        print(f"- {row.datasetTitle} | Keyword: {row.keyword}")
    print("\n")

    query2 = """
    SELECT ?distribution ?mediaType ?byteSize
    WHERE {
        ?distribution a <http://www.w3.org/ns/dcat#Distribution> ;
                      <http://www.w3.org/ns/dcat#mediaType> ?mediaType .
        OPTIONAL { ?distribution <http://www.w3.org/ns/dcat#byteSize> ?byteSize }
    }
    """
    print("Query 2: Distributions with media type and byte size")
    for row in g.query(query2):
        print(f"- Distribution: {row.distribution}")
        print(f"  Media Type: {row.mediaType}")
        print(f"  Byte Size: {row.byteSize if row.byteSize else 'N/A'}")
    print("\n")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python query_catalog.py <input_file.ttl>")
        sys.exit(1)

    run_queries(sys.argv[1])