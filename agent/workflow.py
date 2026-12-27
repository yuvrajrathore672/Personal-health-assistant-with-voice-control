from langgraph.checkpoint.postgres import PostgresSaver
from db import connect_db

pool = connect_db()
checkpointer = PostgresSaver(pool)
checkpointer.setup()
