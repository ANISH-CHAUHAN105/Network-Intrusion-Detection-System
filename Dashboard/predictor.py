
import joblib
import pandas as pd
from pathlib import Path

# Model directory
BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR.parent / "Model"

MODEL_PATH = MODEL_DIR / "nids_random_forest.pkl"
FEATURES_PATH = MODEL_DIR / "feature_names.pkl"


# Load trained model and feature names
model = joblib.load(MODEL_PATH)
feature_names = joblib.load(FEATURES_PATH)


def predict_traffic(data):
    """
    Classify network flows as BENIGN or MALICIOUS.
    """
        # Normalize CSV column names
    data = data.copy()
    data.columns = (
        data.columns.astype(str)
        .str.replace("\ufeff", "", regex=False)
        .str.strip()
    )

    # Check required features
    missing_features = [
        feature for feature in feature_names
        if feature not in data.columns
    ]

    if missing_features:
        raise ValueError(
            f"CSV is missing {len(missing_features)} required features: "
            + ", ".join(missing_features[:10])
        )

    # Select features in the exact training order
    X = data[feature_names].copy()

    # Ensure numeric values
    X = X.apply(pd.to_numeric, errors="coerce")

    # Handle invalid and infinite values
    X = X.replace([float("inf"), float("-inf")], float("nan"))

       # Remove rows containing invalid feature values
    valid_rows = X.notna().all(axis=1)

    X = X.loc[valid_rows]

    if X.empty:
        raise ValueError(
            "No valid rows found after removing missing or invalid values."
        )

    # Generate predictions only for valid rows
    predictions = model.predict(X)

    probabilities = model.predict_proba(X)
    confidence = probabilities.max(axis=1)

    results = pd.DataFrame({
        "prediction": predictions,
        "confidence": confidence
    }, index=X.index)

    return results

    # Generate predictions
    predictions = model.predict(X)

    # Generate prediction confidence
    probabilities = model.predict_proba(X)
    confidence = probabilities.max(axis=1)

    # Return results
    results = pd.DataFrame({
        "prediction": predictions,
        "confidence": confidence
    })

    return results
