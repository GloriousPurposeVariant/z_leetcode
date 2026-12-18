"""Execute one SQL query from your exercise file and display its results."""

import argparse
from pathlib import Path

import pandas as pd
import pymysql

from mysql_pipeline import DIRECTORY, connect


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path,
                        default=DIRECTORY / "02_top_three_counterparties.sql")
    args = parser.parse_args()
    sql = args.file.read_text(encoding="utf-8-sig")
    try:
        with connect() as connection:
            # Start a read-only transaction for SELECT practice.
            with connection.cursor() as cursor:
                cursor.execute("START TRANSACTION READ ONLY")
                cursor.execute(sql)
                if cursor.description:
                    rows = cursor.fetchall()
                    result = pd.DataFrame(rows, columns=[col[0] for col in cursor.description])
                    print(result.to_string(index=False) if rows else "No rows returned.")
                    print(f"\n{len(rows)} row(s)")
            connection.rollback()
    except pymysql.MySQLError as error:
        print(f"MySQL error {error.args[0]}: {error.args[1]}")
        raise SystemExit(1) from None


if __name__ == "__main__":
    main()
