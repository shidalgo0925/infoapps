from flask import Blueprint, jsonify


bp = Blueprint("health", __name__)


@bp.get("/health")
def health():
    return jsonify({"status": "ok"})


@bp.get("/metrics")
def metrics():
    # Placeholder metrics
    return (
        "app_health 1\nrequests_total 0\n",
        200,
        {"Content-Type": "text/plain; version=0.0.4"},
    )
