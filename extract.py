# Extract step: downloads total assets for each company from the SEC.
# Saves each response exactly as it arrived, in data/raw/.

import time
from datetime import date
from pathlib import Path
from urllib.request import Request, urlopen

# The SEC identifies each company by a 10-digit number called a CIK
companies = {
    "apple": "0000320193",
    "microsoft": "0000789019",
    "walmart": "0000104169",
}

for name, cik in companies.items():
    url = f"https://data.sec.gov/api/xbrl/companyconcept/CIK{cik}/us-gaap/Assets.json"
    # The SEC asks for contact details; they're in contact.txt, which Git ignores
    request = Request(url, headers={"User-Agent": Path("contact.txt").read_text().strip()})
    data = urlopen(request).read()
    # Today's date in the name keeps each day's download as its own file
    Path(f"data/raw/{name}_assets_{date.today()}.json").write_bytes(data)
    print("Saved", name, len(data), "bytes")
    # Short pause so we don't send the SEC requests too quickly
    time.sleep(0.5)