# Exploratory Statistics and Inference

Analysis project for **Hospital Appointment Booking**. It reports Pearson scatter-trend correlation, numeric skewness, and one-way ANOVA, then saves scatter and grouped box plots. Design choice: use a deterministic, local CSV and SciPy's one-way ANOVA so results are reproducible and do not depend on a remote data source.

## Setup and run

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python analysis.py sample_metrics.csv --output-dir charts
```

Input CSVs need `x`, `metric`, and `group` columns. Values must be valid, and ANOVA needs at least two groups with at least two observations each.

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

Ran `11,000` records in `62.593` seconds on this machine. Run `python benchmark.py --rows N` to repeat with another size.
