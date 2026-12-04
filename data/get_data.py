"""Download the two public UCI datasets used in this project and check their checksums.

Run from the repository root:  python data/get_data.py

Both datasets are published by the UCI Machine Learning Repository under CC BY 4.0.
- Online Retail II (Chen, 2012): https://doi.org/10.24432/C5CG6D
- Bank Marketing (Moro, Rita and Cortez, 2014): https://doi.org/10.24432/C5K306
"""
from __future__ import annotations

import hashlib
import shutil
import urllib.request
import zipfile
from pathlib import Path

RAW = Path(__file__).resolve().parent / "raw"

SOURCES = {
    "online_retail_ii.zip": (
        "https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip",
        "572e36277c2390fbfde10664750731e0a86f55e33470d91919085f0408e67bfb",
    ),
    "bank_marketing.zip": (
        "https://archive.ics.uci.edu/static/public/222/bank+marketing.zip",
        "e0bf5f5de5b846e2f18e9d90606637267d46dfa260e0f17bb12e605db5efbeb4",
    ),
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def download(name: str) -> Path:
    url, expected = SOURCES[name]
    target = RAW / name
    if not target.exists():
        print(f"downloading {url}")
        with urllib.request.urlopen(url) as r, target.open("wb") as f:
            shutil.copyfileobj(r, f)
    actual = sha256(target)
    if actual != expected:
        raise RuntimeError(f"{name}: checksum {actual} does not match {expected}")
    return target


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)

    retail_zip = download("online_retail_ii.zip")
    with zipfile.ZipFile(retail_zip) as z:
        z.extract("online_retail_II.xlsx", RAW)

    bank_zip = download("bank_marketing.zip")
    with zipfile.ZipFile(bank_zip) as outer:
        outer.extract("bank-additional.zip", RAW)
    with zipfile.ZipFile(RAW / "bank-additional.zip") as inner:
        data = inner.read("bank-additional/bank-additional-full.csv")
    (RAW / "bank-additional-full.csv").write_bytes(data)
    (RAW / "bank-additional.zip").unlink()

    print("ready:", ", ".join(sorted(p.name for p in RAW.iterdir())))


if __name__ == "__main__":
    main()
