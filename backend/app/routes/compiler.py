from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from ..config import Config
import requests


compiler_bp = Blueprint("compiler", __name__)


@compiler_bp.post("/run")
@jwt_required()
def run_code():
    payload = request.get_json(force=True)
    language = (payload.get("language") or "python").lower()
    code = payload.get("code") or "print('Hello from stub compiler')"

    # Stub: if REPLIT_API_KEY is present, you could integrate; otherwise return simulated output
    if Config.REPLIT_API_KEY:
        # Placeholder: actual Replit API integration would go here
        # For safety in this scaffold, we do not call any external API without proper setup
        pass

    return {"stdout": "Simulated output\n", "stderr": "", "language": language}, 200
