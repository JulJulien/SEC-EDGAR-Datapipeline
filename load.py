# Load step: puts the raw SEC rows into DuckDB without cleaning them.
# Reads from data/raw/, writes the raw_assets table in data/finance.duckdb.

import json
import duckdb
import pandas as pd
from pathlib import Path

companies = ["apple", "microsoft", "walmart"]
tables = []

for name in companies:
    # File names end in the date, so the last one in order is the newest
    latest = sorted(Path("data/raw").glob(f"{name}_assets_*.json"))[-1]
    raw = json.loads(latest.read_text())
    # The rows are nested inside the JSON under units > USD
    df = pd.DataFrame(raw["units"]["USD"])
    # Label each row, because the SEC rows don't say which company they are
    df["company"] = name
    tables.append(df)

# Stack the three companies into one table
all_rows = pd.concat(tables)

con = duckdb.connect("data/finance.duckdb")
# REPLACE rebuilds the table each run, so running twice never doubles the rows
con.execute("CREATE OR REPLACE TABLE raw_assets AS SELECT * FROM all_rows")
# Quick check: how many rows loaded for each company
print(con.sql("SELECT company, COUNT(*) AS num_rows FROM raw_assets GROUP BY company"))
con.close()