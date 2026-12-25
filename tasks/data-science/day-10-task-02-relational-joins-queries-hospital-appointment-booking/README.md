# Relational Joins Queries

Relational query project for **Hospital Appointment Booking**. It creates indexed customer and order tables and runs structured INNER, LEFT OUTER, RIGHT OUTER, and FULL OUTER JOIN queries. The generator inserts rows in bounded batches, so it can prepare two million records per table without holding the full dataset in memory. It rejects invalid row counts and refuses to duplicate data in a non-empty database.

## Build multi-million-row test tables

```sh
python generate_test_data.py join-test.sqlite3 --rows 2000000
```

The default is 2,000,000 rows in each table. A new database file is created locally and ignored by Git.

## Run a query

```sh
python join_queries.py join-test.sqlite3 --join inner --limit 10
python join_queries.py join-test.sqlite3 --join left
python join_queries.py join-test.sqlite3 --join right
python join_queries.py join-test.sqlite3 --join full
```

`orders.customer_id` and `customers.region` are indexed. Query rows are fetched in a bounded sample instead of loading a multi-million-row result into memory. RIGHT and FULL OUTER JOIN require SQLite 3.39 or newer.

## Test

```sh
python -m unittest discover -v
```

Tests generate only 20 in-memory rows and verify matched, unmatched, and invalid-input behavior.

## Error handling and logs

`logging_runner.py` logs unexpected failures to the ignored `localforge.log` file and returns a clear nonzero exit code.

## Configuration

`config.json` keeps the benchmark target, random seed, and cluster limit outside the source. The benchmark reads these settings and accepts `--rows` to override the target.

## Continuous integration

GitHub Actions installs the requirements and runs `python -m unittest discover -v` on every push and pull request.

## Performance benchmark

Ran `2,000,000` records in `131.649` seconds on this machine. Run `python benchmark.py --rows N` to repeat with another size.
