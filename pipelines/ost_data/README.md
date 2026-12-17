# Pipeline for the Ost Data Vocabulary

## Overview

This script queries data for the [Ost Data Vocabulary](https://database.factgrid.de/wiki/Item:Q2230289) from FactGrid and
saves it in an OWL-file.

### Input

- Source: https://database.factgrid.de/sparql

### Output

The output of this pipeline will be generated in the `out` directory within this pipeline's directory.

- Filename: `OstData.owl`

## Setup

This pipeline should be executed from `main.py` in the `Wikibase-ts-convert` directory.

To execute only this pipeline:

```
# this command has to be executed from the Wikibase-ts-convert folder
python main.py ost_data
```