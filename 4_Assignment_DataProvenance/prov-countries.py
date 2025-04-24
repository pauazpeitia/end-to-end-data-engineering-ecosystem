#!/usr/bin/env python3

from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import RDF, FOAF, XSD, PROV
import logging, sys

NS = Namespace("https://ksi.mff.cuni.cz/~koupil/232-NDBI046#")

def create_prov_data() -> Graph:
    """
    Generate provenance data graph.

    Returns:
        Graph: RDFLib graph containing provenance data.
    """
    result = Graph()

    # Bind namespaces to prefixes
    result.bind("", NS)
    result.bind("rdf", RDF)
    result.bind("xsd", XSD)
    
    create_entities(result)
    create_agents(result)
    create_activities(result)
    
    return result

def create_entities(collector: Graph) -> None:
    """
    Create entities in the provenance data graph.

    Args:
        collector (Graph): The RDFLib graph to add entities to.
    """
    #Paginas web de donde extraemos los datasets
    dataset_gdp = NS.DatasetGDP                         
    collector.add((dataset_gdp, RDF.type, PROV.Entity))
    collector.add((dataset_gdp, PROV.wasAttributedTo, NS.WorldBankGroup))
    collector.add((dataset_gdp, PROV.atLocation, Literal("https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.KD.ZG?downloadformat=excel", datatype=XSD.anyURI)))
    
    dataset_unemployment = NS.DatasetUnemployment                      
    collector.add((dataset_unemployment, RDF.type, PROV.Entity))
    collector.add((dataset_unemployment, PROV.wasAttributedTo, NS.WorldBankGroup))
    collector.add((dataset_unemployment, PROV.atLocation, Literal("https://api.worldbank.org/v2/en/indicator/SL.UEM.TOTL.NE.ZS?downloadformat=excel", datatype=XSD.anyURI)))

    dataset_education = NS.DatasetEducation                         
    collector.add((dataset_education, RDF.type, PROV.Entity))
    collector.add((dataset_education, PROV.wasAttributedTo, NS.WorldBankGroup))
    collector.add((dataset_education, PROV.atLocation, Literal("https://api.worldbank.org/v2/en/indicator/SE.XPD.TOTL.GB.ZS?downloadformat=excel", datatype=XSD.anyURI)))

    dataset_happines = NS.DatasetHappines                        
    collector.add((dataset_happines, RDF.type, PROV.Entity))
    collector.add((dataset_happines, PROV.wasAttributedTo, NS.Kaggle))
    collector.add((dataset_happines, PROV.atLocation, Literal("https://www.kaggle.com/datasets/anas123siddiqui/happiness-index-data/download?datasetVersionNumber=1", datatype=XSD.anyURI)))

    dataset_immigration = NS.WebPageImmigration
    collector.add((dataset_immigration, RDF.type, PROV.Entity))
    collector.add((dataset_immigration, PROV.wasAttributedTo, NS.Wikipedia))
    collector.add((dataset_immigration, PROV.atLocation, Literal("https://en.wikipedia.org/wiki/List_of_sovereign_states_by_immigrant_and_emigrant_population", datatype=XSD.anyURI)))

    #Transformar datasets
    dim_countries = NS.DimCountries
    collector.add((dim_countries, RDF.type, PROV.Entity))
    collector.add((dim_countries, PROV.wasGeneratedBy, NS.ApacheAirflowActivity))
    collector.add((dim_countries, PROV.hadPrimarySource, NS.DatasetGDP))
    collector.add((dim_countries, PROV.wasAttributedTo, NS.PauAzpeitia))

    fact_countries = NS.FactCountries
    collector.add((fact_countries, RDF.type, PROV.Entity))
    collector.add((fact_countries, PROV.wasGeneratedBy, NS.ApacheAirflowActivity))
    collector.add((fact_countries, PROV.wasInfluencedBy, NS.DatasetGDP))
    collector.add((fact_countries, PROV.wasInfluencedBy, NS.DatasetUnemployment))
    collector.add((fact_countries, PROV.wasInfluencedBy, NS.DatasetEducation))
    collector.add((fact_countries, PROV.wasInfluencedBy, NS.DatasetHappines))
    collector.add((fact_countries, PROV.wasInfluencedBy, NS.WebPageImmigration))
    collector.add((fact_countries, PROV.hadPrimarySource, NS.DatasetGDP))
    collector.add((fact_countries, PROV.wasAttributedTo, NS.PauAzpeitia))

    visualization_result = NS.VisualizationReport
    collector.add((visualization_result, RDF.type, PROV.Entity))
    collector.add((visualization_result, PROV.wasGeneratedBy, NS.VisualizationActivity))
    collector.add((visualization_result, PROV.wasAttributedTo, NS.PauAzpeitia))
    collector.add((visualization_result, PROV.hadPrimarySource, NS.FactCountries))
    collector.add((visualization_result, PROV.atLocation, Literal("https://github.com/pauazpeitia/proyecto-viz", datatype=XSD.anyURI)))

