import os
from datetime import timedelta


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-change-me")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "dev-jwt-secret-change-me")
    JWT_TOKEN_LOCATION = ["headers"]
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=12)

    MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/skillbarter")

    CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",")
    SOCKET_CORS_ALLOWED_ORIGINS = CORS_ORIGINS

    # External services
    REPLIT_API_BASE_URL = os.getenv("REPLIT_API_BASE_URL", "https://replit.com/api")
    REPLIT_API_KEY = os.getenv("REPLIT_API_KEY")
    RAZORPAY_KEY_ID = os.getenv("RAZORPAY_KEY_ID")
    RAZORPAY_KEY_SECRET = os.getenv("RAZORPAY_KEY_SECRET")


class DevConfig(Config):
    DEBUG = True


class TestConfig(Config):
    TESTING = True
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(minutes=5)
