# sparql queries

QUERY = """
SELECT ?item
  (MAX(IF(LANG(?Benennung) = "de", STR(?Benennung), "")) AS ?Benennung_de)
  (MAX(IF(LANG(?Benennung) = "en", STR(?Benennung), "")) AS ?Benennung_en)
  (MAX(IF(LANG(?Definition) = "de", STR(?Definition), "")) AS ?Definition_de)
  (MAX(IF(LANG(?Definition) = "en", STR(?Definition), "")) AS ?Definition_en)
  (MAX(IF(LANG(?Nutzung) = "de", STR(?Nutzung), "")) AS ?Nutzung_de)
  (MAX(IF(LANG(?Nutzung) = "en", STR(?Nutzung), "")) AS ?Nutzung_en)
  (MAX(IF(LANG(?Nutzung) = "de", STR(?DatasetRange), "")) AS ?DatasetRange_de)

WHERE {
  ?item wdt:P124 wd:Q2230289;
        p:P124 ?statement.

  ?statement ps:P124 wd:Q2230289.

  OPTIONAL { ?statement pq:P34 ?Benennung. }
  OPTIONAL { ?statement pq:P423 ?Definition. }
  OPTIONAL { ?statement pq:P598 ?Nutzung. }
  OPTIONAL { ?statement pq:P1558 ?DatasetRange. }
}
GROUP BY ?item
ORDER BY ?Benennung_de
"""

PROPERTIES_QUERY = """
SELECT
    ?property
    ?propertyId
    ?propertyLabel_de
    ?propertyLabel_en
    ?propertyDescription_de
    ?propertyDescription_en
WHERE {
    VALUES ?property {
        wd:P34
        wd:P423
        wd:P598
        wd:P1558
    }

    BIND(REPLACE(STR(?property), "^.*/", "") AS ?propertyId)

    OPTIONAL {
        ?property rdfs:label ?propertyLabel_de.
        FILTER(LANG(?propertyLabel_de) = "de")
    }

    OPTIONAL {
        ?property rdfs:label ?propertyLabel_en.
        FILTER(LANG(?propertyLabel_en) = "en")
    }

    OPTIONAL {
        ?property schema:description ?propertyDescription_de.
        FILTER(LANG(?propertyDescription_de) = "de")
    }

    OPTIONAL {
        ?property schema:description ?propertyDescription_en.
        FILTER(LANG(?propertyDescription_en) = "en")
    }
}
ORDER BY ?propertyId
"""

METADATA_QUERY = """
SELECT ?field ?value ?valueLabel
WHERE {
    wd:Q2230289 p:P899 ?statement.

    ?statement ps:P899 wd:P267.
    ?statement ?qualifier ?value.

    VALUES (?qualifier ?field) {
        (pq:P180 "license")
        (pq:P724 "digest")
        (pq:P18 "language")
        (pq:P206 "publisher")
        (pq:P722 "website")
        (pq:P845 "creator")
        (pq:P34 "naming")
    }

    SERVICE wikibase:label {
        bd:serviceParam wikibase:language "en,de".
    }
}
ORDER BY ?field
"""