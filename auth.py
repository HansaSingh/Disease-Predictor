# auth.py
from db import c, conn

def login(username, password):
    c.execute("SELECT id FROM users WHERE username=? AND password=?", (username, password))
    result = c.fetchone()
    return result[0] if result else None

def signup(username, password):
    try:
        c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        return c.lastrowid
    except Exception:
        return None
