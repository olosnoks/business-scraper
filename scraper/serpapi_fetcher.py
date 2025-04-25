import requests

# TODO: Insert your SerpAPI key here
API_KEY = "ab59e76a18f1b78d1e6f32c0e2ab2d57d535849125b693cd8203cecc890e3801"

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
