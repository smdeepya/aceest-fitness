from fpdf import FPDF
from database.db import get_connection

def create_pdf(client_name):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM clients WHERE name=?", (client_name,))
    client = cur.fetchone()
    conn.close()

    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial","B",16)
    pdf.cell(0,10,f"ACEest Report - {client_name}",ln=True)

    pdf.set_font("Arial","",12)

    labels = ["ID","Name","Age","Height","Weight","Program","Calories","Target Weight","Target Adherence","Membership","End"]

    for i, label in enumerate(labels):
        pdf.cell(0,10,f"{label}: {client[i]}",ln=True)

    filename = f"{client_name}_report.pdf"
    pdf.output(filename)

    return filename