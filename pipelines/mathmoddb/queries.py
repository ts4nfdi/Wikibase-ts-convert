# =============================================================================
# SPARQL QUERIES
# =============================================================================
# This query pulls all individuals in the mathmoddb scope.
# This query is used to define each individual and add their label and description.
INDIVIDUALS_QUERY = """
SELECT DISTINCT
  ?item
  ?itemId
  ?itemLabel
  ?itemDescription
WHERE {
  ?item wdt:P1495 wd:Q6534265 .

  BIND(
    REPLACE(STR(?item), "^.*/", "")
    AS ?itemId
  )

  SERVICE wikibase:label {
    bd:serviceParam wikibase:language "en" .
  }
}
"""

# This query pulls all wikibase properties used by individuals in the mathmoddb scope.
# This query is used to define each property.
PROPERTIES_QUERY = """
SELECT DISTINCT
  ?property
  ?propertyId
  ?propertyLabel
  ?propertyDescription
WHERE {
  ?item wdt:P1495 wd:Q6534265 .
  ?item ?directProperty ?value .

  ?property wikibase:directClaim ?directProperty .

  BIND(
    REPLACE(STR(?property), "^.*/", "")
    AS ?propertyId
  )

  SERVICE wikibase:label {
    bd:serviceParam wikibase:language "en" .
  }
}
"""

# This query pulls all properties used as qualifier properties by statements that are targeted by individuals in the
# mathmoddb scope. This query is used to define the qualifier properties.
QUALIFIER_PROPERTIES_QUERY = """
SELECT DISTINCT
    ?property
    ?propertyId
    ?propertyLabel
    ?propertyDescription
WHERE {
    ?individual wdt:P1495 wd:Q6534265 .

    ?baseProperty wikibase:claim ?statementProperty .
    ?individual ?statementProperty ?statement .

    ?property wikibase:qualifier ?qualifierProperty .
    ?statement ?qualifierProperty ?qualifierValue .

    BIND(
    REPLACE(STR(?property), "^.*/", "")
    AS ?propertyId
    )

    SERVICE wikibase:label {
        bd:serviceParam wikibase:language "en" .
    }
}
"""

# This query pulls all classes the mathmoddb scope consists of .
# This query is used to define the classes and their label and description.
CLASSES_QUERY = """
SELECT DISTINCT
  ?class
  ?classLabel
  ?classDescription
WHERE {
  wd:Q6534265 wdt:P265 ?class .

  SERVICE wikibase:label {
    bd:serviceParam wikibase:language "en" .
  }
}
"""

# This query pulls one row per statement with a qualifier for each individual.
QUALIFIER_QUERY = """
SELECT DISTINCT
    ?individual
    ?property
    ?statementValue
    ?qualifierProperty
    ?qualifierValue
WHERE {
    ?individual wdt:P1495 wd:Q6534265 .

    ?property wikibase:claim ?statementProperty ;
              wikibase:statementProperty ?statementValueProperty .

    ?individual ?statementProperty ?statement .

    ?statement ?statementValueProperty ?statementValue .

    ?qualifierProperty wikibase:qualifier ?qualifierPredicate .

    # The statement must contain a qualifier property and its value.
    ?statement ?qualifierPredicate ?qualifierValue .
}
"""

# This query pulls one row per property on an individual.
# This query is used to add all properties to the individuals
INDIVIDUAL_PROPERTY_VALUE_QUERY = """
SELECT DISTINCT
  ?item
  ?property
  ?value
WHERE {
  ?item wdt:P1495 wd:Q6534265 .
  ?item ?directProperty ?value .

  ?property wikibase:directClaim ?directProperty .
}
"""
