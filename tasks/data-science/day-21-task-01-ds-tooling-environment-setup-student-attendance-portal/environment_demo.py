"""Verify the requested data-science stack with a small regression example."""

import json

import numpy as np
import pandas as pd
import scipy
from scipy.stats import pearsonr
import sklearn
from sklearn.linear_model import LinearRegression


def run_demo() -> dict[str, object]:
    frame = pd.DataFrame({"hours": [1, 2, 3, 4, 5], "score": [54, 62, 69, 78, 84]})
    model = LinearRegression().fit(frame[["hours"]], frame["score"])
    correlation = float(pearsonr(frame["hours"], frame["score"])[0])
    return {
        "versions": {"pandas": pd.__version__, "numpy": np.__version__, "scipy": scipy.__version__, "scikit-learn": sklearn.__version__},
        "predicted_score_after_7_hours": round(float(model.predict(pd.DataFrame({"hours": [7]}))[0]), 2),
        "pearson_correlation": round(correlation, 3),
    }


def main() -> int:
    print(json.dumps(run_demo(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
