from flask import Blueprint, jsonify
from database.db import get_connection
from services.program_service import generate_program
from services.pdf_service import create_pdf

report_bp = Blueprint("reports", __name__)

@report_bp.route("/program/<client>", methods=["GET"])
def generate_client_program(client):
    program = generate_program()

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE clients SET program=? WHERE name=?", (program, client))
    conn.commit()
    conn.close()

    return jsonify({"program": program})


@report_bp.route("/report/<client>", methods=["GET"])
def generate_pdf_report(client):
    filename = create_pdf(client)
    return jsonify({"file": filename})