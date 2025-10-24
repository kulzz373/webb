from flask import Blueprint
from flask_jwt_extended import jwt_required
from ..extensions import mongo_db


analytics_bp = Blueprint("analytics", __name__)


@analytics_bp.get("/engagement")
@jwt_required()
def engagement():
    users = mongo_db.users.count_documents({})
    sessions = mongo_db.sessions.count_documents({})
    messages = mongo_db.messages.count_documents({})
    return {"users": users, "sessions": sessions, "messages": messages}, 200
