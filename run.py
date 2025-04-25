from scraper.serpapi_fetcher import fetch_businesses_for_zip
from filters.website_filter import filter_missing_websites
from storage.db import init_db, save_business

def main():
    init_db()
    with open("zip_codes.txt") as f:
        zip_codes = [line.strip() for line in f.readlines() if line.strip()]

    for zip_code in zip_codes:
        print(f"[*] Fetching businesses for ZIP: {zip_code}")
        raw_results = fetch_businesses_for_zip(zip_code)
        filtered = filter_missing_websites(raw_results)

        for business in filtered:
            save_business(business, zip_code)

    print("[+] Done.")

if __name__ == "__main__":
    main()
