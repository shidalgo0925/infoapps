import os
import json
import requests

FCM_ENDPOINT = "https://fcm.googleapis.com/fcm/send"


class FCMService:
    def __init__(self, server_key: str | None = None) -> None:
        self.server_key = server_key or os.getenv("FCM_SERVER_KEY", "")

    def send_to_token(self, token: str, title: str, body: str, data: dict | None = None) -> tuple[int, dict]:
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"key={self.server_key}",
        }
        payload = {
            "to": token,
            "notification": {"title": title, "body": body},
            "data": data or {},
        }
        resp = requests.post(FCM_ENDPOINT, headers=headers, data=json.dumps(payload), timeout=10)
        try:
            return resp.status_code, resp.json()
        except Exception:
            return resp.status_code, {"text": resp.text}
