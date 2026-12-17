from rdflib import Graph, URIRef, Literal, RDF, RDFS, SDO, OWL, DCTERMS
from pathlib import Path
from rdflib.namespace import Namespace

from pipelines.common.factgrid import FactGridClient
from pipelines.common.ontology import export_ontology
from . import queries

BASE_DIR = Path(__file__).resolve().parent
OUT_DIR = BASE_DIR / "out"

# Namespaces
OMW = Namespace("https://database.factgrid.de/entity/")
ONTOLOGY_URI = URIRef("https://database.factgrid.de/wiki/Item:Q2230289")

# client for queries
client = FactGridClient()

def apply_uri_or_literal(qualifier: dict, lang):
    return URIRef(qualifier["value"]) if qualifier["type"] == "uri" else Literal(qualifier["value"], lang=lang)


def add_metadata_to_graph(g: Graph, metadata: dict):
    g.add((ONTOLOGY_URI, RDF.type, OWL.Ontology))

    metadata_properties = {
        "creator": DCTERMS.creator,
        "digest": DCTERMS.abstract,
        "language": DCTERMS.language,
        "license": DCTERMS.license,
        "naming": DCTERMS.title,
        "publisher": DCTERMS.publisher,
        "website": SDO.url
    }

    for entry in metadata:
        if entry["value"]["type"] == "uri":
            if "xml:lang" in entry["valueLabel"]:
                value = Literal(entry["valueLabel"]["value"], lang=entry["valueLabel"]["xml:lang"])
            else: value = Literal(entry["valueLabel"]["value"])
        else:
            if "xml:lang" in entry["value"]:
                value = Literal(entry["value"]["value"], lang=entry["value"]["xml:lang"])
            else: value = Literal(entry["value"]["value"])

        if entry["field"]["value"] == "creator":
            orcid_url = client.get_orcid(entry["value"]["value"])
            if orcid_url:
                value = Literal(f"{value}; {orcid_url}")

        g.add((ONTOLOGY_URI, metadata_properties[entry["field"]["value"]], value))


def add_properties_to_graph(g: Graph, properties: list[dict]):
    property_uris = {}

    qualifiers = {
        "propertyLabel_de": {"lang": "de", "property": RDFS.label},
        "propertyLabel_en": {"lang": "en", "property": RDFS.label},
        "propertyDescription_de": {"lang": "de", "property": SDO.description},
        "propertyDescription_en": {"lang": "en", "property": SDO.description}
    }

    for entry in properties:
        property_uri = URIRef(entry["property"]["value"])
        property_uris[entry["propertyId"]["value"]] = property_uri

        g.add((property_uri, RDF.type, OWL.AnnotationProperty))

        for qualifier, qualifier_stats in qualifiers.items():
            if qualifier in entry:
                g.add((property_uri, qualifier_stats["property"], apply_uri_or_literal(entry[qualifier], qualifier_stats["lang"])))

    print(f"added {len(properties)} properties to graph")

    return property_uris


def add_items_to_graph(g: Graph, items: list[dict], properties: dict):
    qualifiers = {
        "Bennenung_de": {"lang": "de", "property": "P34"},
        "Bennenung_en": {"lang": "en", "property": "P34"},
        "Definition_de": {"lang": "de", "property": "P423"},
        "Definition_en": {"lang": "en", "property": "P423"},
        "Nutzung_de": {"lang": "de", "property": "P598"},
        "Nutzung_en": {"lang": "en", "property": "P598"},
        "DatasetRange_de": {"lang": "de", "property": "P1558"},
    }

    for entry in items:
        if entry["item"]["type"] != "uri":
            raise ValueError("Expected URI for identifier of Item")

        item_uri = URIRef(entry["item"]["value"])

        g.add((item_uri, RDF.type, OWL.Class))

        for qualifier, qualifier_stats in qualifiers.items():
            if qualifier in entry:
                g.add((item_uri, properties[qualifier_stats["property"]], apply_uri_or_literal(entry[qualifier], qualifier_stats["lang"])))

    print(f"added {len(items)} items to graph")

    return


def main():
    g = Graph()

    g.bind("ostdata", OMW)

    properties = client.query(queries.PROPERTIES_QUERY)
    property_uris = add_properties_to_graph(g, properties)

    main_query_results = client.query(queries.QUERY)
    add_items_to_graph(g, main_query_results, property_uris)

    metadata = client.query(queries.METADATA_QUERY)
    add_metadata_to_graph(g, metadata)

    export_ontology(g, OUT_DIR / "OstData.owl")


if __name__ == "__main__":
    main()
