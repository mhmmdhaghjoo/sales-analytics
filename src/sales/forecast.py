"""Simple, explainable monthly forecasts and the accuracy table used to compare them."""
from __future__ import annotations

import numpy as np
import pandas as pd


def yoy_growth(history: pd.Series, months: int) -> float:
    """Revenue of the last `months` months divided by the same months one year earlier."""
    last = history.iloc[-months:].sum()
    prior = history.iloc[-months - 12:-12].sum()
    return float(last / prior)


def seasonal_naive(history: pd.Series, horizon: int, growth: float = 1.0) -> pd.Series:
    """Next months = the same months last year, times an optional growth factor.
    `history` is monthly with a month-start DatetimeIndex and at least 12 values."""
    idx = pd.date_range(history.index[-1] + pd.offsets.MonthBegin(1), periods=horizon, freq="MS")
    last_year = [history.loc[d - pd.DateOffset(years=1)] for d in idx]
    return pd.Series(np.array(last_year) * growth, index=idx)


def accuracy(actual: pd.Series, forecasts: dict[str, pd.Series]) -> pd.DataFrame:
    """One row per method: mean absolute percentage error per month, and the error on the period total."""
    rows = {}
    for name, f in forecasts.items():
        f = f.reindex(actual.index)
        ape = (f - actual).abs() / actual
        rows[name] = {
            "MAPE per month": ape.mean(),
            "worst month": ape.max(),
            "error on total": f.sum() / actual.sum() - 1,
        }
    return pd.DataFrame(rows).T
