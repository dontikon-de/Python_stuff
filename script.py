import requests
import os
import csv
from dotenv import load_dotenv
load_dotenv()

POLYGON_API_KEY = os.getenv("POLYGON_API_KEY")

url = f'https://api.massive.com/v3/reference/tickers?market=stocks&active=true&order=asc&limit=1000&sort=ticker&apiKey={POLYGON_API_KEY}'
response = requests.get(url)
tickers = []

data = response.json()

for ticker in data['results']:
    tickers.append(ticker)

print(len(tickers))

example = {
    'ticker': 'BAMG', 'name': 'Brookstone Growth Stock ETF', 'market': 'stocks',
    'locale': 'us', 'primary_exchange': 'BATS', 'type': 'ETF', 'active': True,
    'currency_name': 'usd', 'composite_figi': 'BBG01JG4JRS1', 'share_class_figi': 'BBG01JG4JSN4',
    'last_updated_utc': '2026-02-05T07:06:40.509100508Z'
}

file_name = 'tickers.csv'
if tickers:
    # 1. Extract the headers from the first dictionary in the list
    headers = tickers[0].keys()

    # 2. Open the file once
    with open(file_name, mode='w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=headers)

        # 3. Write the header
        writer.writeheader()

        # 4. Write all 1000 rows in one go (or loop through them)
        writer.writerows(tickers)

    print(f"Done! 1000 entries written to {file_name}")
else:
    print("The ticker list is empty.")
