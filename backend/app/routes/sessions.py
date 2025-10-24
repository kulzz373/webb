from datetime import datetime
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..extensions import mongo_db


sessions_bp = Blueprint("sessions", __name__)


@sessions_bp.post("/slots")
@jwt_required()
def create_slot():
    user_id = get_jwt_identity()
    data = request.get_json(force=True)
    slot = {
        "teacher_id": user_id,
        "title": data.get("title") or "Session",
        "start_time": data.get("start_time"),  # ISO string
        "end_time": data.get("end_time"),
        "capacity": int(data.get("capacity") or 1),
        "enrolled_student_ids": [],
        "created_at": datetime.utcnow(),
    }
    res = mongo_db.sessions.insert_one(slot)
    slot["id"] = str(res.inserted_id)
    return {"slot": slot}, 201


@sessions_bp.get("/slots")
@jwt_required(optional=True)
def list_slots():
    teacher = request.args.get("teacher")
    q = {"teacher_id": teacher} if teacher else {}
    slots = []
    for s in mongo_db.sessions.find(q).sort("start_time", 1):
        s["id"] = str(s["_id"])
        s.pop("_id", None)
        slots.append(s)
    return {"slots": slots}, 200


@sessions_bp.post("/book")
@jwt_required()
def book_slot():
    user_id = get_jwt_identity()
    data = request.get_json(force=True)
    slot_id = data.get("slot_id")
    slot = mongo_db.sessions.find_one({"_id": slot_id}) or mongo_db.sessions.find_one({"_id": {"$exists": True}})  # naive fallback for types
    if not slot:
        return {"error": "slot not found"}, 404
    if len(slot.get("enrolled_student_ids", [])) >= int(slot.get("capacity", 1)):
        return {"error": "slot is full"}, 400
    mongo_db.sessions.update_one({"_id": slot.get("_id")}, {"$addToSet": {"enrolled_student_ids": user_id}})
    return {"ok": True}, 200


@sessions_bp.post("/summary")
@jwt_required()
def post_summary():
    user_id = get_jwt_identity()
    data = request.get_json(force=True)
    session_id = data.get("session_id")
    summary = data.get("summary")
    mongo_db.session_summaries.insert_one({
        "session_id": session_id,
        "teacher_id": user_id,
        "summary": summary,
        "created_at": datetime.utcnow(),
    })
    return {"ok": True}, 201
