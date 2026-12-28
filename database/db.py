from dotenv import load_dotenv
load_dotenv()
from psycopg_pool import ConnectionPool
from psycopg.rows import dict_row
import os

db_url = os.getenv('DATABASE_URL')

def connect_db():
    if not db_url:
        raise RuntimeError("Database url not found")
    return ConnectionPool(
        conninfo=db_url,
        min_size=1,
        max_size=5,
        max_idle=240,
        check=ConnectionPool.check_connection,  
        kwargs={"autocommit": True, "row_factory": dict_row, "prepare_threshold": None},
    )

pool = connect_db() 

def create_table():
    with pool.connection() as p:
        p.execute("CREATE TABLE IF NOT EXISTS items (id SERIAL PRIMARY KEY, kind TEXT, content TEXT)")

def insert_table(kind, content):
    with pool.connection() as p:
        p.execute("INSERT INTO items (kind, content) VALUES (%s, %s)", (kind, content))

def get_items():
    with pool.connection() as p:
        return p.execute("SELECT kind, content FROM items ORDER BY id").fetchall()

