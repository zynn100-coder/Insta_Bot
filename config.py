import os
from pathlib import Path

DATABASE = os.getenv("DATABASE_PATH", "data/users.db")
MEDIA_DIR = Path(os.getenv("MEDIA_DIR", "media"))
MEDIA_DIR.mkdir(parents=True, exist_ok=True)

PUBLIC_BASE_URL = os.getenv("PUBLIC_BASE_URL", "http://localhost:5000")
PAGE_ACCESS_TOKEN = os.getenv("PAGE_ACCESS_TOKEN", "")
VERIFY_TOKEN = os.getenv("INSTAGRAM_VERIFY_TOKEN", "testtoken")

# Zoho (set via environment)
ZOHO_CLIENT_ID = os.getenv("ZOHO_CLIENT_ID", "")
ZOHO_CLIENT_SECRET = os.getenv("ZOHO_CLIENT_SECRET", "")
ZOHO_REFRESH_TOKEN = os.getenv("ZOHO_REFRESH_TOKEN", "")
ZOHO_BASE_DOMAIN = os.getenv("ZOHO_BASE_DOMAIN", "zohoapis.in")
ZOHO_BASE_URL = f"https://{ZOHO_BASE_DOMAIN}"

# Flags
USE_PADDLE = os.getenv("USE_PADDLE", "0") == "1"
USE_BOTO3 = os.getenv("USE_BOTO3", "0") == "1"

# Gemini / Generative AI
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL_NAME = os.getenv("GEMINI_MODEL_NAME", "gemini-2.0-flash")
