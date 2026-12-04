"""Small tests for the cleaning and targeting helpers. They use tiny hand-made frames, not the real data."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from marketing import campaign, retail  # noqa: E402


def make_lines():
    return pd.DataFrame({
        "Invoice": ["1", "1", "C2", "3", "4", "5", "6"],
        "StockCode": ["A", "A", "A", "POST", "B", "gift_0001_10", "C"],
        "Description": ["x"] * 7,
        "Quantity": [2, 2, -2, 1, 3, 1, 0],
        "InvoiceDate": pd.to_datetime(["2011-01-01"] * 7),
        "Price": [1.5, 1.5, 1.5, 10.0, 2.0, 10.0, 1.0],
        "CustomerID": [1.0, 1.0, 1.0, 1.0, np.nan, 2.0, 2.0],
        "Country": ["United Kingdom"] * 7,
    })


def test_clean_removes_each_kind_of_bad_row():
    sales, log = retail.clean(make_lines())
    assert sales["Invoice"].tolist() == ["1"]          # one duplicate, cancellation, postage, guest, voucher, zero qty gone
    assert sales["Revenue"].iloc[0] == 3.0
    assert log.to_frame()["rows_removed"].sum() == 6


def test_value_split_gives_zero_for_customers_who_do_not_return():
    sales = pd.DataFrame({
        "Invoice": ["a", "b", "c"], "StockCode": ["X", "X", "Y"], "Country": ["United Kingdom"] * 3,
        "InvoiceDate": pd.to_datetime(["2011-01-01", "2011-02-01", "2011-07-01"]),
        "Revenue": [10.0, 20.0, 5.0], "CustomerID": [1, 2, 1],
    })
    out = retail.value_split(sales, pd.Timestamp("2011-06-01"), horizon_days=182)
    assert out.loc[1, "future_revenue"] == 5.0 and out.loc[1, "bought_again"] == 1
    assert out.loc[2, "future_revenue"] == 0.0 and out.loc[2, "bought_again"] == 0


def test_gains_table_reaches_all_subscribers_at_the_end():
    y = np.array([1, 0, 1, 0, 0, 0, 0, 0, 0, 1])
    score = np.linspace(1, 0, 10)
    t = campaign.gains_table(y, score, bins=5)
    assert t["share_of_subscribers_reached"].iloc[-1] == 1.0
    assert t["subscribers"].sum() == 3


def test_profit_curve_counts_calls_and_wins():
    p = campaign.profit_curve(np.array([1, 0]), np.array([0.9, 0.1]), cost_per_call=5, value_per_subscriber=50)
    assert p["profit"].tolist() == [45.0, 40.0]
