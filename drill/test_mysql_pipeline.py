"""Integration checks use a connection-local temporary table, not your trades."""

from datetime import date
from decimal import Decimal
from pathlib import Path
import tempfile
import unittest

import pandas as pd
import pymysql

from clean_trades import clean_trades
from mysql_pipeline import COLUMNS, DIRECTORY, connect, database_rows, load_trades


def example_frame():
    return pd.DataFrame([
        ["TEST1", "2026-03-16", "WTI", 100, 70, "Example A"],
        ["TEST2", "09/06/2026", "BRENT", 200, 80, "Example B"],
    ], columns=COLUMNS)


class CleaningTests(unittest.TestCase):
    def test_filter_before_deduplication_and_keep_first_valid(self):
        rows = [
            ["A", "2026-01-01", " wti ", -5, 70, "Example"],
            ["A", "2026-01-01", "wti", 10, 70, "Example"],
            ["A", "2026-01-01", "WTI", 100, 70, "Example"],
            ["B", "2026-01-01", "BRENT", 20, "bad", "Example"],
            ["C", "2026-01-01", "BRENT", 0, 70, "Example"],
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "trades.csv"
            pd.DataFrame(rows, columns=COLUMNS).to_csv(path, index=False)
            result = clean_trades(path)
        self.assertEqual(result.trade_id.tolist(), ["A"])
        self.assertEqual(result.commodity.tolist(), ["WTI"])
        self.assertEqual(result.volume_bbl.tolist(), [10])
        self.assertEqual(result.notional.tolist(), [700])

    def test_dates_and_invalid_values(self):
        frame = example_frame()
        self.assertEqual(database_rows(frame)[1][1], date(2026, 6, 9))
        frame.loc[0, "trade_date"] = "2026-02-30"
        with self.assertRaises(ValueError):
            database_rows(frame)
        frame = example_frame()
        frame.loc[0, "trade_id"] = ""
        with self.assertRaises(ValueError):
            database_rows(frame)


class MySQLTests(unittest.TestCase):
    def setUp(self):
        self.connection = connect()
        self.addCleanup(self.connection.close)
        # A temporary table shadows the real table only on this connection.
        schema = (DIRECTORY / "schema.sql").read_text(encoding="utf-8")
        schema = schema.replace("CREATE TABLE IF NOT EXISTS", "CREATE TEMPORARY TABLE")
        with self.connection.cursor() as cursor:
            cursor.execute(schema)

    def stored_rows(self):
        with self.connection.cursor() as cursor:
            cursor.execute("SELECT * FROM oil_trades ORDER BY trade_id")
            return cursor.fetchall()

    def test_repeat_load_update_and_keep_absent_rows(self):
        frame = example_frame()
        load_trades(self.connection, frame)
        first = self.stored_rows()
        load_trades(self.connection, frame)
        self.assertEqual(self.stored_rows(), first)

        frame.loc[0, "volume_bbl"] = 150
        load_trades(self.connection, frame.iloc[:1])
        updated = self.stored_rows()
        self.assertEqual(len(updated), 2)
        self.assertEqual(updated[0][3], Decimal("150"))
        self.assertEqual(updated[0][6], Decimal("10500"))

    def test_database_error_rolls_back_whole_batch(self):
        frame = example_frame()
        load_trades(self.connection, frame)
        before = self.stored_rows()
        frame.loc[0, "volume_bbl"] = 500
        frame.loc[1, "counterparty"] = "X" * 256
        with self.assertRaises(pymysql.MySQLError):
            load_trades(self.connection, frame)
        self.assertEqual(self.stored_rows(), before)

    def test_complete_csv_repeat_load(self):
        frame = clean_trades()
        load_trades(self.connection, frame)
        first = self.stored_rows()
        self.assertEqual(len(first), len(frame))
        load_trades(self.connection, frame)
        self.assertEqual(self.stored_rows(), first)


if __name__ == "__main__":
    unittest.main(verbosity=2)
