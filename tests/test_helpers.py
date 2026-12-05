"""Small tests for the cleaning, KPI and forecast helpers. They use tiny hand-made frames, not the real data."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from sales import forecast, kpi, retail  # noqa: E402


def make_lines():
    return pd.DataFrame({
        "Invoice": ["1", "1", "C2", "3", "4", "5", "6"],
        "StockCode": ["A", "A", "A", "POST", "E", "gift_0001_10", "C"],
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


def test_sales_lines_keep_guests_and_cancellations():
    lines, log = retail.sales_lines(make_lines())
    assert sorted(lines["Invoice"]) == ["1", "4", "C2"]  # guest order 4 and cancellation C2 stay
    assert lines["Revenue"].sum() == pytest.approx(3.0 - 3.0 + 6.0)
    assert lines.loc[lines["Invoice"] == "C2", "is_cancellation"].item()
    assert lines.loc[lines["Invoice"] == "4", "is_guest"].item()


def test_sales_year_puts_december_into_the_next_year():
    ts = pd.Series(pd.to_datetime(["2010-11-30", "2010-12-01", "2011-01-15"]))
    assert retail.sales_year(ts).tolist() == [2010, 2011, 2011]


def test_value_split_gives_zero_for_customers_who_do_not_return():
    sales = pd.DataFrame({
        "Invoice": ["a", "b", "c"], "StockCode": ["X", "X", "Y"], "Country": ["United Kingdom"] * 3,
        "InvoiceDate": pd.to_datetime(["2011-01-01", "2011-02-01", "2011-07-01"]),
        "Revenue": [10.0, 20.0, 5.0], "CustomerID": [1, 2, 1],
    })
    out = retail.value_split(sales, pd.Timestamp("2011-06-01"), horizon_days=182)
    assert out.loc[1, "future_revenue"] == 5.0 and out.loc[1, "bought_again"] == 1
    assert out.loc[2, "future_revenue"] == 0.0 and out.loc[2, "bought_again"] == 0


def test_price_volume_mix_adds_up_to_the_change():
    lines = pd.DataFrame({
        "StockCode": ["A", "B", "A", "B", "C", "D"],
        "SalesYear": [1, 1, 2, 2, 2, 1],
        "Quantity": [10, 10, 12, 5, 3, 4],
        "Revenue": [10.0, 50.0, 14.4, 27.5, 9.0, 8.0],
    })
    b = kpi.price_volume_mix(lines, 1, 2)
    parts = b.drop(["Revenue 1", "Revenue 2"]).sum()
    assert b["Revenue 2"] - b["Revenue 1"] == pytest.approx(parts)
    assert b["New products"] == 9.0 and b["Discontinued"] == -8.0
    assert b["Price"] == pytest.approx(12 * 0.2 + 5 * 0.5)  # A: +0.20 on 12 units, B: +0.50 on 5 units


def test_abc_classes_use_cumulative_share():
    rev = pd.Series({"a": 70.0, "b": 15.0, "c": 10.0, "d": 5.0})
    assert kpi.abc_classes(rev).to_dict() == {"a": "A", "b": "A", "c": "B", "d": "C"}


def test_xyz_classes_from_monthly_variation():
    m = pd.DataFrame([[10, 10, 10, 10], [2, 18, 2, 18], [0, 0, 0, 40]], index=["x", "y", "z"])
    assert kpi.xyz_classes(m).tolist() == ["X", "Y", "Z"]


def test_seasonal_naive_repeats_last_year_with_growth():
    idx = pd.date_range("2010-01-01", periods=12, freq="MS")
    hist = pd.Series(np.arange(1, 13, dtype=float), index=idx)
    f = forecast.seasonal_naive(hist, 2, growth=2.0)
    assert f.index[0] == pd.Timestamp("2011-01-01")
    assert f.tolist() == [2.0, 4.0]


def test_accuracy_reports_error_on_total():
    idx = pd.date_range("2011-01-01", periods=2, freq="MS")
    actual = pd.Series([100.0, 100.0], index=idx)
    t = forecast.accuracy(actual, {"m": pd.Series([110.0, 90.0], index=idx)})
    assert t.loc["m", "MAPE per month"] == pytest.approx(0.1)
    assert t.loc["m", "error on total"] == pytest.approx(0.0)


def test_same_day_reversals_match_customer_product_quantity_and_day():
    lines = pd.DataFrame({
        "Invoice": ["1", "C1", "2", "C2", "3", "C3"],
        "CustomerID": [1.0, 1.0, 2.0, 2.0, 3.0, 3.0],
        "StockCode": ["A", "A", "B", "B", "C", "C"],
        "Quantity": [10, -10, 5, -2, 4, -4],
        "InvoiceDate": pd.to_datetime(["2011-01-18 10:01", "2011-01-18 10:17", "2011-01-18 11:00", "2011-01-18 12:00",
                                       "2011-01-18 13:00", "2011-01-19 09:00"]),
        "Revenue": [10.0, -10.0, 5.0, -2.0, 4.0, -4.0],
        "is_cancellation": [False, True, False, True, False, True],
    })
    assert kpi.same_day_reversals(lines)["Invoice"].tolist() == ["C1"]   # C2 is partial, C3 is a day later
