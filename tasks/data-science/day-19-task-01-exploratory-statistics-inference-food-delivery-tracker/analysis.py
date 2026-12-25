"""Summarize group distributions, scatter trends, and one-way ANOVA."""

import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import f_oneway, pearsonr

REQUIRED = {"x", "metric", "group"}


def validate_data(frame: pd.DataFrame) -> pd.DataFrame:
    if not isinstance(frame, pd.DataFrame) or frame.empty:
        raise ValueError("Input must be a non-empty table with x, metric, and group columns.")
    missing = REQUIRED.difference(frame.columns)
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(sorted(missing)) + ".")
    result = frame.copy()
    for column in ("x", "metric"):
        result[column] = pd.to_numeric(result[column], errors="coerce")
    if result[["x", "metric", "group"]].isna().any().any():
        raise ValueError("x, metric, and group values must be present and valid.")
    counts = result.groupby("group")["metric"].size()
    if len(counts) < 2 or (counts < 2).any():
        raise ValueError("ANOVA requires at least two groups with two or more observations each.")
    if result["x"].nunique() < 2:
        raise ValueError("x must contain at least two distinct values for scatter trend analysis.")
    return result


def analyze(frame: pd.DataFrame) -> dict[str, object]:
    clean = validate_data(frame)
    groups = [values.to_numpy(dtype=float) for _, values in clean.groupby("group")["metric"]]
    statistic, p_value = f_oneway(*groups)
    correlation = pearsonr(clean["x"], clean["metric"])[0]
    skewness = float(clean["metric"].skew())
    shape = "right-skewed" if skewness > 0.5 else "left-skewed" if skewness < -0.5 else "approximately symmetric"
    return {"rows": int(len(clean)), "groups": int(clean["group"].nunique()),
            "pearson_r": float(correlation), "skewness": skewness, "shape": shape,
            "anova_f_statistic": float(statistic), "anova_p_value": float(p_value)}


def save_plots(frame: pd.DataFrame, output_dir: Path) -> list[str]:
    clean = validate_data(frame)
    output_dir.mkdir(parents=True, exist_ok=True)
    scatter = output_dir / "scatter_trend.png"
    fig, axis = plt.subplots(figsize=(7, 4))
    for group, values in clean.groupby("group"):
        axis.scatter(values["x"], values["metric"], label=str(group))
    axis.set(title="Scatter trend by group", xlabel="x", ylabel="metric")
    axis.legend(title="group")
    fig.tight_layout()
    fig.savefig(scatter, dpi=140)
    plt.close(fig)
    boxplot = output_dir / "group_boxplots.png"
    fig, axis = plt.subplots(figsize=(7, 4))
    groups = list(clean.groupby("group", sort=True))
    axis.boxplot([values["metric"].to_numpy() for _, values in groups])
    axis.set_xticklabels([str(key) for key, _ in groups])
    axis.set(title=f"Group distributions (metric skewness {clean['metric'].skew():.2f})", xlabel="group", ylabel="metric")
    fig.tight_layout()
    fig.savefig(boxplot, dpi=140)
    plt.close(fig)
    return [str(scatter), str(boxplot)]


def main() -> int:
    parser = argparse.ArgumentParser(description="Create scatter and box plots and verify group differences with ANOVA.")
    parser.add_argument("input_csv", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("charts"))
    args = parser.parse_args()
    try:
        if not args.input_csv.is_file():
            raise ValueError(f"Input file does not exist: {args.input_csv}")
        frame = pd.read_csv(args.input_csv)
        report = analyze(frame)
        report["plots"] = save_plots(frame, args.output_dir)
    except (OSError, pd.errors.ParserError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
