# K-Means Customer Clustering

Customer segmentation for **E-commerce Product Catalogue**. Numeric features are standardized before K-Means, and silhouette scores across candidate group counts select the final `k`. Design choice: a fixed random seed and `n_init=10` make cluster selection repeatable; the input is checked before model fitting.

## Setup and run

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python clustering.py
```

For CSV input, provide `annual_spend`, `orders`, and `days_since_last_order` columns. Use `--max-clusters 8` to compare a different candidate range.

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

Ran `20,000` records in `28.849` seconds on this machine. Run `python benchmark.py --rows N` to repeat with another size.
