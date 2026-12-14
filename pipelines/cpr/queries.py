# root classes
ROOT_CLASSES = [
    "Q32", "Q47", "Q218", "Q557", "Q567", "Q638", "Q672",
    "Q709", "Q975", "Q1171", "Q1343", "Q1367", "Q1651", "Q1829"
]

ROOT_VALUES = " ".join(f"wd:{root}" for root in ROOT_CLASSES)

# prefixes for queries
PREFIXES = """
PREFIX wd: <https://climatepolicyradar.wikibase.cloud/entity/>
PREFIX wdt: <https://climatepolicyradar.wikibase.cloud/prop/direct/>
"""

# queries
# all queries are restricted to entities that are descendants of root classes, regardless of hierarchy depth.

# labels, descriptions and altLabels get returned in one string each where multiple values are separated through |SEP|.
# If no value exists it still returns an empty string.
CLASSES_QUERY = f"""
{PREFIXES}
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX schema: <http://schema.org/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?entity
       (GROUP_CONCAT(DISTINCT ?label; separator="|SEP|") AS ?entityLabel)
       (GROUP_CONCAT(DISTINCT ?description; separator="|SEP|") AS ?entityDescription)
       (GROUP_CONCAT(DISTINCT ?altLabel; separator="|SEP|") AS ?entityAltLabel)
WHERE {{
  {{
    SELECT DISTINCT ?entity
    WHERE {{
      VALUES ?root {{ {ROOT_VALUES} }}
      ?entity wdt:P2* ?root .
    }}
  }}

  OPTIONAL {{
    ?entity rdfs:label ?label .
    FILTER(LANG(?label) = "en")
  }}

  OPTIONAL {{
    ?entity schema:description ?description .
    FILTER(LANG(?description) = "en")
  }}

  OPTIONAL {{
    ?entity skos:altLabel ?altLabel .
    FILTER(LANG(?altLabel) = "en")
  }}
}}
GROUP BY ?entity
"""

PROPERTIES_QUERY = f"""
{PREFIXES}
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX schema: <http://schema.org/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?property
       (GROUP_CONCAT(DISTINCT ?label; separator="|SEP|") AS ?propertyLabel)
       (GROUP_CONCAT(DISTINCT ?description; separator="|SEP|") AS ?propertyDescription)
       (GROUP_CONCAT(DISTINCT ?altLabel; separator="|SEP|") AS ?propertyAltLabel)
WHERE {{
  {{
    SELECT DISTINCT ?property
    WHERE {{
      VALUES ?root {{ {ROOT_VALUES} }}
      ?entity wdt:P2* ?root .
      ?entity ?directProperty ?value .
      ?property wikibase:directClaim ?directProperty .
    }}
  }}

  OPTIONAL {{
    ?property rdfs:label ?label .
    FILTER(LANG(?label) = "en")
  }}

  OPTIONAL {{
    ?property schema:description ?description .
    FILTER(LANG(?description) = "en")
  }}

  OPTIONAL {{
    ?property skos:altLabel ?altLabel .
    FILTER(LANG(?altLabel) = "en")
  }}
}}
GROUP BY ?property
"""

TRIPLES_QUERY = f"""
{PREFIXES}
SELECT DISTINCT ?entity ?property ?value
WHERE {{
  VALUES ?root {{ {ROOT_VALUES} }}

  ?entity wdt:P2* ?root .

  ?entity ?directProperty ?value .

  ?property wikibase:directClaim ?directProperty .

  FILTER(
    ?property != wd:P2 ||
    EXISTS {{
      ?value wdt:P2* ?root .
    }}
  )
}}
"""

SAME_AS_QUERY = f"""
{PREFIXES}
SELECT ?entity ?replacement
WHERE {{
  VALUES ?root {{ {ROOT_VALUES} }}

  ?entity owl:sameAs ?replacement .

  ?replacement wdt:P2* ?root
}}
"""
