from datetime import datetime
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..extensions import mongo_db, socketio


gamification_bp = Blueprint("gamification", __name__)


@gamification_bp.get("/me")
@jwt_required()
def my_progress():
    user_id = get_jwt_identity()
    user = mongo_db.users.find_one({"_id": mongo_db.users.find_one({"_id": {"$exists": True}})["_id"].__class__(user_id)}) or {}
    return {"xp": user.get("xp", 0), "badges": user.get("badges", [])}, 200


@gamification_bp.get("/leaderboard")
@jwt_required(optional=True)
def leaderboard():
    top = []
    for u in mongo_db.users.find({}, {"email": 1, "username": 1, "xp": 1}).sort("xp", -1).limit(25):
        top.append({"id": str(u.get("_id")), "username": u.get("username") or u.get("email"), "xp": u.get("xp", 0)})
    return {"leaderboard": top}, 200


@gamification_bp.post("/award")
@jwt_required()
def award():
    data = request.get_json(force=True)
    user_id = data.get("user_id") or get_jwt_identity()
    xp = int(data.get("xp", 0))
    badge = data.get("badge")

    update = {}
    if xp:
        update.setdefault("$inc", {}).update({"xp": xp})
    if badge:
        update.setdefault("$addToSet", {}).update({"badges": badge})
    if not update:
        return {"error": "no award"}, 400

    mongo_db.users.update_one({"_id": mongo_db.users.find_one({"_id": {"$exists": True}})["_id"].__class__(user_id)}, update)

    socketio.emit("xp:update", {"user_id": user_id, "xp": xp, "badge": badge})
    return {"ok": True}, 200
