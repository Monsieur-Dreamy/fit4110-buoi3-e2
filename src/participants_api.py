"""FIT4110 Buoi 3 - API Participants cua nhom E2 (chi dung thu vien chuan cua Python).

Chay (PowerShell):
    $env:PORT='8000'
    python participants_api.py
Cua so phai hien: Serving participants API on 0.0.0.0:8000
"""
import json
import os
import re
import uuid
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(os.environ.get("PORT", "8000"))
AUTH = os.environ.get("AUTH", "0") == "1"  # hop dong v1 chua khai 401/403 nen mac dinh TAT
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
TOKENS = {"demo-admin": "admin", "demo-viewer": "viewer"}  # chuoi mo phong, khong phai bao mat that

PARTICIPANTS = {
    "u-1": {
        "id": "u-1",
        "full_name": "Nguyen Van A",
        "email": "a@example.com",
        "created_at": "2026-12-14T08:30:00Z",
    }
}
NEXT_ID = [2]


class Handler(BaseHTTPRequestHandler):
    server_version = "ParticipantsAPI/1.0"

    def _send(self, status, body):
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Request-Id", self.rid)
        self.end_headers()
        self.wfile.write(data)
        now = datetime.now().strftime("%H:%M:%S")
        print(f"[{now}] {self.client_address[0]} {self.command} {self.path} -> {status} requestId={self.rid}", flush=True)

    def _error(self, status, code, message):
        self._send(status, {"code": code, "message": message, "requestId": self.rid})

    def _begin(self):
        self.rid = self.headers.get("X-Request-Id") or f"srv-{uuid.uuid4().hex[:8]}"

    def do_GET(self):
        self._begin()
        if self.path == "/health":
            return self._send(200, {"status": "ok", "service": "e2-participant"})
        m = re.fullmatch(r"/v1/participants/([^/?]+)", self.path)
        if m:
            item = PARTICIPANTS.get(m.group(1))
            if item is None:
                return self._error(404, "PARTICIPANT_NOT_FOUND", "Không tìm thấy người dự")
            return self._send(200, item)
        return self._error(404, "NOT_FOUND", "Đường dẫn không tồn tại")

    def do_POST(self):
        self._begin()
        if self.path != "/v1/participants":
            return self._error(404, "NOT_FOUND", "Đường dẫn không tồn tại")

        if AUTH:
            auth = self.headers.get("Authorization", "")
            if not auth.startswith("Bearer ") or auth[7:] not in TOKENS:
                return self._error(401, "UNAUTHORIZED", "Thiếu hoặc sai token")
            if TOKENS[auth[7:]] != "admin":
                return self._error(403, "FORBIDDEN", "Vai trò này không được tạo người dự")

        length = int(self.headers.get("Content-Length") or 0)
        try:
            body = json.loads(self.rfile.read(length) or b"{}")
        except ValueError:
            return self._error(400, "INVALID_INPUT", "Body không phải JSON hợp lệ")
        if not isinstance(body, dict):
            return self._error(400, "INVALID_INPUT", "Body phải là object")

        name = body.get("full_name")
        email = body.get("email")
        if not isinstance(name, str) or not name.strip():
            return self._error(400, "INVALID_INPUT", "Thiếu full_name")
        if email is None:
            return self._error(400, "INVALID_INPUT", "Thiếu email")
        if not isinstance(email, str) or not EMAIL_RE.match(email):
            return self._error(400, "INVALID_INPUT", "Email không hợp lệ")
        if any(a["email"] == email for a in PARTICIPANTS.values()):
            return self._error(409, "EMAIL_EXISTS", "Email đã đăng ký")

        new_id = f"u-{NEXT_ID[0]}"
        NEXT_ID[0] += 1
        item = {
            "id": new_id,
            "full_name": name.strip(),
            "email": email,
            "created_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        PARTICIPANTS[new_id] = item
        return self._send(201, item)

    def log_message(self, *args):  # tat log mac dinh, dung dong log o _send
        pass


if __name__ == "__main__":
    print(f"Serving participants API on 0.0.0.0:{PORT}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()