import sqlite3
from contextlib import contextmanager

DB_PATH = "agenda.db"

@contextmanager
def conectar():
    conn = sqlite3.connect(DB_PATH)
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()
