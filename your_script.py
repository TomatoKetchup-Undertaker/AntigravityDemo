"""Fit a small study-hours regression example with the requested data stack."""

import numpy as np
import pandas as pd
import scipy
from scipy.stats import pearsonr
import sklearn
from sklearn.linear_model import LinearRegression


def main() -> None:
    data = pd.DataFrame(
        {
            "hours_studied": [1, 2, 3, 4, 5, 6],
            "practice_score": [52, 57, 65, 68, 76, 81],
        }
    )
    hours = data[["hours_studied"]].to_numpy(dtype=float)
    scores = data["practice_score"].to_numpy(dtype=float)

    model = LinearRegression().fit(hours, scores)
    prediction = float(model.predict(np.array([[7.0]]))[0])
    correlation = float(pearsonr(hours[:, 0], scores).statistic)

    print("Library versions:")
    print(f"  pandas: {pd.__version__}")
    print(f"  NumPy: {np.__version__}")
    print(f"  SciPy: {scipy.__version__}")
    print(f"  scikit-learn: {sklearn.__version__}")
    print(f"\nPredicted practice score after 7 study hours: {prediction:.1f}")
    print(f"Pearson correlation in the sample: {correlation:.3f}")


if __name__ == "__main__":
    main()
