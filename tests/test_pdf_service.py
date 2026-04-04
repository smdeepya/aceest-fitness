from services.pdf_service import create_pdf
from database.db import get_connection

def test_pdf_creation():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("INSERT INTO clients (name) VALUES ('John')")
    conn.commit()

    filename = create_pdf("John")

    assert filename.endswith(".pdf")