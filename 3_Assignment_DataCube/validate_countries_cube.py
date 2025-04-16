from rdflib import Graph
from rdflib.plugins.sparql import prepareQuery
import sys

if len(sys.argv) != 2:
    print("Usage: python validate_countries_cube.py <file.ttl>")
    sys.exit(1)

ttl_file = sys.argv[1]
g = Graph()
g.parse(ttl_file, format="turtle")

violations = []

# Constraint IC-1: All observations must have a dataSet
q1 = """
ASK WHERE {
  ?obs a <http://purl.org/linked-data/cube#Observation> .
  FILTER NOT EXISTS { ?obs <http://purl.org/linked-data/cube#dataSet> ?ds }
}
"""

if g.query(q1).askAnswer:
    violations.append("IC-1: An observation is missing qb:dataSet")

# Constraint IC-2: All dataSets must have a structure
q2 = """
ASK WHERE {
  ?ds a <http://purl.org/linked-data/cube#DataSet> .
  FILTER NOT EXISTS { ?ds <http://purl.org/linked-data/cube#structure> ?s }
}
"""

if g.query(q2).askAnswer:
    violations.append("IC-2: A DataSet is missing qb:structure")

# Constraint IC-3: DSD must include all used dimensions 
q3 = """
ASK WHERE {
  ?obs a <http://purl.org/linked-data/cube#Observation> ;
       ?dim ?val .
  ?dim a <http://purl.org/linked-data/cube#DimensionProperty> .
  ?obs <http://purl.org/linked-data/cube#dataSet> ?ds .
  ?ds <http://purl.org/linked-data/cube#structure> ?dsd .
  FILTER NOT EXISTS {
    ?dsd <http://purl.org/linked-data/cube#component> ?cs .
    ?cs <http://purl.org/linked-data/cube#dimension> ?dim
  }
}
"""


if g.query(q3).askAnswer:
    violations.append("IC-3: A dimension used in an observation is not declared in the DSD")

# IC-3 (complete): DSD must include at least one measure
q3_complete = """
ASK WHERE {
  ?dsd a qb:DataStructureDefinition .
  FILTER NOT EXISTS {
    ?dsd qb:component ?comp .
    ?comp qb:measure ?measure
  }
}
"""

if g.query(q3_complete).askAnswer:
    violations.append("IC-3: DataStructureDefinition must include at least one measure")

# Constraint IC-4: DSD must include all used measures 
q4 = """
ASK WHERE {
  ?obs a <http://purl.org/linked-data/cube#Observation> ;
       ?measure ?val .
  ?measure a <http://purl.org/linked-data/cube#MeasureProperty> .
  ?obs <http://purl.org/linked-data/cube#dataSet> ?ds .
  ?ds <http://purl.org/linked-data/cube#structure> ?dsd .
  FILTER NOT EXISTS {
    ?dsd <http://purl.org/linked-data/cube#component> ?cs .
    ?cs <http://purl.org/linked-data/cube#measure> ?measure
  }
}
"""

if g.query(q4).askAnswer:
    violations.append("IC-4: A measure used in an observation is not declared in the DSD")

# IC-5: Concept dimensions must have code lists
q5 = """
ASK WHERE {
  ?dim a qb:DimensionProperty ;
       rdfs:range skos:Concept .
  FILTER NOT EXISTS { ?dim qb:codeList ?list }
}
"""

if g.query(q5).askAnswer:
    violations.append("IC-5: A dimension with range skos:Concept is missing qb:codeList")

# Constraint IC-10: Slice must point to slice structure 
q10 = """
ASK WHERE {
  ?slice a <http://purl.org/linked-data/cube#Slice> .
  FILTER NOT EXISTS { ?slice <http://purl.org/linked-data/cube#sliceStructure> ?skey }
}
"""

if g.query(q10).askAnswer:
    violations.append("IC-10: A slice is missing qb:sliceStructure")

# Constraint IC-18: Each dimension must have rdfs:range or be used with typed literals 
q18 = """
ASK WHERE {
  ?dim a <http://purl.org/linked-data/cube#DimensionProperty> .
  FILTER NOT EXISTS { ?dim <http://www.w3.org/2000/01/rdf-schema#range> ?r }
}
"""

if g.query(q18).askAnswer:
    violations.append("IC-18: A dimension is missing rdfs:range")

# IC-19: Attributes must have range
q19 = """
ASK WHERE {
  ?attr a qb:AttributeProperty .
  FILTER NOT EXISTS { ?attr rdfs:range ?r }
}
"""

if g.query(q19).askAnswer:
    violations.append("IC-19: An attribute is missing rdfs:range")

if violations:
    print("Data cube validation failed:")
    for v in violations:
        print(" -", v)
else:
    print("Well-formed data cube.")
