"""Generate milk composition predictions using fitted PLS models."""

from pathlib import Path

import joblib
import numpy as np
import pandas as pd


# Define project paths
project_dir = Path(__file__).resolve().parent
model_dir = project_dir / "models"


def main():
    # Load spectral data
    df = pd.read_csv(project_dir / "data_table.csv")

    # Select corrected transmittance columns
    spectral_cols = df.columns[df.columns.str.startswith("Trans_Tot_")]

    # Select one observation from the test period
    sample = df.loc[df["SET"] > 6, spectral_cols].iloc[[0]]

    # Validate spectral input
    if sample.shape[1] != 256:
        raise ValueError("Expected 256 spectral channels.")

    if not np.isfinite(sample.to_numpy()).all():
        raise ValueError("Invalid spectral measurements.")

    # Load models and generate predictions
    for target in ["fat", "protein", "lactose"]:
        model = joblib.load(model_dir / f"pls_{target}.joblib")
        prediction = model.predict(sample.to_numpy()).item()

        print(f"{target.capitalize()}: {prediction:.3f}%")


# Execute script when run directly
if __name__ == "__main__":
    main()
