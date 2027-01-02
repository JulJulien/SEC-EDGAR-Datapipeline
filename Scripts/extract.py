# Extract step: downloads revenue and net income for each company from the SEC.
# Saves each response exactly as it arrived, in data/raw/.

import time
from datetime import date
from pathlib import Path
from urllib.request import Request, urlopen

# The SEC identifies each company by a 10-digit number called a CIK
companies = {
    "ge": "0000040545",
    "rtx": "0000101829",
    "boeing": "0000012927",
    "lockheed": "0000936468",
}

# Two revenue names, because RTX switched from one to the other
metrics = [
    "Revenues",
    "RevenueFromContractWithCustomerExcludingAssessedTax",
    "NetIncomeLoss",
]

# The SEC asks for contact details; they're in contact.txt, which Git ignores
headers = {"User-Agent": Path("contact.txt").read_text().strip()}

for name, cik in companies.items():
    for metric in metrics:
        url = f"https://data.sec.gov/api/xbrl/companyconcept/CIK{cik}/us-gaap/{metric}.json"
        data = urlopen(Request(url, headers=headers)).read()
        # Today's date in the name keeps each day's download as its own file
        Path(f"data/raw/{name}_{metric}_{date.today()}.json").write_bytes(data)
        print("Saved", name, metric)
        # Short pause so we don't send the SEC requests too quickly
        time.sleep(0.5)