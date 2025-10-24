from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from ..extensions import mongo_db


admin_bp = Blueprint("admin", __name__)


@admin_bp.get("/reports")
@jwt_required()
def list_reports():
    reports = []
    for r in mongo_db.reports.find({}).sort("created_at", -1):
        r["id"] = str(r["_id"])
        r.pop("_id", None)
        reports.append(r)
    return {"reports": reports}, 200


@admin_bp.post("/moderate")
@jwt_required()
def moderate():
    payload = request.get_json(force=True)
    target = payload.get("target")
    action = payload.get("action")  # e.g. hide/delete
    # Stub moderation result
    return {"ok": True, "target": target, "action": action}, 200
