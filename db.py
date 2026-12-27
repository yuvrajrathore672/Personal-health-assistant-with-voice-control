from dotenv import load_dotenv
load_dotenv()
from psycopg_pool import ConnectionPool
import os

db_url = os.getenv('DATABASE_URL')

def connect_db():
    if not db_url:
        raise RuntimeError("Database url not found")
    return ConnectionPool(conninfo=db_url, min_size=1,max_size=5)



