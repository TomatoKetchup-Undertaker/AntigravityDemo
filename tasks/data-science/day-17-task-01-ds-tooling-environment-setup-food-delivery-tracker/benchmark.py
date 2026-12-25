"""Time a deterministic, task-specific record-processing workload."""

import argparse
import json
import time
from pathlib import Path

CONFIG = json.loads(Path(__file__).with_name("config.json").read_text(encoding="utf-8"))


def run(rows: int) -> dict[str, object]:
    if not isinstance(rows, int) or isinstance(rows, bool) or rows < 1:
        raise ValueError("rows must be a positive integer")
    import numpy as np
    import pandas as pd
    from scipy.stats import pearsonr
    from sklearn.linear_model import LinearRegression

    x = np.arange(rows, dtype=float)
    frame = pd.DataFrame({"hours": x, "score": 50 + 0.4 * x + np.sin(x / 100)})
    model = LinearRegression().fit(frame[["hours"]], frame["score"])
    details = {"correlation": round(float(pearsonr(frame["hours"], frame["score"])[0]), 5),
               "prediction": round(float(model.predict(pd.DataFrame({"hours": [rows]}))[0]), 3)}
    return details


def main() -> int:
    parser = argparse.ArgumentParser(description="Measure the task's core workload at a configurable row count.")
    parser.add_argument("--rows", type=int, default=int(CONFIG["target_records"]))
    args = parser.parse_args()
    started = time.perf_counter()
    details = run(args.rows)
    result = {"rows": args.rows, "elapsed_seconds": round(time.perf_counter() - started, 3), "details": details}
    print(json.dumps(result, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