def create_agents(collector: Graph) -> None:
    """
    Create agents in the provenance data graph.

    Args:
        collector (Graph): The RDFLib graph to add agents to.
    """
    apache_airflow = NS.ApacheAirflow
    collector.add((apache_airflow, RDF.type, PROV.SoftwareAgent))
    collector.add((apache_airflow, RDF.type, PROV.Agent))
    collector.add((apache_airflow, PROV.actedOnBehalfOf, NS.PauAzpeitia))
    collector.add((apache_airflow, FOAF.name, Literal("Apache Airflow", lang="en")))

    data_cube = NS.DataCube
    collector.add((data_cube, RDF.type, PROV.SoftwareAgent))
    collector.add((data_cube, RDF.type, PROV.Agent))
    collector.add((data_cube, PROV.actedOnBehalfOf, NS.PauAzpeitia))
    collector.add((data_cube, FOAF.name, Literal("Data Cube", lang="en")))
    collector.add((data_cube, PROV.wasGeneratedBy, NS.DataCubeGeneration))
    
    author = NS.PauAzpeitia
    collector.add((author, RDF.type, PROV.Person))
    collector.add((author, RDF.type, PROV.Agent))
    collector.add((author, PROV.actedOnBehalfOf, NS.MFF_UK))
    collector.add((author, FOAF.givenName, Literal("Pau Azpeitia, B.Sc.", lang="es")))
    collector.add((author, FOAF.mbox, URIRef("mailto:pau.apa.azpeitia@gmail.com")))
    collector.add((author, FOAF.homepage, Literal("https://github.com/pauazpeitia", datatype=XSD.anyURI)))
    
    organization = NS.MFF_UK
    collector.add((organization, RDF.type, PROV.Organization))
    collector.add((organization, RDF.type, PROV.Agent))
    collector.add((organization, FOAF.name, Literal("Matematicko-fyzikální fakulta, Univerzita Karlova", lang="cs")))
    collector.add((organization, FOAF.schoolHomepage, Literal("https://www.mff.cuni.cz/", datatype=XSD.anyURI)))
    
    wikipedia = NS.Wikipedia
    collector.add((wikipedia, RDF.type, PROV.Organization))
    collector.add((wikipedia, RDF.type, PROV.Agent))
    collector.add((wikipedia, FOAF.name, Literal("Wikipedia, The Free Encyclopedia", lang="en")))
    collector.add((wikipedia, FOAF.homepage, Literal("https://en.wikipedia.org/wiki/Main_Page", datatype=XSD.anyURI)))

    wikipedia = NS.WorldBankGroup
    collector.add((wikipedia, RDF.type, PROV.Organization))
    collector.add((wikipedia, RDF.type, PROV.Agent))
    collector.add((wikipedia, FOAF.name, Literal("World Bank Group", lang="en")))
    collector.add((wikipedia, FOAF.homepage, Literal("https://www.worldbank.org/ext/en/home", datatype=XSD.anyURI)))

    wikipedia = NS.Kaggle
    collector.add((wikipedia, RDF.type, PROV.Organization))
    collector.add((wikipedia, RDF.type, PROV.Agent))
    collector.add((wikipedia, FOAF.name, Literal("Kaggle", lang="en")))
    collector.add((wikipedia, FOAF.homepage, Literal("https://www.kaggle.com/", datatype=XSD.anyURI)))
    

