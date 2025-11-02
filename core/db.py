import sqlite3
from flask import g
from pathlib import Path
from config import DATABASE
import logging

logger = logging.getLogger(__name__)

def get_db():
    if not hasattr(g, "db"):
        Path(DATABASE).parent.mkdir(parents=True, exist_ok=True)
        g.db = sqlite3.connect(DATABASE, check_same_thread=False)
        g.db.row_factory = sqlite3.Row
    return g.db

def close_db(e=None):
    db = getattr(g, "db", None)
    if db is not None:
        db.close()

def init_db(schema_path=None):
    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()
    if not schema_path:
        schema_path = Path(__file__).parent.parent / "schema.sql"
    try:
        with open(schema_path, "r", encoding="utf-8") as f:
            cur.executescript(f.read())
        conn.commit()
        logger.info("Initialized DB at %s", DATABASE)
    finally:
        conn.close()
