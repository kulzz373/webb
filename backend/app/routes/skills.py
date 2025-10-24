from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..extensions import mongo_db


skills_bp = Blueprint("skills", __name__)


@skills_bp.get("")
@jwt_required(optional=True)
def list_skills():
    # In real app, this could be a curated taxonomy stored in DB
    default_skills = [
        "python", "javascript", "react", "flask", "mongodb", "ui-ux", "math",
        "english", "public-speaking", "data-structures", "algorithms"
    ]
    return {"skills": default_skills}, 200


@skills_bp.post("/me")
@jwt_required()
def update_my_skills():
    user_id = get_jwt_identity()
    data = request.get_json(force=True)
    new_skills = data.get("skills") or []
    mongo_db.users.update_one({"_id": mongo_db.users.find_one({"_id": {"$exists": True}}).get("_id").__class__(user_id)}, {"$set": {"skills": new_skills}})
    return {"ok": True, "skills": new_skills}, 200
