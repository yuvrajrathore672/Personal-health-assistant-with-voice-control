from langchain.tools import tool
from database.db import create_table, insert_table, get_items


@tool
def save_note(note):
    "save a note for the user"
    insert_table("note",note)
    return "Note saved"


@tool
def add_reminder(task,time):
    "save the reminder and ask user for time if it is missing"
    insert_table("reminder",f"{task} at {time}")
    return 'reminder saved'

@tool 
def show_saved():
    "show all saved reminder and notes"
    rows = get_items()
    return "\n".join(f"{r['kind']}: {r['content']}" for r in rows) or "Nothing saved yet."
