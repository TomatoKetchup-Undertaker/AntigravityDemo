"""Time a deterministic, task-specific record-processing workload."""

import argparse
import json
import time
from pathlib import Path

CONFIG = json.loads(Path(__file__).with_name("config.json").read_text(encoding="utf-8"))


def run(rows: int) -> dict[str, object]:
    if not isinstance(rows, int) or isinstance(rows, bool) or rows < 1:
        raise ValueError("rows must be a positive integer")
    from clustering import make_sample_data, segment_customers

    clustered, scores, best = segment_customers(make_sample_data(rows=rows, seed=42), max_clusters=6)
    details = {"clustered_rows": len(clustered), "selected_clusters": best,
               "silhouette_candidates": len(scores)}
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
