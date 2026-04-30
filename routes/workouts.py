from flask import Blueprint, request, jsonify
from database.db import get_connection

workout_bp = Blueprint("workouts", __name__)

@workout_bp.route("/workouts/<client>", methods=["GET"])
def get_workouts(client):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT date, workout_type, duration_min, notes FROM workouts WHERE client_name=?", (client,))
    rows = cur.fetchall()
    conn.close()

    return jsonify(rows)

@workout_bp.route("/workouts", methods=["POST"])
def add_workout():
    data = request.json

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO workouts (client_name, date, workout_type, duration_min, notes)
        VALUES (?,?,?,?,?)
    """, (
        data["client"],
        data["date"],
        data["type"],
        data["duration"],
        data["notes"]
    ))

    conn.commit()
    conn.close()

    return jsonify({"message": "Workout added"})

@app.route("/workout/<name>")
def workout(name):
    return {"workout_plan": f"{name} should do 30 mins cardio"}