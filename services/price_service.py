import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor
from utils.helpers import extract_price_from_text, normalize_url, is_ecommerce_url
import logging
logger = logging.getLogger(__name__)

def enhanced_duckduckgo_search(query, max_results=6, timeout=8):
    try:
        url = f"https://duckduckgo.com/html/?q={query}"
        headers = {"User-Agent": "Mozilla/5.0"}
        r = requests.get(url, headers=headers, timeout=timeout)
        soup = BeautifulSoup(r.text, "html.parser")
        results = []
        for a in soup.select(".result__a"):
            href = a.get('href') or ''
            if is_ecommerce_url(href):
                results.append(normalize_url(href))
            if len(results) >= max_results:
                break
        return list(dict.fromkeys(results))
    except Exception as e:
        logger.warning("DDG search failed: %s", e)
        return []

def enhanced_price_extraction(url, timeout=10):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        r = requests.get(url, headers=headers, timeout=timeout)
        price = extract_price_from_text(r.text)
        if price:
            return {"source_url": url, "price": price, "currency": "INR"}
    except Exception as e:
        logger.debug("Price extraction failed: %s", e)
    return None

def find_prices_for_product_enhanced(product_name, brand=None, max_results=6, workers=4):
    if not product_name:
        return []
    query = f"{brand or ''} {product_name}".strip()
    urls = enhanced_duckduckgo_search(query, max_results)
    results = []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futures = [ex.submit(enhanced_price_extraction, u) for u in urls]
        for f in futures:
            res = f.result()
            if res:
                results.append(res)
    results.sort(key=lambda x: x['price'])
    return results
