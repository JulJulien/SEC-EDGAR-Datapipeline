import time
from datetime import date
from pathlib import Path
from urllib.request import Request, urlopen

companies = {
    "apple": "0000320193",
    "microsoft": "0000789019",
    "walmart": "0000104169",
}

for name, cik in companies.items():
    url = f"https://data.sec.gov/api/xbrl/companyconcept/CIK{cik}/us-gaap/Assets.json"
    request = Request(url, headers={"User-Agent": Path("contact.txt").read_text().strip()})
    data = urlopen(request).read()
    Path(f"data/raw/{name}_assets_{date.today()}.json").write_bytes(data)
    print("Saved", name, len(data), "bytes")
    time.sleep(0.5)