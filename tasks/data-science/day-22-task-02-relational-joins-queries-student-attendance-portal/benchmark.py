"""Time a deterministic, task-specific record-processing workload."""

import argparse
import json
import time
from pathlib import Path

CONFIG = json.loads(Path(__file__).with_name("config.json").read_text(encoding="utf-8"))


def run(rows: int) -> dict[str, object]:
    if not isinstance(rows, int) or isinstance(rows, bool) or rows < 1:
        raise ValueError("rows must be a positive integer")
    import sqlite3
    import tempfile
    from pathlib import Path
    from generate_test_data import generate_test_data
    from join_queries import create_schema, execute_join

    with tempfile.TemporaryDirectory() as directory:
        with sqlite3.connect(Path(directory) / "benchmark.sqlite3") as connection:
            create_schema(connection)
            counts = generate_test_data(connection, rows=rows, batch_size=10_000)
            sample = execute_join(connection, "full").fetchmany(10)
            details = {"customers": counts["customers"], "orders": counts["orders"],
                       "full_join_sample_rows": len(sample)}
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
