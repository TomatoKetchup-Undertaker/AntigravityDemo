#!/bin/sh
set -eu
cd "$(dirname "$0")"
if [ ! -x .venv/bin/python ]; then python3 -m venv .venv; fi
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -v
python generate_test_data.py join-test.sqlite3 --rows ${JOIN_ROWS:-2000000} && python logging_runner.py join_queries join-test.sqlite3 --join full --limit 10
