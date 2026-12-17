# SPARQL query
# NOTE: If you change the query, delete the caching file "resources/fetchresult.json" to get updated results !!!
QUERY_TEMPLATE = """
SELECT ?OhdAB_ID ?OhdAB_Schluessel ?OhdAB_SchluesselLabel ?Normansetzung
       ?Weiblich ?Maennlich
       ?OhdAB_01 ?OhdAB_01Label
       ?OhdAB_02 ?OhdAB_02Label
       ?OhdAB_03 ?OhdAB_03Label
       ?OhdAB_04 ?OhdAB_04Label
       ?OhdAB_05 ?OhdAB_05Label
       ?OhdAB_AB ?OhdAB_ABLabel
       ?AnforderungLabel
WHERE {
  SERVICE wikibase:label { bd:serviceParam wikibase:language "%LANG%". }

  ?OhdAB_Schluessel wdt:P2 wd:Q647777.
  OPTIONAL { ?OhdAB_Schluessel wdt:P904 ?OhdAB_ID. }

  OPTIONAL {
    ?OhdAB_Schluessel wdt:P914 ?Normansetzung.
    FILTER (LANG(?Normansetzung) = "%LANG%")
  }


  OPTIONAL {
    ?OhdAB_Schluessel wdt:P888 ?Weiblich.
    FILTER (LANG(?Weiblich) = "%LANG%")
  }

  OPTIONAL {
    ?OhdAB_Schluessel wdt:P889 ?Maennlich.
    FILTER (LANG(?Maennlich) = "%LANG%")
  }

  OPTIONAL {
    ?OhdAB_Schluessel wdt:P1007 ?OhdAB_01.
    ?OhdAB_01 wdt:P1007 ?OhdAB_02.
    ?OhdAB_02 wdt:P1007 ?OhdAB_03.
    ?OhdAB_03 wdt:P1007 ?OhdAB_04.
    ?OhdAB_04 wdt:P1007 ?OhdAB_05.
    ?OhdAB_05 wdt:P1007 ?OhdAB_AB.
  }

  OPTIONAL { ?OhdAB_Schluessel wdt:P911 ?Anforderung. }
}
ORDER BY (?OhdAB_ID)
"""
