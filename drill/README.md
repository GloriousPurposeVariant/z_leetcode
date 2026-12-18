# Local MySQL practice

Run commands from `C:\Users\Abhin\Documents\z_leet` with `.venv` activated.
Docker Desktop must be running.

## Set up and load

```powershell
python .\drill\setup_mysql.py
```

This installs the Python dependencies, generates `drill/.env` if absent,
starts MySQL 8.4 in Docker, creates the database/table, and loads the cleaned
CSV. You can rerun setup: it reuses the credentials, container, and data volume.
The original `02_top_three_counterparties.sql` is your exercise; setup does not
edit or execute it.

## Reload after editing the CSV

```powershell
python .\drill\03_load_mysql.py
```

For another CSV with the same columns:

```powershell
python .\drill\03_load_mysql.py --csv .\drill\another_file.csv
```

Cleaning uses the same pandas function as `01_clean_trade.py`: normalize
commodity names, convert volume/price to numbers, remove missing numeric
values, keep positive volumes, and keep the first remaining occurrence of
each trade ID. It does not choose the largest duplicate.

The loader converts `YYYY-MM-DD` and `DD/MM/YYYY` dates to MySQL DATE values.
Other missing required fields or invalid dates fail the load instead of
silently omitting additional records. Numeric database values allow up to six
decimal places and fourteen integer digits.

`trade_id` is the primary key. The loader uses `INSERT ... ON DUPLICATE KEY
UPDATE`: a new ID is inserted; an existing ID has its fields replaced by the
incoming cleaned row. Repeating the same CSV leaves the stored data unchanged.
It never adds the incoming volume to the old volume. A corrected trade in a
later load updates the existing row. The load commits as one transaction;
database errors roll back the whole batch.

This is an upsert, not a full CSV snapshot replacement: trades absent from a
later CSV, or removed by cleaning, remain in the database. To correct an
existing ID, update the first valid occurrence in the CSV. Appending a second
occurrence does not override the first.

MySQL calculates `notional` from volume and price as an exact DECIMAL generated
column, including whenever an existing trade changes.

## Run your own SQL

Edit `drill/02_top_three_counterparties.sql`, save it, then run:

```powershell
python .\drill\04_run_sql.py
```

The runner sends your SQL to MySQL and prints the returned columns and rows.
SQL errors are displayed without modifying your query. The current exercise
is incomplete, so it will produce a syntax error until you complete it.

To run a different file:

```powershell
python .\drill\04_run_sql.py .\drill\my_query.sql
```

Use one SELECT query per file (a WITH/CTE query counts as one). The runner
starts a read-only transaction for query practice. SQL column names match
`schema.sql`: `trade_id`, `trade_date`, `commodity`, `volume_bbl`, `price_usd`,
`counterparty`, and `notional`.

For a GUI SQL client, use:

| Setting | Value |
| --- | --- |
| Host | `127.0.0.1` |
| Port | `3307` |
| Database | `oil_trading` |
| Table | `oil_trades` |
| User | `oil_loader` |
| Password | `MYSQL_PASSWORD` in `drill/.env` |

Credentials are local to this practice database. `.env` is ignored by Git.
Keep the existing `.env`: changing its passwords alone does not change the
passwords inside an already initialized MySQL data volume.

## Stop and restart

```powershell
docker compose -f .\drill\compose.yaml stop
docker compose -f .\drill\compose.yaml up -d --wait
```

The named Docker volume preserves database contents across container restarts.

## Verify the loader

```powershell
python .\drill\test_mysql_pipeline.py
```

Checks cover cleaning, date parsing, repeat loads, updates, retained absent
rows, and transaction rollback. Database tests use connection-local temporary
tables and do not change the loaded practice trades.
