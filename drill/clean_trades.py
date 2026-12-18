"""Shared pandas cleaning for the console summary and MySQL loader."""

from pathlib import Path

import pandas as pd

DEFAULT_CSV = Path(__file__).resolve().parent / "oil_trades.csv"


def clean_trades(csv_path=DEFAULT_CSV):
    df = pd.read_csv(csv_path, dtype=str)
    df["commodity"] = df["commodity"].str.strip().str.upper()
    df["volume_bbl"] = pd.to_numeric(df["volume_bbl"], errors="coerce")
    df["price_usd"] = pd.to_numeric(df["price_usd"], errors="coerce")
    df = df.dropna(subset=["volume_bbl", "price_usd"])
    df = df[df["volume_bbl"] > 0].drop_duplicates("trade_id").copy()
    df["notional"] = df["volume_bbl"] * df["price_usd"]
    return df
