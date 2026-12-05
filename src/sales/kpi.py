"""Sales KPIs: price-volume-mix bridge, ABC and XYZ classes."""
from __future__ import annotations

import numpy as np
import pandas as pd


def price_volume_mix(lines: pd.DataFrame, base: int, current: int, key: str = "StockCode") -> pd.Series:
    """Explain the revenue change between two sales years, product by product.

    `lines` needs the columns SalesYear, Quantity, Revenue and `key`. Net figures are used
    (cancellations reduce both quantity and revenue).

    - new products: net revenue change of products with net units only in the current year
    - discontinued: net revenue change of products with net units only in the base year
    - volume: change in total units of continuing products, valued at their base-year average price
    - mix: shift between cheaper and dearer products, at base-year prices
    - price: change in each product's own unit price, on current-year units

    The parts add up exactly to the revenue change.
    """
    g = lines.groupby([key, "SalesYear"])[["Quantity", "Revenue"]].sum().unstack("SalesYear", fill_value=0)
    q1, q2 = g[("Quantity", base)], g[("Quantity", current)]
    r1, r2 = g[("Revenue", base)], g[("Revenue", current)]

    both = (q1 > 0) & (q2 > 0)
    new = (q1 <= 0) & (q2 > 0)
    gone = (q1 > 0) & (q2 <= 0)

    p1 = r1[both] / q1[both]
    p2 = r2[both] / q2[both]
    avg_p1 = r1[both].sum() / q1[both].sum()

    volume = (q2[both].sum() - q1[both].sum()) * avg_p1
    mix = (q2[both] * p1).sum() - q2[both].sum() * avg_p1
    price = ((p2 - p1) * q2[both]).sum()
    other = (r2[~(both | new | gone)].sum() - r1[~(both | new | gone)].sum())

    return pd.Series({
        f"Revenue {base}": r1.sum(),
        "Volume": volume,
        "Mix": mix,
        "Price": price,
        "New products": r2[new].sum() - r1[new].sum(),
        "Discontinued": r2[gone].sum() - r1[gone].sum(),
        "Net returns only": other,
        f"Revenue {current}": r2.sum(),
    })


def abc_classes(revenue: pd.Series, a: float = 0.8, b: float = 0.95) -> pd.Series:
    """A = products that make the first `a` of revenue, B = up to `b`, C = the rest.
    The product that crosses a threshold still belongs to the higher class."""
    s = revenue.sort_values(ascending=False)
    before = s.cumsum().shift(fill_value=0) / s.sum()
    cls = np.where(before < a, "A", np.where(before < b, "B", "C"))
    return pd.Series(cls, index=s.index, name="abc")


def xyz_classes(monthly_qty: pd.DataFrame, x: float = 0.5, y: float = 1.0) -> pd.Series:
    """Demand stability from the coefficient of variation of monthly units (rows = products, columns = months).
    X = steady (CV <= x), Y = fluctuating, Z = irregular (CV > y)."""
    cv = monthly_qty.std(axis=1, ddof=0) / monthly_qty.mean(axis=1)
    cls = np.where(cv <= x, "X", np.where(cv <= y, "Y", "Z"))
    return pd.Series(cls, index=monthly_qty.index, name="xyz")


def same_day_reversals(lines: pd.DataFrame) -> pd.DataFrame:
    """Cancellation lines that exactly undo an invoice line of the same customer on the same day
    (same product, same quantity). These are usually order corrections, not lost sales.

    `lines` needs Invoice, CustomerID, StockCode, Quantity, InvoiceDate, Revenue and is_cancellation.
    Returns the matching cancellation lines.
    """
    key = ["CustomerID", "StockCode", "day", "units"]
    known = lines.dropna(subset=["CustomerID"]).assign(day=lambda d: d["InvoiceDate"].dt.normalize(),
                                                        units=lambda d: d["Quantity"].abs())
    inv = known.loc[~known["is_cancellation"], key].drop_duplicates()
    can = known[known["is_cancellation"]]
    return can.merge(inv, on=key, how="inner").drop(columns=["day", "units"])
