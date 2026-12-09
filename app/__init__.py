from flask import Flask
from flask_jwt_extended import JWTManager

from .config import Config
from .health import bp as health_bp


def create_app(config: Config | None = None) -> Flask:
    config = config or Config.from_env()
    app = Flask(__name__)
    app.config["JWT_SECRET_KEY"] = config.jwt_secret_key
    app.config["DATABASE_URL"] = config.database_url
    app.config["REDIS_URL"] = config.redis_url
    JWTManager(app)
    app.register_blueprint(health_bp)
    return app
