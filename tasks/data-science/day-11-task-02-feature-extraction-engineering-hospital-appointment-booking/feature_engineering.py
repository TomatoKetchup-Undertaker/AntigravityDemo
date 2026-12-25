"""Create helper features and compare a deterministic regression baseline."""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split

REQUIRED = {"area_sqft", "bedrooms", "year_built", "price"}
BASE_FEATURES = ["area_sqft", "bedrooms", "year_built"]
ENGINEERED_FEATURES = BASE_FEATURES + ["area_squared_k", "area_bedrooms", "building_age", "area_per_bedroom"]


def make_sample_data(rows: int = 240, seed: int = 31) -> pd.DataFrame:
    if not isinstance(rows, int) or isinstance(rows, bool) or rows < 40:
        raise ValueError("Sample row count must be an integer of at least 40.")
    rng = np.random.default_rng(seed)
    area = rng.uniform(550, 2600, rows)
    bedrooms = rng.integers(1, 6, rows)
    year_built = rng.integers(1965, 2024, rows)
    age = 2026 - year_built
    price = (55_000 + 290 * area + 7_000 * bedrooms + 12_000 * (area / 1000) ** 2
             + 1_500 * (area / 1000) * bedrooms - 1_200 * age + rng.normal(0, 1800, rows))
    return pd.DataFrame({"area_sqft": area.round(1), "bedrooms": bedrooms,
                         "year_built": year_built, "price": price.round(2)})


def engineer_features(frame: pd.DataFrame) -> pd.DataFrame:
    if not isinstance(frame, pd.DataFrame) or frame.empty:
        raise ValueError("Input must be a non-empty table with area_sqft, bedrooms, year_built, and price columns.")
    missing = REQUIRED.difference(frame.columns)
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(sorted(missing)) + ".")
    result = frame.copy()
    for column in REQUIRED:
        result[column] = pd.to_numeric(result[column], errors="coerce")
    if result[list(REQUIRED)].isna().any().any():
        raise ValueError("Required feature and target values must be numeric and non-missing.")
    if (result["area_sqft"] <= 0).any() or (result["bedrooms"] <= 0).any():
        raise ValueError("Area and bedroom counts must be greater than zero.")
    result["area_squared_k"] = (result["area_sqft"] / 1000) ** 2
    result["area_bedrooms"] = result["area_sqft"] * result["bedrooms"] / 1000
    result["building_age"] = 2026 - result["year_built"]
    result["area_per_bedroom"] = result["area_sqft"] / result["bedrooms"]
    return result


def compare_r_squared(frame: pd.DataFrame) -> dict[str, float]:
    clean = engineer_features(frame)
    if len(clean) < 20:
        raise ValueError("At least 20 rows are required for a stable train/test comparison.")
    train, test = train_test_split(clean, test_size=0.25, random_state=42)
    scores = {}
    for label, features in (("baseline", BASE_FEATURES), ("engineered", ENGINEERED_FEATURES)):
        model = LinearRegression().fit(train[features], train["price"])
        scores[label] = float(r2_score(test["price"], model.predict(test[features])))
    return scores


def main() -> int:
    parser = argparse.ArgumentParser(description="Engineer helper features and compare held-out model R-squared.")
    parser.add_argument("input_csv", nargs="?", type=Path, help="Optional CSV with area_sqft, bedrooms, year_built, and price")
    parser.add_argument("--output", type=Path, default=Path("engineered_features.csv"))
    args = parser.parse_args()
    try:
        if args.input_csv and not args.input_csv.is_file():
            raise ValueError(f"Input file does not exist: {args.input_csv}")
        frame = pd.read_csv(args.input_csv) if args.input_csv else make_sample_data()
        engineered = engineer_features(frame)
        scores = compare_r_squared(frame)
        engineered.to_csv(args.output, index=False)
    except (OSError, pd.errors.ParserError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")
    print(json.dumps({"r_squared": scores, "improvement": scores["engineered"] - scores["baseline"], "output": str(args.output)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
