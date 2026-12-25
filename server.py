#!/usr/bin/env python3
"""AHM Free Internet: local voluntary gateway registry (MVP 0.1).
Control-plane prototype only: it does not proxy or forward Internet traffic.
"""
import json
import re
import secrets
import sqlite3
import sys
import time
from contextlib import contextmanager
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

SOURCE_ROOT = Path(__file__).resolve().parent
if getattr(sys, "frozen", False):
    # Keep writable user data beside the EXE; load bundled dashboard assets
    # from PyInstaller's temporary extraction directory.
    DATA_ROOT = Path(sys.executable).resolve().parent
    ASSET_ROOT = Path(getattr(sys, "_MEIPASS", SOURCE_ROOT))
else:
    DATA_ROOT = SOURCE_ROOT
    ASSET_ROOT = SOURCE_ROOT
DB_PATH = DATA_ROOT / "ahm_gateways.sqlite3"
HOST, PORT = "127.0.0.1", 8765
MAX_BODY = 16384


def connect_db():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    db.execute("""CREATE TABLE IF NOT EXISTS gateways (
        id TEXT PRIMARY KEY, name TEXT NOT NULL, max_mbps INTEGER NOT NULL,
        consent INTEGER NOT NULL, active INTEGER NOT NULL,
        created_at INTEGER NOT NULL, last_seen INTEGER NOT NULL,
        device_type TEXT NOT NULL DEFAULT 'unknown',
        connection_type TEXT NOT NULL DEFAULT 'unknown')""")
    columns = {row["name"] for row in db.execute("PRAGMA table_info(gateways)")}
    if "device_type" not in columns:
        db.execute("ALTER TABLE gateways ADD COLUMN device_type TEXT NOT NULL DEFAULT 'unknown'")
    if "connection_type" not in columns:
        db.execute("ALTER TABLE gateways ADD COLUMN connection_type TEXT NOT NULL DEFAULT 'unknown'")
    db.commit()
    return db

 
@contextmanager
def database():
    """Commit transactions and always close SQLite handles (including on Windows)."""
    db = connect_db()
    try:
        with db:
            yield db
    finally:
        db.close()


def list_gateways():
    with database() as db:
        return [dict(row) for row in db.execute(
            "SELECT id,name,max_mbps,consent,active,created_at,last_seen,device_type,connection_type "
            "FROM gateways ORDER BY created_at DESC").fetchall()]


