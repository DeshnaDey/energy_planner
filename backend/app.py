# backend/app.py

from flask import Flask
from flask_cors import CORS

# Import route blueprints
from backend.routes.prediction import prediction_bp
from backend.routes.surplus import surplus_bp
from backend.routes.p2p import p2p_bp


def create_app():
    app = Flask(__name__)
    CORS(app)  # allow frontend requests

    # Register routes
    app.register_blueprint(prediction_bp, url_prefix="/api")
    app.register_blueprint(surplus_bp, url_prefix="/api")
    app.register_blueprint(p2p_bp, url_prefix="/api")

    @app.route("/")
    def health_check():
        return {
            "status": "running",
            "service": "GridSight Backend"
        }

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
