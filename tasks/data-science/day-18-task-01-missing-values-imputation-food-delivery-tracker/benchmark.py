"""Time a deterministic, task-specific record-processing workload."""

import argparse
import json
import time
from pathlib import Path

CONFIG = json.loads(Path(__file__).with_name("config.json").read_text(encoding="utf-8"))


def run(rows: int) -> dict[str, object]:
    if not isinstance(rows, int) or isinstance(rows, bool) or rows < 1:
        raise ValueError("rows must be a positive integer")
    import pandas as pd
    from imputation import impute_missing_values

    frame = pd.DataFrame({"id": range(rows),
                          "value": [None if index % 13 == 0 else float(index % 1000) for index in range(rows)],
                          "group": [None if index % 17 == 0 else f"group-{index % 8}" for index in range(rows)]})
    cleaned = impute_missing_values(frame, "ffill")
    details = {"remaining_missing": int(cleaned.isna().sum().sum())}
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
