import json
import pandas as pd
from pathlib import Path

latest = sorted(Path("data/raw").glob("apple_assets_*.json"))[-1]
raw = json.loads(latest.read_text())
df = pd.DataFrame(raw["units"]["USD"])

print(df.shape)
print(df[["end", "val", "form", "filed"]].tail(10))

clean = (
    df.sort_values("filed")
      .drop_duplicates("end", keep="last")
      .sort_values("end")
)

print("Before:", len(df), "After:", len(clean))
print(clean[["end", "val", "form", "filed"]].tail(10))

clean.to_csv("data/clean/apple_assets.csv", index=False)
print("Saved clean file")