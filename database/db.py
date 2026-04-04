import sqlite3

from config import Config

def get_connection():
    return sqlite3.connect(Config.DATABASE)

def init_db():
    conn = get_connection()
    cur = conn.cursor()

    with open("models/schema.sql", "r") as f:
        cur.executescript(f.read())

    # Default admin
    cur.execute("SELECT * FROM users WHERE username='admin'")
    if not cur.fetchone():
        cur.execute("INSERT INTO users VALUES ('admin','admin','Admin')")

    conn.commit()
    conn.close()