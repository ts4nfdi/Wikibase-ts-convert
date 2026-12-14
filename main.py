import shutil
import sys
from importlib import import_module
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PIPELINES_DIR = BASE_DIR / "pipelines"


def discover_pipelines():
    pipelines = {}

    for directory in PIPELINES_DIR.iterdir():
        file = directory / f"{directory.name}_pipeline.py"

        if file.is_file():
            module = import_module(f"pipelines.{directory.name}.{file.stem}")
            pipelines[directory.name.casefold()] = module.main

    return pipelines


def remove_resources():
    for directory in PIPELINES_DIR.iterdir():
        resources = directory / "resources"
        if resources.is_dir():
            shutil.rmtree(resources)


def main(args):
    selected = [arg.strip().casefold() for arg in args[1:]]

    if selected == ["remove"]:
        remove_resources()
        return

    pipelines = discover_pipelines()
    if not selected or selected == ["all"]:
        selected = sorted(pipelines)

    for name in dict.fromkeys(selected):
        if name not in pipelines:
            print(f"Unknown ontology: {name}")
            continue

        print("\n" + "=" * 60)
        print(f"{name.upper()} PIPELINE")
        print("=" * 60)
        pipelines[name]()


if __name__ == "__main__":
    main(sys.argv)
