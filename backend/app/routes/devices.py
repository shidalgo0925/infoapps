from datetime import datetime
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..extensions import db
from ..models import Device


bp = Blueprint("devices", __name__)


@bp.post("")
@jwt_required()
def register_device():
    payload = request.get_json() or {}
    token = payload.get("device_token")
    platform = (payload.get("platform") or "").lower()

    if not token or platform not in ("android", "ios"):
        return jsonify({"error": "device_token and valid platform required"}), 400

    user_id = get_jwt_identity()

    device = Device.query.filter_by(device_token=token).first()
    if device:
        device.user_id = user_id
        device.platform = platform
        device.last_seen = datetime.utcnow()
        device.revoked = False
    else:
        device = Device(user_id=user_id, device_token=token, platform=platform, last_seen=datetime.utcnow())
        db.session.add(device)

    db.session.commit()
    return jsonify({"id": device.id})


@bp.delete("/<int:device_id>")
@jwt_required()
def delete_device(device_id: int):
    user_id = get_jwt_identity()
    device = Device.query.filter_by(id=device_id, user_id=user_id).first()
    if not device:
        return jsonify({"error": "not found"}), 404

    device.revoked = True
    db.session.commit()
    return jsonify({"status": "revoked"})
