import logging
logger = logging.getLogger(__name__)

def analyze_with_gemini(combined_text: str):
    if not combined_text:
        return {"identified_products": []}
    lines = [l.strip() for l in combined_text.split("\n") if l.strip()]
    products = []
    for l in lines[:6]:
        if any(k in l.lower() for k in ("cream","serum","oil","lotion","lipstick","gel","toner","shampoo")):
            products.append({
                "product_name": l[:120],
                "brand": "Unknown",
                "category": "beauty",
                "size_weight": "",
                "confidence_score": 0.6
            })
    return {"identified_products": products}
