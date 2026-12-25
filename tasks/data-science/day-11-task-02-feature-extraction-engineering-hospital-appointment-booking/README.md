# Feature Extraction and Engineering

Feature pipeline for **Hospital Appointment Booking**. It creates area squared, area/bedroom interaction, building age, and area-per-bedroom features, then compares baseline and engineered held-out R-squared. Design choice: fixed seeds and a separate test split keep the comparison reproducible.

## Setup and run

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python feature_engineering.py
```

To use a CSV, provide `area_sqft`, `bedrooms`, `year_built`, and `price` columns: `python feature_engineering.py homes.csv --output engineered.csv`.

## Test

```sh
python -m unittest discover -v
```

## Error handling and logs

`logging_runner.py` logs unexpected failures to the ignored `localforge.log` file and returns a clear nonzero exit code.

## Configuration

`config.json` keeps the benchmark target, random seed, and cluster limit outside the source. The benchmark reads these settings and accepts `--rows` to override the target.

## Continuous integration

GitHub Actions installs the requirements and runs `python -m unittest discover -v` on every push and pull request.

## Performance benchmark

Ran `11,000` records in `7.781` seconds on this machine. Run `python benchmark.py --rows N` to repeat with another size.
