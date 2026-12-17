import subprocess
from pathlib import Path
from rdflib import Graph

FORMATTER = (
    Path(__file__).resolve().parent.parent
    / "resources"
    / "ontology-formatter.jar"
)


def apply_formatter(filepath: Path):
    subprocess.run(
        ["java", "-jar", str(FORMATTER), str(filepath), str(filepath)],
        check=True,
    )


def export_ontology(
    graph: Graph,
    filepath: Path,
    rdf_format: str = "pretty-xml",
    format_owl: bool = True,
):
    filepath.parent.mkdir(parents=True, exist_ok=True)

    graph.serialize(destination=filepath, format=rdf_format)

    if format_owl:
        apply_formatter(filepath)

    print(f"Exported ontology to {filepath}")