class Handler(BaseHTTPRequestHandler):
    server_version = "AHM-Free-Internet/0.1.1"

    def log_message(self, fmt, *args):
        print("[AHM]", fmt % args)

    def send_security_headers(self):
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
        self.send_header("Content-Security-Policy", "default-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'")

    def guard_local_request(self):
        # The prototype is deliberately loopback-only. Reject hostile Host
        # headers (including DNS-rebinding attempts) and cross-origin writes.
        from urllib.parse import urlsplit
        try:
            host = urlsplit("//" + self.headers.get("Host", "")).hostname
            port = urlsplit("//" + self.headers.get("Host", "")).port
        except ValueError:
            host, port = None, None
        allowed_hosts = {"127.0.0.1", "localhost"}
        if host not in allowed_hosts or port != self.server.server_port:
            self.send_json(403, {"error": "Only local connections are allowed"})
            return False
        origin = self.headers.get("Origin")
        if origin:
            try:
                parsed = urlsplit(origin)
                origin_port = parsed.port or (80 if parsed.scheme == "http" else 443)
            except ValueError:
                parsed, origin_port = None, None
            if (parsed is None or parsed.scheme != "http" or
                    parsed.hostname not in allowed_hosts or
                    origin_port != self.server.server_port):
                self.send_json(403, {"error": "Cross-origin requests are not allowed"})
                return False
        return True

    def send_json(self, status, payload):
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.send_security_headers()
        self.end_headers()
        self.wfile.write(raw)

    def read_json(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            raise ValueError("Invalid Content-Length")
        if not 1 <= length <= MAX_BODY:
            raise ValueError("Request body is missing or too large")
        try:
            return json.loads(self.rfile.read(length).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise ValueError("Request body must be valid JSON")

    def do_GET(self):
        if not self.guard_local_request():
            return
        path = urlparse(self.path).path
        if path == "/api/health":
            return self.send_json(200, {
                "ok": True, "project": "AHM Free Internet", "version": "0.1.1",
                "mode": "local-gateway-registry", "traffic_forwarding": False})
        if path == "/api/gateways":
            return self.send_json(200, {"gateways": list_gateways()})
        assets = {
            "/": ("dashboard/index.html", "text/html; charset=utf-8"),
            "/index.html": ("dashboard/index.html", "text/html; charset=utf-8"),
            "/dashboard/app.js": ("dashboard/app.js", "text/javascript; charset=utf-8"),
            "/dashboard/style.css": ("dashboard/style.css", "text/css; charset=utf-8")}
        if path in assets:
            rel, content_type = assets[path]
            data = (ASSET_ROOT / rel).read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_security_headers()
            self.end_headers()
            return self.wfile.write(data)
        return self.send_json(404, {"error": "Not found"})

    def do_POST(self):
        if not self.guard_local_request():
            return
        path = urlparse(self.path).path
        try:
            body = self.read_json()
        except ValueError as exc:
            return self.send_json(400, {"error": str(exc)})
        if not isinstance(body, dict):
            return self.send_json(400, {"error": "JSON body must be an object"})
        if path == "/api/gateways":
            name = str(body.get("name", "")).strip()
            consent = body.get("consent") is True
            try:
                max_mbps = int(body.get("max_mbps", 0))
            except (TypeError, ValueError):
                max_mbps = 0
            if not name or len(name) > 48 or not re.fullmatch(r"[\w .-]+", name, re.UNICODE):
                return self.send_json(400, {"error": "Name must be 1–48 supported characters"})
            if not consent:
                return self.send_json(400, {"error": "Explicit owner consent is required"})
            if not 1 <= max_mbps <= 1000:
                return self.send_json(400, {"error": "Bandwidth limit must be between 1 and 1000 Mbps"})
            device_type = str(body.get("device_type", "unknown")).lower()
            connection_type = str(body.get("connection_type", "unknown")).lower()
            if device_type not in {"windows", "linux", "openwrt", "android", "unknown"}:
                return self.send_json(400, {"error": "Unsupported device type"})
            if connection_type not in {"wifi", "ethernet", "mobile", "unknown"}:
                return self.send_json(400, {"error": "Unsupported connection type"})
            now, gateway_id = int(time.time()), secrets.token_urlsafe(12)
            with database() as db:
                db.execute("""INSERT INTO gateways
                    (id,name,max_mbps,consent,active,created_at,last_seen,device_type,connection_type)
                    VALUES (?, ?, ?, 1, 1, ?, ?, ?, ?)""",
                    (gateway_id, name, max_mbps, now, now, device_type, connection_type))
            return self.send_json(201, {
                "gateway": {"id": gateway_id, "name": name, "max_mbps": max_mbps,
                            "device_type": device_type, "connection_type": connection_type,
                            "consent": True, "active": True, "created_at": now, "last_seen": now},
                "notice": "Registered locally only. No Internet traffic is shared by this prototype."})
        if path.startswith("/api/gateways/") and path.endswith("/heartbeat"):
            gateway_id = path.split("/")[3]
            now = int(time.time())
            with database() as db:
                cur = db.execute("UPDATE gateways SET last_seen=? WHERE id=? AND active=1",
                                 (now, gateway_id))
            if cur.rowcount == 0:
                return self.send_json(404, {"error": "Active gateway not found"})
            return self.send_json(200, {"ok": True, "last_seen": now})
        return self.send_json(404, {"error": "Not found"})

    def do_DELETE(self):
        if not self.guard_local_request():
            return
        path = urlparse(self.path).path
        if not path.startswith("/api/gateways/"):
            return self.send_json(404, {"error": "Not found"})
        gateway_id = path.rsplit("/", 1)[-1]
        with database() as db:
            cur = db.execute("UPDATE gateways SET active=0 WHERE id=? AND active=1", (gateway_id,))
        if cur.rowcount == 0:
            return self.send_json(404, {"error": "Active gateway not found"})
        return self.send_json(200, {"ok": True, "message": "Sharing registration stopped"})


if __name__ == "__main__":
    connect_db().close()
    print("AHM Free Internet 0.1.1 — local gateway registry")
    print("Dashboard: http://127.0.0.1:8765")
    print("Localhost only. This prototype does NOT forward Internet traffic.")
    httpd = ThreadingHTTPServer((HOST, PORT), Handler)
    worker = threading.Thread(target=httpd.serve_forever, daemon=True)
    worker.start()
    webbrowser.open(f"http://{HOST}:{PORT}")
    worker.join()
