import psycopg2
from rdflib import Graph, Literal, Namespace, RDF, RDFS, URIRef, XSD

# Config PostgreSQL
conn = psycopg2.connect(
    host="webik.ms.mff.cuni.cz",
    port=5432,
    database="ndbi046",
    user="stud_82104175",
    password="Sel!Tue#432"
)

# Namespaces
BASE = Namespace("http://example.org/cube/countries/")
QB = Namespace("http://purl.org/linked-data/cube#")
SDMX_DIM = Namespace("http://purl.org/linked-data/sdmx/2009/dimension#")
SDMX_MEASURE = Namespace("http://purl.org/linked-data/sdmx/2009/measure#")
SKOS = Namespace("http://www.w3.org/2004/02/skos/core#")

# Graph
g = Graph()
g.bind("qb", QB)
g.bind("sdmx-dimension", SDMX_DIM)
g.bind("sdmx-measure", SDMX_MEASURE)
g.bind("skos", SKOS)
g.bind("countries", BASE)

# DSD (Data Structure Definition)
structure = BASE["dsd"]
g.add((structure, RDF.type, QB.DataStructureDefinition))

# Dimension: country_code
dim_country = BASE["dimension/country_code"]
g.add((dim_country, RDF.type, QB.DimensionProperty))
g.add((dim_country, RDFS.label, Literal("Country Code", lang="en")))
g.add((dim_country, SKOS.prefLabel, Literal("Country Code", lang="en")))
g.add((dim_country, RDFS.range, XSD.string))  # Agregado rdfs:range

# Dimension: GDP
dim_gdp = BASE["dimension/gdp"]
g.add((dim_gdp, RDF.type, QB.DimensionProperty))
g.add((dim_gdp, RDFS.label, Literal("GDP (in trillions USD)", lang="en")))
g.add((dim_gdp, SKOS.prefLabel, Literal("GDP", lang="en")))
g.add((dim_gdp, RDFS.range, XSD.decimal))  # rdfs:range para GDP

# Measure: Happiness Score
measure_happiness = BASE["measure/happiness"]
g.add((measure_happiness, RDF.type, QB.MeasureProperty))
g.add((measure_happiness, RDFS.label, Literal("Happiness Score", lang="en")))
g.add((measure_happiness, SKOS.prefLabel, Literal("Happiness Score", lang="en")))
g.add((measure_happiness, RDFS.subPropertyOf, SDMX_MEASURE.obsValue))

# Attach components to DSD
g.add((structure, QB.component, BASE["cs/country"]))
g.add((BASE["cs/country"], QB.dimension, dim_country))

g.add((structure, QB.component, BASE["cs/gdp"]))
g.add((BASE["cs/gdp"], QB.dimension, dim_gdp))

g.add((structure, QB.component, BASE["cs/happiness"]))
g.add((BASE["cs/happiness"], QB.measure, measure_happiness))

# Dataset
dataset = BASE["dataset"]
g.add((dataset, RDF.type, QB.DataSet))
g.add((dataset, RDFS.label, Literal("Countries Data Cube", lang="en")))
g.add((dataset, QB.structure, structure))

# Extract data from fact table
cur = conn.cursor()
cur.execute("""
    SELECT country_code, gdp, happiness_score
    FROM fact_countries
    WHERE gdp IS NOT NULL AND happiness_score IS NOT NULL
""")

for i, row in enumerate(cur.fetchall()):
    country, gdp, happiness = row
    obs_uri = BASE[f"obs/{country}_{i}"]  
    g.add((obs_uri, RDF.type, QB.Observation))
    g.add((obs_uri, QB.dataSet, dataset))
    g.add((obs_uri, dim_country, Literal(country)))
    g.add((obs_uri, dim_gdp, Literal(gdp, datatype=XSD.decimal)))
    g.add((obs_uri, measure_happiness, Literal(happiness, datatype=XSD.float)))

# Create a slice: countries with GDP > 5
slice_uri = BASE["slice/gdp_over_5"]
g.add((slice_uri, RDF.type, QB.Slice))
g.add((slice_uri, QB.sliceStructure, BASE["sliceStructure/gdp"]))
g.add((slice_uri, RDFS.label, Literal("Countries with GDP > 5", lang="en")))

# Define slice structure and link it to the dimensions
g.add((BASE["sliceStructure/gdp"], RDF.type, QB.SliceKey))
g.add((BASE["sliceStructure/gdp"], QB.componentProperty, dim_gdp))

# Add observations to the slice (GDP > 5)
cur.execute("""
    SELECT country_code, gdp, happiness_score
    FROM fact_countries
    WHERE gdp > 5 AND happiness_score IS NOT NULL
""")

for i, row in enumerate(cur.fetchall()):
    country, gdp, happiness = row
    obs_uri = BASE[f"obs/slice_gdp_{country}_{i}"]
    g.add((slice_uri, QB.observation, obs_uri))

# Serialize the graph to a TTL file
g.serialize("countries_cube.ttl", format="turtle")
print("Data cube saved to countries_cube.ttl")
