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
    from dashboard_data import daily_revenue, product_revenue, sales_summary

    frame = pd.DataFrame({"date": pd.date_range("2025-01-01", periods=rows, freq="h"),
                          "region": [f"region-{index % 8}" for index in range(rows)],
                          "product": [f"product-{index % 12}" for index in range(rows)],
                          "units": [index % 20 + 1 for index in range(rows)],
                          "revenue": [(index % 20 + 1) * (index % 100 + 1) for index in range(rows)]})
    summary = sales_summary(frame)
    details = {"orders": summary["orders"], "daily_groups": len(daily_revenue(frame)),
               "products": len(product_revenue(frame))}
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
