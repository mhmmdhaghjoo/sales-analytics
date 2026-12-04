"""Bank Marketing: loading, feature preparation and targeting (lift) helpers."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

RAW = Path(__file__).resolve().parents[2] / "data" / "raw"

# `duration` is the length of the call. It is only known after the call has happened,
# so a model that uses it cannot be used to decide whom to call. It is dropped.
LEAKAGE = ["duration"]

NUMERIC = ["age", "campaign", "previous", "emp.var.rate", "cons.price.idx", "cons.conf.idx", "euribor3m", "nr.employed"]
CATEGORICAL = ["job", "marital", "education", "default", "housing", "loan", "contact", "month", "day_of_week", "poutcome"]


def load() -> pd.DataFrame:
    df = pd.read_csv(RAW / "bank-additional-full.csv", sep=";")
    df["y"] = (df["y"] == "yes").astype(int)
    # pdays = 999 means "never contacted before". Split it into a flag instead of a fake number of days.
    df["contacted_before"] = (df["pdays"] != 999).astype(int)
    return df.drop(columns=LEAKAGE + ["pdays"])


def features() -> tuple[list[str], list[str]]:
    return NUMERIC + ["contacted_before"], CATEGORICAL


def gains_table(y_true: np.ndarray, score: np.ndarray, bins: int = 10) -> pd.DataFrame:
    """Sort customers by score, cut into deciles, and show how many of all subscribers each share reaches."""
    d = pd.DataFrame({"y": y_true, "score": score}).sort_values("score", ascending=False).reset_index(drop=True)
    d["decile"] = np.floor(np.arange(len(d)) / len(d) * bins).astype(int) + 1
    t = d.groupby("decile").agg(customers=("y", "size"), subscribers=("y", "sum"))
    t["response_rate"] = t["subscribers"] / t["customers"]
    t["share_called"] = t["customers"].cumsum() / t["customers"].sum()
    t["share_of_subscribers_reached"] = t["subscribers"].cumsum() / t["subscribers"].sum()
    t["lift"] = t["response_rate"] / d["y"].mean()
    return t


def profit_curve(y_true: np.ndarray, score: np.ndarray, cost_per_call: float, value_per_subscriber: float) -> pd.DataFrame:
    """Profit if we call everyone above each score cut-off. Cost and value are assumptions, stated in the notebook."""
    order = np.argsort(-score)
    y_sorted = np.asarray(y_true)[order]
    calls = np.arange(1, len(y_sorted) + 1)
    profit = np.cumsum(y_sorted) * value_per_subscriber - calls * cost_per_call
    return pd.DataFrame({"share_called": calls / len(calls), "profit": profit})
