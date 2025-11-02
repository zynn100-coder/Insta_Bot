from config import USE_PADDLE
import logging

logger = logging.getLogger(__name__)

try:
    if USE_PADDLE:
        from paddleocr import PaddleOCR
        _ocr = PaddleOCR(use_angle_cls=True, lang="en", drop_score=0.3)
    else:
        _ocr = None
except Exception:
    _ocr = None

def process_image_with_paddle(image_path: str):
    if _ocr is None:
        raise RuntimeError("PaddleOCR not available (set USE_PADDLE=1)")
    res = _ocr.ocr(str(image_path), cls=True)
    texts = []
    for page in res:
        for line in page:
            texts.append(line[1][0])
    return texts
