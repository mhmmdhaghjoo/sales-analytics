"""Online Retail II: loading, cleaning, RFM features and the customer-value split."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

RAW = Path(__file__).resolve().parents[2] / "data" / "raw"
CACHE = Path(__file__).resolve().parents[2] / "data" / "processed"

# Stock codes that are not products: postage, manual adjustments, fees, samples, gift vouchers.
NON_PRODUCT_CODES = {
    "POST", "DOT", "M", "m", "C2", "C3", "BANK CHARGES", "AMAZONFEE", "CRUK", "D",
    "S", "PADS", "B", "ADJUST", "ADJUST2", "TEST001", "TEST002", "SP1002",
}


def load_raw() -> pd.DataFrame:
    """Read both yearly sheets of the workbook (about one million rows) and cache them as parquet."""
    CACHE.mkdir(parents=True, exist_ok=True)
    cached = CACHE / "online_retail_raw.parquet"
    if cached.exists():
        return pd.read_parquet(cached)
    text = {"Invoice": str, "StockCode": str, "Description": str, "Country": str}
    sheets = pd.read_excel(RAW / "online_retail_II.xlsx", sheet_name=None, dtype=text)
    df = pd.concat(sheets.values(), ignore_index=True)
    df = df.rename(columns={"Customer ID": "CustomerID"})
    df.to_parquet(cached, index=False)
    return df


@dataclass
class CleaningLog:
    steps: list[tuple[str, int, int]] = field(default_factory=list)

    def add(self, step: str, before: pd.DataFrame, after: pd.DataFrame) -> None:
        self.steps.append((step, len(before), len(before) - len(after)))

    def to_frame(self) -> pd.DataFrame:
        return pd.DataFrame(self.steps, columns=["step", "rows_before", "rows_removed"])


def clean(df: pd.DataFrame) -> tuple[pd.DataFrame, CleaningLog]:
    """Keep completed product sales to identified customers. Every rule is logged with its row count."""
    log = CleaningLog()

    out = df.drop_duplicates()
    log.add("exact duplicate rows", df, out)

    nxt = out[~out["Invoice"].str.startswith("C")]
    log.add("cancellations (invoice starts with C)", out, nxt)
    out = nxt

    nxt = out[out["CustomerID"].notna()]
    log.add("no customer ID (guest checkout)", out, nxt)
    out = nxt

    code = out["StockCode"].str.upper()
    nxt = out[~code.isin({c.upper() for c in NON_PRODUCT_CODES}) & ~code.str.startswith("GIFT_")]
    log.add("non-product codes (postage, fees, adjustments)", out, nxt)
    out = nxt

    nxt = out[(out["Quantity"] > 0) & (out["Price"] > 0)]
    log.add("zero or negative quantity or price", out, nxt)
    out = nxt

    out = out.assign(
        CustomerID=out["CustomerID"].astype(int),
        Revenue=out["Quantity"] * out["Price"],
        InvoiceDay=out["InvoiceDate"].dt.normalize(),
    )
    return out.reset_index(drop=True), log


def rfm(sales: pd.DataFrame, as_of: pd.Timestamp) -> pd.DataFrame:
    """Recency (days since last order), frequency (orders) and monetary value (revenue) per customer."""
    window = sales[sales["InvoiceDate"] < as_of]
    g = window.groupby("CustomerID")
    out = pd.DataFrame({
        "recency_days": (as_of - g["InvoiceDate"].max()).dt.days,
        "frequency": g["Invoice"].nunique(),
        "monetary": g["Revenue"].sum(),
        "tenure_days": (as_of - g["InvoiceDate"].min()).dt.days,
        "distinct_products": g["StockCode"].nunique(),
        "avg_order_value": g["Revenue"].sum() / g["Invoice"].nunique(),
        "country_uk": g["Country"].agg(lambda s: s.mode().iat[0] == "United Kingdom").astype(int),
    })
    return out


def value_split(sales: pd.DataFrame, cutoff: pd.Timestamp, horizon_days: int = 182) -> pd.DataFrame:
    """Features from before the cutoff, target = revenue in the following `horizon_days` days.

    Customers who buy nothing in the horizon get a target of 0, so the model learns churn and spend together.
    """
    features = rfm(sales, cutoff)
    future = sales[(sales["InvoiceDate"] >= cutoff) & (sales["InvoiceDate"] < cutoff + pd.Timedelta(days=horizon_days))]
    target = future.groupby("CustomerID")["Revenue"].sum().rename("future_revenue")
    out = features.join(target).fillna({"future_revenue": 0.0})
    out["bought_again"] = (out["future_revenue"] > 0).astype(int)
    return out


def log1p_frame(df: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    return df.assign(**{c: np.log1p(df[c]) for c in cols})
