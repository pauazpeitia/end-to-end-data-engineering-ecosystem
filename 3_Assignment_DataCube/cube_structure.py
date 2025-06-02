import psycopg2
from rdflib import Graph, Literal, Namespace, RDF, RDFS, URIRef, XSD
import json

# Load DB config (or replace with your static values)
db_config = {
    "host": "webik.ms.mff.cuni.cz",
    "database": "ndbi046",
    "user": "stud_82104175",
    "password": "Sel!Tue#432"
}

# Namespaces
BASE = Namespace("http://example.org/cube/countries/")
QB = Namespace("http://purl.org/linked-data/cube#")
SDMX_DIMENSION = Namespace("http://purl.org/linked-data/sdmx/2009/dimension#")
SDMX_MEASURE = Namespace("http://purl.org/linked-data/sdmx/2009/measure#")
SKOS = Namespace("http://www.w3.org/2004/02/skos/core#")
DCT = Namespace("http://purl.org/dc/terms/")

# Create RDF graph
g = Graph()
g.bind("qb", QB)
g.bind("sdmx-dimension", SDMX_DIMENSION)
g.bind("sdmx-measure", SDMX_MEASURE)
g.bind("skos", SKOS)
g.bind("dct", DCT)
g.bind("base", BASE)

# Define DSD
dsd = BASE["dsd/countries"]
g.add((dsd, RDF.type, QB.DataStructureDefinition))

# --- Dimensions ---

# Country Dimension
country_dim = BASE["dimension/country"]
g.add((country_dim, RDF.type, QB.DimensionProperty))
g.add((country_dim, RDFS.label, Literal("Country", lang="en")))
g.add((country_dim, RDFS.subPropertyOf, SDMX_DIMENSION.refArea))
g.add((country_dim, RDFS.range, XSD.string))

# Economic Status Dimension
econ_dim = BASE["dimension/economic_status"]
g.add((econ_dim, RDF.type, QB.DimensionProperty))
g.add((econ_dim, RDFS.label, Literal("Economic Status", lang="en")))
g.add((econ_dim, RDFS.subPropertyOf, SDMX_DIMENSION.economicActivity))

# Define concept scheme for economic status
econ_scheme = BASE["concept-scheme/economic-status"]
g.add((econ_scheme, RDF.type, SKOS.ConceptScheme))
g.add((econ_scheme, RDFS.label, Literal("Economic Status Scheme", lang="en")))

# Define economic status concepts
econ_levels = ["High", "Medium", "Low"]
for level in econ_levels:
    concept = BASE[f"concept/econ/{level.lower()}"]
    g.add((concept, RDF.type, SKOS.Concept))
    g.add((concept, SKOS.prefLabel, Literal(level, lang="en")))
    g.add((concept, SKOS.inScheme, econ_scheme))

# Declare the range of the dimension as the concept scheme
g.add((econ_dim, RDFS.range, econ_scheme))

# --- Measure ---

happiness_measure = BASE["measure/happiness"]
g.add((happiness_measure, RDF.type, QB.MeasureProperty))
g.add((happiness_measure, RDFS.label, Literal("Happiness Score", lang="en")))
g.add((happiness_measure, RDFS.subPropertyOf, SDMX_MEASURE.obsValue))
g.add((happiness_measure, RDFS.range, XSD.float))

# --- Components ---

g.add((dsd, QB.component, BASE["component/country"]))
g.add((BASE["component/country"], QB.dimension, country_dim))
g.add((BASE["component/country"], QB.componentProperty, country_dim))

g.add((dsd, QB.component, BASE["component/economic"]))
g.add((BASE["component/economic"], QB.dimension, econ_dim))
g.add((BASE["component/economic"], QB.componentProperty, econ_dim))

g.add((dsd, QB.component, BASE["component/happiness"]))
g.add((BASE["component/happiness"], QB.measure, happiness_measure))
g.add((BASE["component/happiness"], QB.componentProperty, happiness_measure))

# --- Slice Key ---

slice_key = BASE["sliceKey/byEconomicStatus"]
g.add((slice_key, RDF.type, QB.SliceKey))
g.add((dsd, QB.sliceKey, slice_key))
g.add((slice_key, QB.componentProperty, econ_dim))

# --- Dataset ---

dataset = BASE["dataset/countries"]
g.add((dataset, RDF.type, QB.DataSet))
g.add((dataset, RDFS.label, Literal("Countries Dataset", lang="en")))
g.add((dataset, QB.structure, dsd))
g.add((dataset, DCT.publisher, Literal("Student Example")))
g.add((dataset, DCT.language, Literal("en")))

# --- Connect to DB and Extract Observations ---

try:
    conn = psycopg2.connect(**db_config)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT country_code, happiness_score, 
               CASE 
                   WHEN gdp > 1000000 THEN 'High'
                   WHEN gdp > 500000 THEN 'Medium'
                   ELSE 'Low'
               END as econ_status
        FROM fact_countries
        WHERE happiness_score IS NOT NULL
    """)

    for code, score, status in cursor.fetchall():
        obs = BASE[f"obs/{code}"]
        g.add((obs, RDF.type, QB.Observation))
        g.add((obs, QB.dataSet, dataset))
        g.add((obs, country_dim, Literal(code)))
        g.add((obs, econ_dim, BASE[f"concept/econ/{status.lower()}"]))
        g.add((obs, happiness_measure, Literal(float(score), datatype=XSD.float)))

    # --- Slice for High Income ---
    high_income_slice = BASE["slice/highIncome"]
    g.add((high_income_slice, RDF.type, QB.Slice))
    g.add((high_income_slice, QB.sliceStructure, slice_key))
    g.add((dataset, QB.slice, high_income_slice))
    g.add((high_income_slice, econ_dim, BASE["concept/econ/high"]))

    cursor.execute("""
        SELECT country_code FROM fact_countries 
        WHERE gdp > 1000000 AND happiness_score IS NOT NULL
    """)
    
    for (code,) in cursor.fetchall():
        obs = BASE[f"obs/{code}"]
        g.add((high_income_slice, QB.observation, obs))

    # --- Serialize ---
    g.serialize("countries_cube.ttl", format="turtle")
    print("RDF Data Cube written to countries_cube.ttl")

except Exception as e:
    print(f"Error: {e}")
finally:
    if 'conn' in locals():
        conn.close()
