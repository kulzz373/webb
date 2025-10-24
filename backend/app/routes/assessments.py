from datetime import datetime
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..extensions import mongo_db


assessments_bp = Blueprint("assessments", __name__)


@assessments_bp.post("/teacher/register")
@jwt_required()
def teacher_registration_assessment():
    user_id = get_jwt_identity()
    payload = request.get_json(force=True)
    # Stub: store submitted answers and a naive pass/fail
    score = int(payload.get("score", 0))
    passed = score >= 60
    mongo_db.users.update_one({"_id": mongo_db.users.find_one({"_id": {"$exists": True}})["_id"].__class__(user_id)}, {
        "$set": {"assessments.teacher": {"score": score, "passed": passed, "at": datetime.utcnow()}}
    })
    return {"passed": passed}, 200


@assessments_bp.post("/student/register")
@jwt_required()
def student_registration_assessment():
    user_id = get_jwt_identity()
    payload = request.get_json(force=True)
    score = int(payload.get("score", 0))
    level = "beginner" if score < 40 else ("intermediate" if score < 75 else "advanced")
    mongo_db.users.update_one({"_id": mongo_db.users.find_one({"_id": {"$exists": True}})["_id"].__class__(user_id)}, {
        "$set": {"assessments.student": {"score": score, "level": level, "at": datetime.utcnow()}}
    })
    return {"level": level}, 200


@assessments_bp.post("/course/submit")
@jwt_required()
def post_course_assessment():
    user_id = get_jwt_identity()
    payload = request.get_json(force=True)
    course_id = payload.get("course_id")
    score = int(payload.get("score", 0))
    record = {"user_id": user_id, "course_id": course_id, "score": score, "at": datetime.utcnow()}
    mongo_db.course_assessments.insert_one(record)
    return {"ok": True}, 201
