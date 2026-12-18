"""Load the cleaned CSV into MySQL without duplicating trade IDs."""

import argparse

from clean_trades import DEFAULT_CSV, clean_trades
from mysql_pipeline import DIRECTORY, connect, load_trades


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=str, default=str(DEFAULT_CSV))
    args = parser.parse_args()
    df = clean_trades(args.csv)

    with connect() as connection:
        # Schema DDL is separate: MySQL implicitly commits CREATE TABLE.
        with connection.cursor() as cursor:
            cursor.execute((DIRECTORY / "schema.sql").read_text(encoding="utf-8"))
        processed = load_trades(connection, df)
        with connection.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) FROM oil_trades")
            stored = cursor.fetchone()[0]
        print(f"Loaded {processed} cleaned trades (inserted or updated by trade_id).")
        print(f"MySQL oil_trading.oil_trades now contains {stored} rows.")


if __name__ == "__main__":
    main()
