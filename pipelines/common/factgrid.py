import json
import re

from .sparql import SparqlClient


class FactGridClient(SparqlClient):
    def __init__(self):
        super().__init__("https://database.factgrid.de/sparql/")

    def get_orcid(self, item_url: str) -> str | None:
        value = item_url.strip()
        if not value:
            return None

        item_id = value.rstrip("/").rsplit("/", 1)[-1].removeprefix("Item:")
        if re.fullmatch(r"Q[1-9][0-9]*", item_id):
            selector = f"VALUES ?person {{ wd:{item_id} }}"
        else:
            name = json.dumps(value, ensure_ascii=False)
            selector = f"""
                VALUES ?name {{ {name}@de {name}@en }}
                ?person rdfs:label ?name .
            """

        # Keep namesakes without an ORCID so they still count as ambiguous.
        results = self.query(f"""
            SELECT DISTINCT ?person ?orcid
            WHERE {{
                {selector}
                OPTIONAL {{ ?person wdt:P408 ?orcid . }}
            }}
            LIMIT 2
        """)
        if len(results) != 1:
            return None
        orcid = results[0].get("orcid", {}).get("value")
        if not orcid:
            return None
        return f"https://orcid.org/{orcid.removeprefix('https://orcid.org/')}"
