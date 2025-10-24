from datetime import datetime
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..extensions import mongo_db, socketio


messaging_bp = Blueprint("messaging", __name__)


@messaging_bp.get("")
@jwt_required()
def list_messages():
    conversation_id = request.args.get("conversation_id")
    messages = []
    for m in mongo_db.messages.find({"conversation_id": conversation_id}).sort("created_at", 1):
        m["id"] = str(m["_id"])
        m.pop("_id", None)
        messages.append(m)
    return {"messages": messages}, 200


@messaging_bp.post("")
@jwt_required()
def send_message():
    user_id = get_jwt_identity()
    data = request.get_json(force=True)
    conversation_id = data.get("conversation_id")
    body = data.get("body")
    doc = {
        "conversation_id": conversation_id,
        "sender_id": user_id,
        "body": body,
        "created_at": datetime.utcnow(),
    }
    res = mongo_db.messages.insert_one(doc)

    # Broadcast via Socket.IO to room
    socketio.emit("message:new", {
        "id": str(res.inserted_id),
        "conversation_id": conversation_id,
        "sender_id": user_id,
        "body": body,
    }, room=f"conv:{conversation_id}")

    return {"id": str(res.inserted_id)}, 201


# Simple event handlers
@socketio.on("join")
def on_join(data):
    room = data.get("room")
    if room:
        from flask_socketio import join_room
        join_room(room)


@socketio.on("leave")
def on_leave(data):
    room = data.get("room")
    if room:
        from flask_socketio import leave_room
        leave_room(room)
