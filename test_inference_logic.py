"""
Offline preprocessing artifact validation for GL-STA.

Checks saved feature definitions and scaler artifacts without
requiring a running cloud testbed or original training datasets.
"""

from pathlib import Path

import joblib
import numpy as np


BASE_DIR = Path(__file__).resolve().parent

SCALER_FILES = [
    "scaler.pkl",
    "scaler_raw.pkl",
    "scaler_combined.pkl",
]


def test_feature_artifact():
    path = BASE_DIR / "features.pkl"

    assert path.is_file(), "Feature artifact is missing."

    features = list(joblib.load(path))

    assert len(features) > 0
    assert len(features) == len(set(features))

    print(f"Saved features: {len(features)}")


def test_scaler_artifacts():
    for filename in SCALER_FILES:
        path = BASE_DIR / filename

        assert path.is_file(), f"Missing artifact: {filename}"

        scaler = joblib.load(path)

        assert hasattr(scaler, "mean_")
        assert hasattr(scaler, "scale_")

        means = np.asarray(scaler.mean_)
        scales = np.asarray(scaler.scale_)

        assert means.size > 0
        assert means.shape == scales.shape
        assert np.isfinite(means).all()
        assert np.isfinite(scales).all()
        assert np.all(scales > 0)

        print(f"{filename}: {means.size} features")


if __name__ == "__main__":
    test_feature_artifact()
    test_scaler_artifacts()

    print("Offline artifact checks completed successfully.")
