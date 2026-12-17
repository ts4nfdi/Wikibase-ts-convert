import requests
from pathlib import Path
from rdflib import Graph, URIRef, Literal, Namespace
from rdflib.namespace import OWL, RDF, RDFS, DCTERMS, SDO, SKOS, FOAF

from pipelines.common.ontology import export_ontology
from pipelines.common.sparql import SparqlClient
from . import queries

BASE_DIR = Path(__file__).resolve().parent
OUT_DIR = BASE_DIR / "out"


# sparql endpoint
ENDPOINT = "https://climatepolicyradar.wikibase.cloud/query/sparql"
client = SparqlClient(endpoint=ENDPOINT)

# namespaces
CPR = Namespace("https://climatepolicyradar.wikibase.cloud/entity/")
ONTOLOGY_URI = URIRef("https://climatepolicyradar.wikibase.cloud/wiki/")


def add_classes_to_graph(classes, graph):
    for entry in classes:
        entity_uri = URIRef(entry["entity"]["value"])

        graph.add((entity_uri, RDF.type, OWL.Class))

        if entry["entityLabel"]["value"] != "":
            for label in entry["entityLabel"]["value"].split("|SEP|"):
                graph.add((entity_uri, RDFS.label, Literal(label, lang="en")))
        if entry["entityDescription"]["value"] != "":
            for description in entry["entityDescription"]["value"].split("|SEP|"):
                graph.add((entity_uri, SDO.description, Literal(description, lang="en")))
        if entry["entityAltLabel"]["value"] != "":
            for alt_label in entry["entityAltLabel"]["value"].split("|SEP|"):
                graph.add((entity_uri, SKOS.altLabel, Literal(alt_label, lang="en")))
    print(f"added {len(classes)} classes to graph")


def add_properties_to_graph(properties, graph):
    for entry in properties:

        if entry["property"]["value"] == str(CPR.P1) or entry["property"]["value"] == str(CPR.P2):
            continue

        property_uri = URIRef(entry["property"]["value"])

        graph.add((property_uri, RDF.type, OWL.AnnotationProperty))

        if entry["propertyLabel"]["value"] != "":
            for label in entry["propertyLabel"]["value"].split("|SEP|"):
                graph.add((property_uri, RDFS.label, Literal(label, lang="en")))
        if entry["propertyDescription"]["value"] != "":
            for description in entry["propertyDescription"]["value"].split("|SEP|"):
                graph.add((property_uri, SDO.description, Literal(description, lang="en")))
        if entry["propertyAltLabel"]["value"] != "":
            for alt_label in entry["propertyAltLabel"]["value"].split("|SEP|"):
                graph.add((property_uri, SKOS.altLabel, Literal(alt_label, lang="en")))
    print(f"added {len(properties) -2} properties to graph")


def create_same_as_map(same_as_classes):
    same_as_map = {}
    for entry in same_as_classes:
        entity_uri = URIRef(entry["entity"]["value"])
        replacement_uri = URIRef(entry["replacement"]["value"])
        same_as_map[entity_uri] = replacement_uri
    return same_as_map


def add_triples_to_graph(triples, graph, same_as_map):
    for entry in triples:
        subject = URIRef(entry["entity"]["value"])

        predicate = URIRef(entry["property"]["value"])

        if entry["value"]["type"] == "uri":
            obj = URIRef(entry["value"]["value"])
            if obj in same_as_map:
                obj = same_as_map[obj]
        else:
            obj = Literal(entry["value"]["value"], lang="en")

        # P1 is hasSubclass -> for subClassOf subject and object need to be switched
        if predicate == CPR.P1:
            graph.add((obj, RDFS.subClassOf, subject))
        # P2 is subClassOf -> only add if subject is no root class
        elif predicate == CPR.P2:
            if subject not in {CPR[root] for root in queries.ROOT_CLASSES}:
                graph.add((subject, RDFS.subClassOf, obj))
        else:
            graph.add((subject, predicate, obj))

    print(f"added {len(triples)} triples to graph")


def add_ontology_metadata(graph):
    graph.add((ONTOLOGY_URI, RDF.type, OWL.Ontology))

    # title
    graph.add((ONTOLOGY_URI, DCTERMS.title, Literal("Climate Policy Radar - concept store", lang="en")))

    # label
    graph.add((ONTOLOGY_URI, RDFS.label, Literal("Climate Policy Radar - concept store", lang="en")))

    # description
    graph.add((ONTOLOGY_URI, DCTERMS.description, Literal("The concept store is an internal tool used to "
                                                          "structure and manage key concepts in climate policy. It "
                                                          "helps power automated concept detection in our datasets. ",
                                                          lang="en")))

    # homepage
    graph.add((ONTOLOGY_URI, FOAF.homepage, Literal("https://www.climatepolicyradar.org/",
                                                    lang="en")))

    # license
    graph.add((ONTOLOGY_URI, DCTERMS.license, URIRef("https://creativecommons.org/licenses/by/4.0/")))

    print("added ontology metadata to graph")

def main():
    graph = Graph()

    graph.bind("cpr", CPR)

    add_ontology_metadata(graph)

    classes = client.query(queries.CLASSES_QUERY)
    add_classes_to_graph(classes, graph)

    properties = client.query(queries.PROPERTIES_QUERY)
    add_properties_to_graph(properties, graph)

    same_as_classes = client.query(queries.SAME_AS_QUERY)
    same_as_map = create_same_as_map(same_as_classes)

    triples = client.query(queries.TRIPLES_QUERY)
    add_triples_to_graph(triples, graph, same_as_map)

    export_ontology(graph, OUT_DIR / "cpr.owl")


if __name__ == "__main__":
    main()
