import json
import pandas as pd
from pathlib import Path

companies = ["apple", "microsoft", "walmart"]
tables = []

for name in companies:
    latest = sorted(Path("data/raw").glob(f"{name}_assets_*.json"))[-1]
    raw = json.loads(latest.read_text())
    df = pd.DataFrame(raw["units"]["USD"])
    df["company"] = name
    tables.append(df)

clean = (
    pd.concat(tables)
      .sort_values("filed")
      .drop_duplicates(["company", "end"], keep="last")
      .sort_values(["company", "end"])
)

clean.to_csv("data/clean/assets.csv", index=False)
print(clean.groupby("company").size())