#!/bin/sh
set -eu
cd "$(dirname "$0")"
if [ ! -x .venv/bin/python ]; then python3 -m venv .venv; fi
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -v
python logging_runner.py imputation dirty_data.csv --strategy ffill --output cleaned_data.csv
