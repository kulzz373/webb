from datetime import datetime
from flask import Blueprint, request
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from ..extensions import mongo_db
from ..utils.mongo import to_object_id
from werkzeug.security import generate_password_hash, check_password_hash


auth_bp = Blueprint("auth", __name__)


@auth_bp.post("/register")
def register():
    data = request.get_json(force=True)
    email = (data.get("email") or "").strip().lower()
    password = (data.get("password") or "").strip()
    role = data.get("role") or "learner"
    username = (data.get("username") or "").strip().lower() or None
    skills = data.get("skills") or []

    if not email or not password:
        return {"error": "email and password are required"}, 400

    if mongo_db.users.find_one({"email": email}):
        return {"error": "email already registered"}, 409

    user_doc = {
        "email": email,
        "username": username,
        "password_hash": generate_password_hash(password),
        "role": role,
        "skills": skills,
        "xp": 0,
        "badges": [],
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
        "assessments": {"teacher": None, "student": None},
        "subscriptions": {"advanced_unlocked": False},
    }
    res = mongo_db.users.insert_one(user_doc)

    token = create_access_token(identity=str(res.inserted_id), additional_claims={"role": role})
    return {"accessToken": token, "user": _public_user(user_doc, str(res.inserted_id))}, 201


@auth_bp.post("/login")
def login():
    data = request.get_json(force=True)
    email = (data.get("email") or "").strip().lower()
    password = (data.get("password") or "").strip()

    user = mongo_db.users.find_one({"email": email})
    if not user or not check_password_hash(user.get("password_hash", ""), password):
        return {"error": "invalid credentials"}, 401

    token = create_access_token(identity=str(user["_id"]), additional_claims={"role": user.get("role")})
    return {"accessToken": token, "user": _public_user(user, str(user["_id"]))}, 200


@auth_bp.get("/me")
@jwt_required()
def me():
    user_id = get_jwt_identity()
    user_oid = to_object_id(user_id)
    if not user_oid:
        return {"error": "invalid user id"}, 400
    user = mongo_db.users.find_one({"_id": user_oid})
    if not user:
        return {"error": "user not found"}, 404
    return {"user": _public_user(user, str(user.get("_id")))}, 200


def _public_user(doc: dict, user_id: str) -> dict:
    return {
        "id": user_id,
        "email": doc.get("email"),
        "username": doc.get("username"),
        "role": doc.get("role"),
        "skills": doc.get("skills", []),
        "xp": doc.get("xp", 0),
        "badges": doc.get("badges", []),
        "subscriptions": doc.get("subscriptions", {}),
        "assessments": doc.get("assessments", {}),
    }
