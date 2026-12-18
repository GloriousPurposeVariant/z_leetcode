"""Read local connection settings and load cleaned pandas rows transactionally."""

from datetime import datetime
from decimal import Decimal
import os
from pathlib import Path

from dotenv import load_dotenv
import pandas as pd
import pymysql

DIRECTORY = Path(__file__).resolve().parent
COLUMNS = ["trade_id", "trade_date", "commodity", "volume_bbl", "price_usd", "counterparty"]

# Incoming values replace old values; volumes are never added on a rerun.
UPSERT_SQL = """
INSERT INTO oil_trades
    (trade_id, trade_date, commodity, volume_bbl, price_usd, counterparty)
VALUES (%s, %s, %s, %s, %s, %s) AS incoming
ON DUPLICATE KEY UPDATE
    trade_date = incoming.trade_date,
    commodity = incoming.commodity,
    volume_bbl = incoming.volume_bbl,
    price_usd = incoming.price_usd,
    counterparty = incoming.counterparty
"""


def connect():
    load_dotenv(DIRECTORY / ".env")
    if not os.environ.get("MYSQL_PASSWORD"):
        raise ValueError("Missing MYSQL_PASSWORD. Run python drill/setup_mysql.py first.")
    return pymysql.connect(
        host=os.getenv("MYSQL_HOST", "127.0.0.1"),
        port=int(os.getenv("MYSQL_PORT", "3307")),
        user=os.getenv("MYSQL_USER", "oil_loader"),
        password=os.environ["MYSQL_PASSWORD"],
        database=os.getenv("MYSQL_DATABASE", "oil_trading"),
        charset="utf8mb4",
        autocommit=False,
        connect_timeout=10,
        sql_mode="STRICT_TRANS_TABLES,NO_ZERO_DATE,NO_ZERO_IN_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION",
    )


def database_rows(df):
    """Validate before writing, including the CSV's two explicit date formats."""
    rows = []
    for values in df[COLUMNS].itertuples(index=False, name=None):
        trade_id, date_text, commodity, volume, price, counterparty = values
        if any(pd.isna(value) for value in values):
            raise ValueError(f"Missing required field in trade {trade_id!r}")
        if any(not str(value).strip() for value in (trade_id, commodity, counterparty)):
            raise ValueError(f"Blank required field in trade {trade_id!r}")
        date_text = str(date_text).strip()
        date_format = "%d/%m/%Y" if "/" in date_text else "%Y-%m-%d"
        trade_date = datetime.strptime(date_text, date_format).date()
        volume, price = Decimal(str(volume)), Decimal(str(price))
        for number in (volume, price):
            if not number.is_finite() or abs(number) >= Decimal("1e14"):
                raise ValueError(f"Invalid numeric value in trade {trade_id!r}")
            if number != number.quantize(Decimal("0.000001")):
                raise ValueError(f"More than six decimal places in trade {trade_id!r}")
        rows.append((trade_id, trade_date, commodity, volume, price, counterparty))
    return rows


def load_trades(connection, df):
    rows = database_rows(df)
    try:
        with connection.cursor() as cursor:
            cursor.executemany(UPSERT_SQL, rows)
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    return len(rows)
