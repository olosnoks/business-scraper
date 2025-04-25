import requests

# TODO: Insert your SerpAPI key here
API_KEY = "getYourOwnAPIKey"

def fetch_businesses_for_zip(zip_code):
    url = "https://serpapi.com/search.json"
    params = {
        "engine": "google_maps",
        "type": "search",
        "q": f"businesses in {zip_code}",
        "api_key": API_KEY
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        return data.get("local_results", [])
    except Exception as e:
        print(f"[!] Failed to fetch data for {zip_code}: {e}")
        return []
