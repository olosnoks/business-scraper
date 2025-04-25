# 📍 Local Business Scraper (No Website Detection)

This project scrapes Google Maps listings using the SerpAPI to identify local businesses in specific ZIP codes that either:
- Do not have a website listed
- OR only list a social media profile (Facebook, Instagram, LinkedIn, etc.) as their website

It's designed for lead generation and outreach, helping find businesses that may benefit from having a professional website.

---

## 🔧 Features
- Searches Google Maps for businesses by ZIP code
- Filters out entries with real websites
- Keeps businesses with:
  - No website
  - Facebook, Instagram, LinkedIn, TikTok, etc.
- Saves all results to a local SQLite database
- Dockerized for easy deployment and team use

---

## 📁 Project Structure
```bash
business-scraper/
├── zip_codes.txt              # ZIP code input list
├── run.py                     # Main orchestrator script
├── scraper/                   # SerpAPI logic
├── filters/                   # Website filtering logic
├── storage/                   # SQLite storage handlers
├── docker/                    # Dockerfile for container build
├── docker-compose.yml         # Optional container orchestrator
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

---

## ✨ How It Works
1. You provide a list of ZIP codes https://www.freemaptools.com/find-zip-codes-inside-radius.htm
3. The app fetches businesses from Google Maps via SerpAPI
4. It filters out:
   - Real websites
   - Keeps entries with no site or social links
5. Results are saved to a local SQLite database

---

## ⚡ Setup Guide

### 1. Clone the Repository
```bash
git clone git@github.com:olosnoks/business-scraper.git
cd business-scraper
```

### 2. Add ZIP Codes
Edit `zip_codes.txt` and insert one ZIP code per line:
```
60647
10001
94110
```

### 3. Add Your SerpAPI Key
Open `scraper/serpapi_fetcher.py` and replace:
```python
API_KEY = "YOUR_SERPAPI_KEY"  # TODO: Add your key here
```
with your real key from [serpapi.com](https://serpapi.com/manage-api-key)

### 4. Build the Docker Image
From the root project directory:
```bash
./build.sh
```

### 5. Run the Scraper
```bash
./run.sh
```

This will generate or update `businesses.sqlite3` with your results.

---

## 🔍 Viewing Results

### Option 1: SQLite CLI
```bash
sqlite3 businesses.sqlite3
SELECT * FROM businesses LIMIT 10;
```

### Option 2: GUI (Recommended)
Download [DB Browser for SQLite](https://sqlitebrowser.org/) to visually explore the data.

---

## ⚖️ Filtering Logic
The app filters listings using this logic:
```python
# Pass if no website
if website is None:
    return True

# Pass if website is a social media profile
if website contains any of ["facebook.com", "instagram.com", "linkedin.com", "twitter.com"]:
    return True

# Otherwise, it's a real website
return False
```

---

## 📚 License
Provided as-is for internal use. Respect Google and SerpAPI rate limits and ToS.
