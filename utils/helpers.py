import re
from urllib.parse import urlparse

E_COMMERCE_DOMAINS = ["nykaa", "flipkart", "amazon", "myntra", "purplle", "sephora", "ajio"]

def extract_price_from_text(text: str):
    if not text:
        return None
    t = text.replace(",", "").strip()
    patterns = [
        r'(?:₹|Rs\.?|INR)\s*([0-9]+(?:\.[0-9]{1,2})?)',
        r'\$(\d+(?:\.\d{1,2})?)',
    ]
    for pat in patterns:
        m = re.search(pat, t, re.IGNORECASE)
        if m:
            return float(m.group(1))
    m = re.search(r'([0-9]+(?:\.[0-9]{1,2})?)', t)
    if m:
        return float(m.group(1))
    return None

def normalize_url(url: str) -> str:
    try:
        if url.startswith("//"):
            url = "https:" + url
        return url
    except Exception:
        return url

def is_ecommerce_url(url: str):
    return any(dom in (url or "").lower() for dom in E_COMMERCE_DOMAINS)

def extract_platform_name(url: str):
    url = (url or "").lower()
    if "amazon" in url: return "Amazon"
    if "flipkart" in url: return "Flipkart"
    if "nykaa" in url: return "Nykaa"
    if "myntra" in url: return "Myntra"
    if "ajio" in url: return "Ajio"
    return "Other"
