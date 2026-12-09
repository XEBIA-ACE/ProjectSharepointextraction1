from flask import Blueprint, jsonify

from .db import check_database

bp = Blueprint("health", __name__)


@bp.get("/health")
def health():
    """Liveness: process is up. Does not touch dependencies."""
    return jsonify(status="ok")


@bp.get("/health/ready")
def ready():
    """Readiness: verifies the database is reachable."""
    db_ok = check_database()
    return jsonify(status="ok" if db_ok else "degraded", database=db_ok), (200 if db_ok else 503)
