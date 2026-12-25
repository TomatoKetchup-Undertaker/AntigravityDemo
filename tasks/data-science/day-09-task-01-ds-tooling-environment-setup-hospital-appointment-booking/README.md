# Data Science Tooling Setup

Reproducible Python environment and regression smoke test for **Hospital Appointment Booking**. The project uses pandas, NumPy, SciPy, and scikit-learn.

## Setup and run

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python environment_demo.py
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.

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

Ran `9,000` records in `12.609` seconds on this machine. Run `python benchmark.py --rows N` to repeat with another size.
