from dotenv import load_dotenv
load_dotenv()
import psycopg
import os

db_url = os.getenv('DATABASE_URL')

def connect_db():
    if not db_url:
        raise RuntimeError("Database url not found")
    return psycopg.connect(db_url)


