import sqlite3
import os

DB_FILE = "businesses.sqlite3"

def init_db():
    print("[*] Initializing DB...")
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS businesses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            address TEXT,
            phone TEXT,
            website TEXT,
            website_type TEXT,
            category TEXT,
            zip_code TEXT
        );
    """)
    conn.commit()
    conn.close()

def save_business(business, zip_code):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()

    website = business.get("website")
    website_type = classify_website(website)

    cur.execute("""
        INSERT INTO businesses (name, address, phone, website, website_type, category, zip_code)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        business.get("title"),
        business.get("address"),
        business.get("phone"),
        website,
        website_type,
        business.get("type"),
        zip_code
    ))
    conn.commit()
    conn.close()

def classify_website(url):
    if not url:
        return "none"

    url = url.lower()
    SOCIAL_DOMAINS = [
        "facebook.com", "linkedin.com", "instagram.com",
        "twitter.com", "tiktok.com", "youtube.com"
    ]

    for domain in SOCIAL_DOMAINS:
        if domain in url:
            return "social"

    return "business"

    cur.execute("""
        INSERT INTO businesses (name, address, phone, website, category, zip_code)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        business.get("title"),
        business.get("address"),
        business.get("phone"),
        business.get("website"),
        business.get("type"),
        zip_code
    ))
    conn.commit()
    conn.close()
