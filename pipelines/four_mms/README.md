# Pipeline for the 4MMS Vocabulary

## Overview

This script queries data for the [4MMS Vocabulary](https://database.factgrid.de/wiki/Item:Q2230435) from FactGrid and
saves it in an OWL-file.

### Input

- Source: https://database.factgrid.de/sparql

### Output

The output of this pipeline will be generated in the `out` directory within this pipeline's directory.

- Filename: `4MMS.owl`

## Setup

This pipeline should be executed from `main.py` in the `Wikibase-ts-convert` directory.

To execute only this pipeline:

```
# this command has to be executed from the Wikibase-ts-convert folder
python main.py four_mms
```