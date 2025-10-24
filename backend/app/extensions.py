from flask_jwt_extended import JWTManager
from flask_cors import CORS
from flask_socketio import SocketIO
from pymongo import MongoClient

jwt = JWTManager()
cors = CORS()
socketio = SocketIO(async_mode="eventlet", cors_allowed_origins=[], logger=False, engineio_logger=False)

# We keep a global client and db handle for simplicity
mongo_client: MongoClient | None = None
mongo_db = None
