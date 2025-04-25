SOCIAL_DOMAINS = [
    "facebook.",
    "instagram.",
    "linkedin.",
    "x.",
    "tiktok.",
    "youtube."
]

def is_social_link(url):
    if not url:
        return True
    return any(domain in url.lower() for domain in SOCIAL_DOMAINS)

from storage.db import classify_website

def filter_missing_websites(results):
    return [r for r in results if classify_website(r.get("website")) in ("none", "social")]

