"""FIT4110 Buoi 4 - API Nguoi du cua nhom E2, theo hop dong tich hop 5 nhom v1.

Chay (PowerShell):
    $env:PORT='8000'
    python participants_api.py
"""
import json
import os
import re
import sqlite3
import uuid
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

PORT = int(os.environ.get("PORT", "8000"))
BASE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE, "e2.db")
LOG_PATH = os.path.join(BASE, "e2.log")
# Du lieu gia. att-4 khong du dieu kien, de E3 thu ca 409.
SEED = [(1, "Nguyen Van Demo", 1), (2, "Tran Thi Demo", 1), (3, "Le Van Demo", 1), (4, "Pham Thi Demo", 0)]


def query(sql, args=()):
    con = sqlite3.connect(DB_PATH)
    try:
        with con:
            return con.execute(sql, args).fetchall()
    finally:
        con.close()


def init_db():
    query("CREATE TABLE IF NOT EXISTS attendees (n INTEGER PRIMARY KEY,"
          " full_name TEXT NOT NULL, email TEXT NOT NULL, eligible INTEGER NOT NULL)")
    for n, name, eligible in SEED:
        query("INSERT OR IGNORE INTO attendees VALUES (?, ?, ?, ?)", (n, name, f"demo.att{n}@example.test", eligible))


def to_item(n, name, email, eligible):
    return {"id": f"att-{n}", "full_name": name, "email": email, "eligible": bool(eligible)}


class Handler(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, X-Request-Id")
        self.send_header("Access-Control-Expose-Headers", "X-Request-Id")

    def _begin(self):
        self.rid = self.headers.get("X-Request-Id") or f"srv-{uuid.uuid4().hex[:8]}"

    def _log(self, status):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        line = f"[{now}] {self.client_address[0]} {self.command} {self.path} -> {status} requestId={self.rid}"
        print(line, flush=True)
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(line + "\n")

    def _send(self, status, body):
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Request-Id", self.rid)
        self._cors()
        self.end_headers()
        self.wfile.write(data)
        self._log(status)

    def _not_found(self, message):
        self._send(404, {"code": "NOT_FOUND", "message": message, "requestId": self.rid})

    def do_OPTIONS(self):
        self._begin()
        self.send_response(204)
        self._cors()
        self.end_headers()

    def do_GET(self):
        self._begin()
        path = urlsplit(self.path).path
        if path == "/health":
            return self._send(200, {"status": "ok", "service": "E2-attendees"})
        if path == "/v1/attendees":
            items = [to_item(*r) for r in query("SELECT * FROM attendees ORDER BY n")]
            return self._send(200, {"items": items, "total": len(items)})
        m = re.fullmatch(r"/v1/attendees/att-([1-9]\d{0,8})", path)
        if m:
            rows = query("SELECT * FROM attendees WHERE n = ?", (int(m.group(1)),))
            if rows:
                return self._send(200, to_item(*rows[0]))
        return self._not_found("Không tìm thấy hồ sơ người dự" if path.startswith("/v1/attendees/") else "Đường dẫn không tồn tại")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    init_db()
    print(f"Serving attendees API on 0.0.0.0:{PORT}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
