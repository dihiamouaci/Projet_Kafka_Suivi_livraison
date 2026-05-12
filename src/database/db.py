import os
import time
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()

def get_connection(retries: int = 10, delay: float = 2.0):
    last_error = None
    for _ in range(retries):
        try:
            return psycopg2.connect(
                host=os.getenv("DATABASE_HOST", "localhost"),
                port=os.getenv("DATABASE_PORT", "5432"),
                dbname=os.getenv("DATABASE_NAME", "deliveries"),
                user=os.getenv("DATABASE_USER", "admin"),
                password=os.getenv("DATABASE_PASSWORD", "admin"),
                cursor_factory=RealDictCursor,
            )
        except Exception as exc:
            last_error = exc
            time.sleep(delay)
    raise last_error
