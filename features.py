"""Inputs shared by the training script and the dashboard."""
import numpy as np
import pandas as pd

DATA_FILE = "Debernardi et al 2020 data.csv"
MARKERS = ["plasma_CA19_9", "creatinine", "LYVE1", "REG1B", "TFF1", "REG1A"]
INPUTS = ["age", "sex", *MARKERS]
OPTIONAL = ["plasma_CA19_9", "REG1A"]  # not measured for every patient


def make_features(df: pd.DataFrame) -> pd.DataFrame:
    """Log scale for the skewed markers, and urine proteins relative to creatinine.

    Creatinine shows how diluted the urine is, so the ratio compares people fairly.
    Missing values stay missing: the model handles them without a made-up number.
    """
    raw = df[MARKERS].astype(float)
    out = pd.DataFrame({"age": df["age"].astype(float), "sex": (df["sex"] == "M").astype(int)}, index=df.index)
    for name in MARKERS:
        out[f"log_{name}"] = np.log1p(raw[name])
    for name in ("LYVE1", "REG1B", "TFF1", "REG1A"):
        out[f"{name}_per_creatinine"] = np.log1p(raw[name] / raw["creatinine"].clip(lower=0.01))
    return out
