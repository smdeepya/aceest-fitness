from flask import Flask
from database.db import init_db
from routes.auth import auth_bp
from routes.clients import client_bp
from routes.workouts import workout_bp
from routes.reports import report_bp


def create_app():
    app = Flask(__name__)

    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(client_bp)
    app.register_blueprint(workout_bp)
    app.register_blueprint(report_bp)

    # Initialize DB
    init_db()

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)