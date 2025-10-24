from flask import Flask

from .auth import auth_bp
from .skills import skills_bp
from .sessions import sessions_bp
from .messaging import messaging_bp
from .assessments import assessments_bp
from .gamification import gamification_bp
from .subscriptions import subscriptions_bp
from .compiler import compiler_bp
from .analytics import analytics_bp
from .admin import admin_bp


def register_blueprints(app: Flask) -> None:
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(skills_bp, url_prefix="/api/skills")
    app.register_blueprint(sessions_bp, url_prefix="/api/sessions")
    app.register_blueprint(messaging_bp, url_prefix="/api/messages")
    app.register_blueprint(assessments_bp, url_prefix="/api/assessments")
    app.register_blueprint(gamification_bp, url_prefix="/api/gamification")
    app.register_blueprint(subscriptions_bp, url_prefix="/api/subscriptions")
    app.register_blueprint(compiler_bp, url_prefix="/api/compiler")
    app.register_blueprint(analytics_bp, url_prefix="/api/analytics")
    app.register_blueprint(admin_bp, url_prefix="/api/admin")
