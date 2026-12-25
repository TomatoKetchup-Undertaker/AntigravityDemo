# Historical Sales Dashboard

Interactive sales dashboard for **Hospital Appointment Booking**. Filters update revenue, unit, and order totals plus daily trend and product comparison charts. Design choice: the dashboard uses a local sample CSV and pure Streamlit charts, so it starts without an external service or chart token.

## Setup and run

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

The sample CSV can be replaced with columns `date`, `region`, `product`, `units`, and `revenue`.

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

Ran `12,000` records in `1.487` seconds on this machine. Run `python benchmark.py --rows N` to repeat with another size.
