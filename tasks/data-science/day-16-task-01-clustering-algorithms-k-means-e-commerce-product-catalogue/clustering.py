"""Choose customer cluster count with silhouette scores and save a plot."""

import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

FEATURES = ["annual_spend", "orders", "days_since_last_order"]


def make_sample_data(rows: int = 90, seed: int = 23) -> pd.DataFrame:
    if not isinstance(rows, int) or isinstance(rows, bool) or rows < 6:
        raise ValueError("Customer row count must be a whole number of at least 6.")
    rng = np.random.default_rng(seed)
    centers = [(250, 3, 70), (1800, 18, 12), (850, 9, 35)]
    sizes = [rows // 3 + (1 if index < rows % 3 else 0) for index in range(3)]
    blocks = [rng.normal(center, (70, 1.4, 8), size=(size, 3)) for center, size in zip(centers, sizes)]
    values = np.vstack(blocks)
    frame = pd.DataFrame(values, columns=FEATURES)
    frame["annual_spend"] = frame["annual_spend"].clip(lower=1).round(2)
    frame["orders"] = frame["orders"].clip(lower=1).round().astype(int)
    frame["days_since_last_order"] = frame["days_since_last_order"].clip(lower=0).round().astype(int)
    return frame


def validate_customers(frame: pd.DataFrame, max_clusters: int) -> pd.DataFrame:
    if not isinstance(frame, pd.DataFrame) or frame.empty:
        raise ValueError("Input must be a non-empty customer table.")
    missing = set(FEATURES).difference(frame.columns)
    if missing:
        raise ValueError("Missing required customer features: " + ", ".join(sorted(missing)) + ".")
    if not isinstance(max_clusters, int) or isinstance(max_clusters, bool) or not 2 <= max_clusters <= 10:
        raise ValueError("Maximum clusters must be a whole number from 2 to 10.")
    result = frame.copy()
    result[FEATURES] = result[FEATURES].apply(pd.to_numeric, errors="coerce")
    if result[FEATURES].isna().any().any():
        raise ValueError("Customer features must contain valid numeric values with no missing cells.")
    if len(result) < 4:
        raise ValueError("At least four customers are required to compare cluster sizes.")
    return result


def segment_customers(frame: pd.DataFrame, max_clusters: int = 6) -> tuple[pd.DataFrame, list[dict[str, float]], int]:
    clean = validate_customers(frame, max_clusters)
    scaled = StandardScaler().fit_transform(clean[FEATURES])
    upper = min(max_clusters, len(clean) - 1)
    scores = []
    for clusters in range(2, upper + 1):
        labels = KMeans(n_clusters=clusters, random_state=42, n_init=10).fit_predict(scaled)
        if len(set(labels)) > 1:
            scores.append({"clusters": clusters,
                           "silhouette": float(silhouette_score(scaled, labels,
                                                               sample_size=min(2000, len(scaled)),
                                                               random_state=42))})
    if not scores:
        raise ValueError("Could not form valid groups for silhouette comparison.")
    best = max(scores, key=lambda item: item["silhouette"])["clusters"]
    model = KMeans(n_clusters=best, random_state=42, n_init=10).fit(scaled)
    result = clean.copy()
    result["cluster"] = model.labels_
    return result, scores, best


def save_silhouette_plot(scores: list[dict[str, float]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fig, axis = plt.subplots(figsize=(7, 4))
    axis.plot([item["clusters"] for item in scores], [item["silhouette"] for item in scores], marker="o")
    axis.set(title="Silhouette score by cluster count", xlabel="number of clusters (k)", ylabel="silhouette score")
    axis.set_xticks([item["clusters"] for item in scores])
    fig.tight_layout()
    fig.savefig(path, dpi=140)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser(description="Choose a K-Means customer segmentation using silhouette scores.")
    parser.add_argument("input_csv", nargs="?", type=Path)
    parser.add_argument("--max-clusters", type=int, default=6)
    parser.add_argument("--output", type=Path, default=Path("clustered_customers.csv"))
    parser.add_argument("--plot", type=Path, default=Path("silhouette_scores.png"))
    args = parser.parse_args()
    try:
        if args.input_csv and not args.input_csv.is_file():
            raise ValueError(f"Input file does not exist: {args.input_csv}")
        frame = pd.read_csv(args.input_csv) if args.input_csv else make_sample_data()
        clustered, scores, best = segment_customers(frame, args.max_clusters)
        clustered.to_csv(args.output, index=False)
        save_silhouette_plot(scores, args.plot)
    except (OSError, pd.errors.ParserError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")
    print(json.dumps({"selected_clusters": best, "silhouette_scores": scores, "output": str(args.output), "plot": str(args.plot)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
