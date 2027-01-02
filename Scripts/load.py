# Load step: puts the raw SEC rows into DuckDB without cleaning them.
# Reads from data/raw/, writes the raw_financials table in data/finance.duckdb.

import json
import duckdb
import pandas as pd
from pathlib import Path

companies = ["ge", "rtx", "boeing", "lockheed"]
metrics = [
    "Revenues",
    "RevenueFromContractWithCustomerExcludingAssessedTax",
    "NetIncomeLoss",
]
tables = []

for name in companies:
    for metric in metrics:
        # File names end in the date, so the last one in order is the newest
        latest = sorted(Path("data/raw").glob(f"{name}_{metric}_*.json"))[-1]
        raw = json.loads(latest.read_text())
        df = pd.DataFrame(raw["units"]["USD"])
        # Label each row, because the SEC rows don't say what they belong to
        df["company"] = name
        df["metric"] = metric
        tables.append(df)

all_rows = pd.concat(tables)

con = duckdb.connect("data/finance.duckdb")
# REPLACE rebuilds the table each run, so running twice never doubles the rows
con.execute("CREATE OR REPLACE TABLE raw_financials AS SELECT * FROM all_rows")
print(con.sql("SELECT company, COUNT(*) AS num_rows FROM raw_financials GROUP BY company ORDER BY company"))
con.close()