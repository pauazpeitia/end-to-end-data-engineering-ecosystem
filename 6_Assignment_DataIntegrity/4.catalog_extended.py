#!/usr/bin/env python3

from rdflib import Graph, BNode, Literal, Namespace, URIRef
from rdflib.namespace import RDF, XSD, DCAT, DCTERMS, FOAF, RDFS, PROV
import logging, sys

from io import TextIOWrapper
from hashlib import sha256


NDBI = Namespace("https://ksi.mff.cuni.cz/~koupil/232-NDBI046/resources")
EUROVOC = Namespace("http://eurovoc.europa.eu/")
EUA = Namespace("http://publications.europa.eu/resource/authority/")
VCARD = Namespace("https://www.w3.org/TR/vcard-rdf/")
SPDX = Namespace('http://spdx.org/rdf/terms#')

def create_catalog_description(csv_path: str, ttl_path: str) -> Graph:
    result = Graph()
    result.bind("ndbi", NDBI)
    result.bind("rdf", RDF)
    result.bind("xsd", XSD)

    result.bind("spdx", SPDX)    #Integrity
    
    create_catalog(result)
    create_publisher(result)
    create_dataset(result)
    create_creator(result)
    create_distributions(result, csv_path, ttl_path)
    create_business_metadata(result)
    
    return result

def create_catalog(collector: Graph) -> None:
    catalog = NDBI.Catalog
    collector.add((catalog, RDF.type, DCAT.Catalog))
    collector.add((catalog, DCAT.dataset, NDBI.CountriesDataset))       #Dataset

    # Provenance metadata
    collector.add((catalog, DCTERMS.publisher, NDBI.Publisher))

    # Domain metadata
    collector.add((catalog, DCTERMS.title, Literal("Pau Azpeitia Data Catalog for NDBI046", lang="en")))

def create_publisher(collector: Graph) -> None:
    publisher = NDBI.Publisher
    collector.add((publisher, RDF.type, FOAF.Organization))
    collector.add((publisher, RDFS.label, Literal("Faculty of Mathematics and Physics, Charles University in Prague", lang="en")))
    collector.add((publisher, RDFS.label, Literal("Matematicko-fyzikální fakulta, Karlova univerzita", lang="cs")))
    collector.add((publisher, FOAF.homepage, Literal("https://www.mff.cuni.cz/", datatype=XSD.anyURI)))


def create_dataset(collector: Graph) -> None:
    countries_dataset = NDBI.CountriesDataset
    collector.add((countries_dataset, RDF.type, DCAT.Dataset))
    collector.add((countries_dataset, DCAT.distribution, NDBI.CountriesDB))
    collector.add((countries_dataset, DCAT.distribution, NDBI.CountriesTTL))

    # Provenance metadata
    collector.add((countries_dataset, DCTERMS.publisher, NDBI.PauAzpeitia))
    collector.add((countries_dataset, DCTERMS.creator, NDBI.PauAzpeitia))
    collector.add((countries_dataset, PROV.wasGeneratedBy, URIRef("https://gitlab.mff.cuni.cz/azpeitip/ndbi046/-/blob/master/3_Assignment_DataCube/cube_structure.py")))
    collector.add((countries_dataset, DCTERMS.issued, Literal("2025-04-16T12:16:00", datatype=XSD.dateTime)))
    collector.add((countries_dataset, DCTERMS.modified, Literal("2025-04-16T10:18:00", datatype=XSD.dateTime)))

    
    contact_point = BNode()
    collector.add((countries_dataset, DCAT.contactPoint, contact_point))
    collector.add((contact_point, RDF.type, VCARD.Organization))
    collector.add((contact_point, VCARD.fn, Literal("Student", lang="en")))
    collector.add((contact_point, VCARD.hasEmail, URIRef("mailto:pau.apa.azpeitia@gmail.com")))

    # Domain metadata
    collector.add((countries_dataset, DCTERMS.title, Literal("Information on GDP, happiness rate, unemployment rate, education expenditure, and immigration rate of the most relevant countries in the world.", lang="en")))
    collector.add((countries_dataset, DCTERMS.title, Literal("PInformace o HDP, míře štěstí, míře nezaměstnanosti a míře imigrace nejvýznamnějších zemí světa.", lang="cs")))
    collector.add((countries_dataset, DCAT.keyword, Literal("gdp", lang="en")))
    collector.add((countries_dataset, DCAT.keyword, Literal("code", lang="en")))
    collector.add((countries_dataset, DCAT.keyword, Literal("happines", lang="en")))
    collector.add((countries_dataset, DCAT.keyword, Literal("unemployment", lang="en")))
    collector.add((countries_dataset, DCAT.keyword, Literal("immigration", lang="en")))
    collector.add((countries_dataset, DCAT.keyword, Literal("education", lang="en")))
    collector.add((countries_dataset, DCAT.theme, EUROVOC["5259"]))
    collector.add((countries_dataset, DCAT.theme, EUROVOC["2831"]))
    collector.add((countries_dataset, DCAT.theme, EUROVOC["5974"]))
    collector.add((countries_dataset, DCAT.theme, EUROVOC["3216"]))
    collector.add((countries_dataset, DCAT.theme, EUROVOC["2811"]))
    collector.add((countries_dataset, DCTERMS.spatial, EUA["territory/WLD"])) 


    periodOfTime = BNode()
    collector.add((countries_dataset, DCTERMS.temporal, periodOfTime))
    collector.add((periodOfTime, RDF.type, DCTERMS.PeriodOfTime))
    collector.add((periodOfTime, DCAT.startDate, Literal("2025-04-13", datatype=XSD.date)))
    collector.add((periodOfTime, DCAT.endDate, Literal("2025-04-16", datatype=XSD.date)))


