from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..extensions import mongo_db


subscriptions_bp = Blueprint("subscriptions", __name__)


@subscriptions_bp.post("/create-order")
@jwt_required()
def create_order():
    # Placeholder for Razorpay order creation
    data = request.get_json(force=True)
    amount = int(data.get("amount", 49900))  # in paise
    order = {"id": "order_test_123", "amount": amount, "currency": "INR"}
    return {"order": order}, 200


@subscriptions_bp.post("/verify")
@jwt_required()
def verify():
    user_id = get_jwt_identity()
    # Placeholder verification
    mongo_db.users.update_one({"_id": mongo_db.users.find_one({"_id": {"$exists": True}})["_id"].__class__(user_id)}, {"$set": {"subscriptions.advanced_unlocked": True}})
    return {"ok": True, "advanced_unlocked": True}, 200


@subscriptions_bp.get("/status")
@jwt_required()
def status():
    user_id = get_jwt_identity()
    user = mongo_db.users.find_one({"_id": mongo_db.users.find_one({"_id": {"$exists": True}})["_id"].__class__(user_id)}) or {}
    sub = user.get("subscriptions", {})
    return {"subscriptions": sub}, 200
