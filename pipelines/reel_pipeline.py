import uuid, json, logging
from config import MEDIA_DIR
from services.ocr_service import process_image_with_paddle
from services.gemini_service import analyze_with_gemini
from services.price_service import find_prices_for_product_enhanced
from core.db import get_db, init_db
from pathlib import Path

logger = logging.getLogger(__name__)

def extract_frames_stub(video_path, out_dir: Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    return []

def build_cart_and_store_enhanced_from_products(products, reel_url=None):
    db = get_db()
    cart_id = str(uuid.uuid4())
    db.execute("INSERT INTO carts (id, products_json) VALUES (?, ?)", (cart_id, json.dumps(products)))
    db.commit()
    return cart_id

def process_reel_pipeline(reel_url):
    init_db()
    workdir = MEDIA_DIR / f"reel_{uuid.uuid4().hex}"
    workdir.mkdir(parents=True, exist_ok=True)
    frames = extract_frames_stub(None, workdir / "frames")
    texts = []
    for f in frames:
        texts.extend(process_image_with_paddle(str(f)))
    combined_text = "\n".join(texts)
    gemini_res = analyze_with_gemini(combined_text)
    products = gemini_res.get('identified_products', [])
    cart_id = build_cart_and_store_enhanced_from_products(products, reel_url)
    return {"cart_id": cart_id, "products": products}
