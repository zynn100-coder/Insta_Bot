import uuid, json, logging
from pathlib import Path
from config import MEDIA_DIR
from services.ocr_service import process_image_with_paddle
from services.gemini_service import analyze_with_gemini
from core.db import get_db, init_db

logger = logging.getLogger(__name__)

def process_image_pipeline(image_file):
    """
    Full image-processing pipeline:
    1. Save uploaded image
    2. Perform OCR
    3. Run Gemini analysis
    4. Save products to DB (cart)
    """
    init_db()

    # 1️⃣ Save uploaded image to media folder
    filename = f"upload_{uuid.uuid4().hex}.jpg"
    image_path = Path(MEDIA_DIR) / filename
    image_file.save(str(image_path))
    logger.info("Saved image to %s", image_path)

    # 2️⃣ OCR extraction
    try:
        texts = process_image_with_paddle(str(image_path))
    except Exception as e:
        logger.warning("OCR failed for %s: %s", image_path, e)
        texts = []

    combined_text = "\n".join(texts)
    logger.info("Extracted %d text lines", len(texts))

    # 3️⃣ Gemini analysis
    gemini_result = analyze_with_gemini(combined_text)
    products = gemini_result.get("identified_products", [])

    # 4️⃣ Store results in cart
    cart_id = save_cart(products)
    logger.info("Created cart %s with %d products", cart_id, len(products))

    return {
        "cart_id": cart_id,
        "products": products,
        "ocr_text": combined_text
    }


def save_cart(products):
    """Store a product list in the database as a cart entry."""
    db = get_db()
    cart_id = str(uuid.uuid4())
    db.execute(
        "INSERT INTO carts (id, products_json) VALUES (?, ?)",
        (cart_id, json.dumps(products))
    )
    db.commit()
    return cart_id
