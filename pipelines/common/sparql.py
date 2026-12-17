import requests


class SparqlClient:
    def __init__(self, endpoint: str):
        self.endpoint = endpoint

    def query(self, query: str) -> list[dict]:
        response = requests.get(
            self.endpoint,
            params={"query": query},
            headers={"Accept": "application/sparql-results+json"},
            timeout=90,
        )

        response.raise_for_status()

        return response.json()["results"]["bindings"]