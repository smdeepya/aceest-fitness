from flask import Blueprint, request, jsonify
from database.db import get_connection

client_bp = Blueprint("clients", __name__)

@client_bp.route("/clients", methods=["GET"])
def get_clients():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT name FROM clients")
    data = [row[0] for row in cur.fetchall()]
    conn.close()
    return jsonify(data)

@client_bp.route("/clients", methods=["POST"])
def add_client():
    data = request.json
    name = data.get("name")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("INSERT OR IGNORE INTO clients (name, membership_status) VALUES (?,?)",
                (name, "Active"))

    conn.commit()
    conn.close()

    return jsonify({"message": f"{name} added"})