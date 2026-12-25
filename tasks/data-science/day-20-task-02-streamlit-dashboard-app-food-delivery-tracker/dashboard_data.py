"""Load and validate sales data for the interactive dashboard."""

from pathlib import Path
import pandas as pd

REQUIRED = {"date", "region", "product", "units", "revenue"}


def validate_sales(frame: pd.DataFrame) -> pd.DataFrame:
    if not isinstance(frame, pd.DataFrame) or frame.empty:
        raise ValueError("Sales input must be a non-empty table.")
    missing = REQUIRED.difference(frame.columns)
    if missing:
        raise ValueError("Missing required sales columns: " + ", ".join(sorted(missing)) + ".")
    result = frame.copy()
    result["date"] = pd.to_datetime(result["date"], errors="coerce")
    for column in ("units", "revenue"):
        result[column] = pd.to_numeric(result[column], errors="coerce")
    if result[list(REQUIRED)].isna().any().any():
        raise ValueError("Sales dates, labels, units, and revenue must be present and valid.")
    if (result["units"] < 0).any() or (result["revenue"] < 0).any():
        raise ValueError("Units and revenue cannot be negative.")
    return result.sort_values("date").reset_index(drop=True)


def load_sales(path: str | Path) -> pd.DataFrame:
    source = Path(path)
    if not source.is_file():
        raise ValueError(f"Sales file does not exist: {source}")
    return validate_sales(pd.read_csv(source))


def filter_sales(frame: pd.DataFrame, region: str = "All", product: str = "All", start=None, end=None) -> pd.DataFrame:
    result = validate_sales(frame)
    if start is not None:
        result = result[result["date"] >= pd.Timestamp(start)]
    if end is not None:
        result = result[result["date"] <= pd.Timestamp(end)]
    if region != "All":
        result = result[result["region"] == region]
    if product != "All":
        result = result[result["product"] == product]
    return result.reset_index(drop=True)


def sales_summary(frame: pd.DataFrame) -> dict[str, float | int]:
    clean = validate_sales(frame)
    return {"revenue": float(clean["revenue"].sum()), "units": int(clean["units"].sum()), "orders": int(len(clean))}


def daily_revenue(frame: pd.DataFrame) -> pd.DataFrame:
    clean = validate_sales(frame)
    return clean.groupby("date", as_index=True)["revenue"].sum().to_frame()


def product_revenue(frame: pd.DataFrame) -> pd.DataFrame:
    clean = validate_sales(frame)
    return clean.groupby("product", as_index=True)["revenue"].sum().sort_values(ascending=False).to_frame()