def create_activities(collector: Graph) -> None:
    """
    Create activities in the provenance data graph.

    Args:
        collector (Graph): The RDFLib graph to add activities to.
    """
    airflow_activity = NS.ApacheAirflowActivity
    collector.add((airflow_activity, RDF.type, PROV.Activity))
    collector.add((airflow_activity, PROV.startedAtTime, Literal("2024-03-25T12:00:00", datatype=XSD.dateTime)))
    collector.add((airflow_activity, PROV.endedAtTime, Literal("2024-03-25T12:01:00", datatype=XSD.dateTime)))
    collector.add((airflow_activity, PROV.qualifiedUsage, NS.DatasetGDP))
    collector.add((airflow_activity, PROV.qualifiedUsage, NS.DatasetUnemployment))
    collector.add((airflow_activity, PROV.qualifiedUsage, NS.DatasetEducation))
    collector.add((airflow_activity, PROV.qualifiedUsage, NS.DatasetHappines))
    collector.add((airflow_activity, PROV.qualifiedUsage, NS.WebPageImmigration))
    collector.add((airflow_activity, PROV.qualifiedAssociation, NS.ApacheAirflow))

    visualization_activity = NS.VisualizationActivity
    collector.add((visualization_activity, RDF.type, PROV.Activity))
    collector.add((visualization_activity, PROV.startedAtTime, Literal("2024-03-25T12:30:00", datatype=XSD.dateTime)))
    collector.add((visualization_activity, PROV.endedAtTime, Literal("2024-03-25T12:45:00", datatype=XSD.dateTime)))
    collector.add((visualization_activity, PROV.used, NS.FactCountries))
    collector.add((visualization_activity, PROV.used, NS.DimCountries))
    collector.add((visualization_activity, PROV.qualifiedCommunication, NS.ApacheAirflowActivity))
    collector.add((visualization_activity, PROV.wasAssociatedWith, NS.PauAzpeitia))

    datacube_activity = NS.DataCubeActivity
    collector.add((datacube_activity, RDF.type, PROV.Activity))
    collector.add((datacube_activity, PROV.startedAtTime, Literal("2024-03-25T12:30:00", datatype=XSD.dateTime)))
    collector.add((datacube_activity, PROV.endedAtTime, Literal("2024-03-25T12:45:00", datatype=XSD.dateTime)))
    collector.add((datacube_activity, PROV.used, NS.FactCountries))
    collector.add((datacube_activity, PROV.used, NS.DimCountries))
    collector.add((datacube_activity, PROV.qualifiedAssociation, NS.DataCubeGeneration))
    collector.add((datacube_activity, PROV.wasAssociatedWith, NS.PauAzpeitia))

    datacube_generation = NS.DataCubeGeneration
    collector.add((datacube_generation, RDF.type, PROV.Activity))
    collector.add((datacube_generation, RDF.type, PROV.Generation))  
    collector.add((datacube_generation, PROV.startedAtTime, Literal("2024-03-25T12:00:00", datatype=XSD.dateTime)))
    collector.add((datacube_generation, PROV.endedAtTime, Literal("2024-03-25T12:01:00", datatype=XSD.dateTime)))
    collector.add((datacube_generation, PROV.activity, NS.DataCubeActivity))  
    collector.add((datacube_generation, PROV.qualifiedGeneration, NS.DataCube))  
    collector.add((NS.DataCube, PROV.wasGeneratedBy, NS.DataCubeActivity))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        logging.error("Usage: python script.py <output_file_path>")
        sys.exit(1)
    
    prov_data = create_prov_data()
    prov_data.serialize(format="trig", destination=sys.argv[1])