def create_creator(collector: Graph) -> None:
    creator = NDBI.PauAzpeitia
    collector.add((creator, RDF.type, FOAF.Person))
    collector.add((creator, FOAF.givenName, Literal("Pau Azpeitia", lang="es")))
    collector.add((creator, FOAF.mbox, URIRef("mailto:mailto:pau.apa.azpeitia@gmail.com")))
    collector.add((creator, FOAF.homepage, Literal("https://github.com/pauazpeitia", datatype=XSD.anyURI)))


def create_distributions(collector: Graph, csv_dist: str, ttl_dist:str) -> None:
    db_distribution = NDBI.CountriesDB
    collector.add((db_distribution, RDF.type, DCAT.Distribution))

    # Technical metadata
    collector.add((db_distribution, DCAT.accessURL, URIRef("postgresql://webik.ms.mff.cuni.cz:5432")))
    collector.add((db_distribution, DCTERMS.format, Literal("PostgreSQL")))
    collector.add((db_distribution, DCTERMS.description, Literal("Access via PostgreSQL database. Connection details available in credentials.txt", lang="en")))
    collector.add((db_distribution, DCAT.mediaType, URIRef("https://www.iana.org/assignments/media-types/application/sql")))

    # Domain metadata
    collector.add((db_distribution, DCTERMS.title, Literal("Database Distribution of 'Socio-economic indicators (GDP, happiness, unemployment, immigration, education expenditure) for major countries worldwide.", lang="en")))
    collector.add((db_distribution, DCTERMS.title, Literal("Socioekonomické ukazatele (HDP, štěstí, nezaměstnanost, imigrace, výdaje na vzdělávání) hlavních zemí světa.", lang="cs")))

    # Checksum
    with open(csv_dist, "rb") as file:
        db_checksum = sha256(file.read()).hexdigest()

        db_checksum_node = BNode()        
        collector.add((db_distribution, SPDX.checksum, db_checksum_node))
        collector.add((db_checksum_node, RDF.type, SPDX.Checksum))
        collector.add((db_checksum_node, SPDX.algorithm, SPDX.checksumAlgorithm_sha256))
        collector.add((db_checksum_node, SPDX.checksumValue, Literal(db_checksum, datatype=XSD.hexBinary)))

    ttl_distribution = NDBI.CountriesTTL
    collector.add((ttl_distribution, RDF.type, DCAT.Distribution))

    # Technical metadata
    collector.add((ttl_distribution, DCAT.accessURL, URIRef("https://gitlab.mff.cuni.cz/azpeitip/ndbi046/-/blob/master/3_Assignment_DataCube/countries_cube.ttl")))
    collector.add((ttl_distribution, DCAT.downloadURL, URIRef("https://gitlab.mff.cuni.cz/azpeitip/ndbi046/-/blob/master/3_Assignment_DataCube/countries_cube.ttl")))
    collector.add((ttl_distribution, DCAT.mediaType, URIRef("https://www.iana.org/assignments/media-types/text/turtle")))
    collector.add((ttl_distribution, DCAT.byteSize, Literal("228439", datatype=XSD.nonNegativeInteger)))

    # Domain metadata
    collector.add((ttl_distribution, DCTERMS.title, Literal("Database Distribution of 'Socio-economic indicators (GDP, happiness, unemployment, immigration, education expenditure) for major countries worldwide.", lang="en")))
    collector.add((ttl_distribution, DCTERMS.title, Literal("Socioekonomické ukazatele (HDP, štěstí, nezaměstnanost, imigrace, výdaje na vzdělávání) hlavních zemí světa.", lang="cs")))

    # Checksum
    with open(ttl_dist, "rb") as file:
        ttl_checksum = sha256(file.read()).hexdigest()

        ttl_checksum_node = BNode()        
        collector.add((ttl_distribution, SPDX.checksum, ttl_checksum_node))
        collector.add((ttl_checksum_node, RDF.type, SPDX.Checksum))
        collector.add((ttl_checksum_node, SPDX.algorithm, SPDX.checksumAlgorithm_sha256))
        collector.add((ttl_checksum_node, SPDX.checksumValue, Literal(ttl_checksum, datatype=XSD.hexBinary)))

def create_business_metadata(collector: Graph) -> None:
    dataset = NDBI.CountriesDataset
    collector.add((dataset, DCTERMS.accrualPeriodicity, EUA["distribution/frequency/annual"]))  
    collector.add((dataset, DCTERMS.accessRights, Literal("Public")))
    collector.add((dataset, DCTERMS.license, URIRef("https://creativecommons.org/licenses/by/4.0/")))

if __name__ == "__main__":
    if len(sys.argv) != 4:
        logging.error("Usage: python script.py <csv_distribution> <ttl_distribution> <output_file_path>")
        sys.exit(1)
    
    data_catalog = create_catalog_description(sys.argv[1], sys.argv[2])
    data_catalog.serialize(format="turtle", destination=sys.argv[3])