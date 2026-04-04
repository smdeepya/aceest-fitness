import uuid
import os

from services.pdf_service import create_pdf
from database.db import get_connection, init_db


def setup_function():
    if os.path.exists("aceest_fitness.db"):
        os.remove("aceest_fitness.db")

    init_db()


def test_pdf_creation():
    conn = get_connection()
    cur = conn.cursor()

    unique_name = "John_" + str(uuid.uuid4())

    cur.execute("INSERT INTO clients (name) VALUES (?)", (unique_name,))
    conn.commit()

    filename = create_pdf(unique_name)

    assert filename.endswith(".pdf")