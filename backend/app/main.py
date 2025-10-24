import os
from flask import Flask
from .config import DevConfig
from .extensions import jwt, cors, socketio, mongo_client, mongo_db
from pymongo import MongoClient


def create_app(config_object: type = DevConfig) -> Flask:
    app = Flask(__name__)
    app.config.from_object(config_object)

    # Init extensions
    jwt.init_app(app)
    cors.init_app(app, resources={r"/api/*": {"origins": app.config["CORS_ORIGINS"], "supports_credentials": True}})
    socketio.init_app(app, cors_allowed_origins=app.config["SOCKET_CORS_ALLOWED_ORIGINS"]) 

    # Mongo connection
    global mongo_client, mongo_db
    mongo_client = MongoClient(app.config["MONGO_URI"])  # type: ignore
    mongo_db = mongo_client.get_default_database()

    # Ensure indexes
    _ensure_indexes()

    # Register blueprints
    from .routes import register_blueprints
    register_blueprints(app)

    @app.get("/api/health")
    def health():
        return {"status": "ok"}, 200

    return app


def _ensure_indexes() -> None:
    if mongo_db is None:
        return
    # Users: unique email
    mongo_db.users.create_index("email", unique=True)
    mongo_db.users.create_index("username", unique=True, sparse=True)
    # Sessions: indexing by teacher and time
    mongo_db.sessions.create_index([("teacher_id", 1), ("start_time", 1)])
    # Messages by conversation id and time
    mongo_db.messages.create_index([("conversation_id", 1), ("created_at", 1)])


# Expose socketio to wsgi/runner
from .extensions import socketio  # noqa: E402  
