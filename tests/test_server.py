import json
import tempfile
import threading
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen
import server


class GatewayApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp_dir = tempfile.TemporaryDirectory()
        server.DB_PATH = Path(cls.temp_dir.name) / "test.sqlite3"
        cls.httpd = server.ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        cls.thread = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.httpd.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()
        cls.thread.join(timeout=3)
        cls.temp_dir.cleanup()

    def request(self, path, method="GET", body=None):
        data = None if body is None else json.dumps(body).encode()
        req = Request(self.base + path, data=data, method=method,
                      headers={"Content-Type": "application/json"})
        try:
            with urlopen(req) as response:
                return response.status, json.loads(response.read())
        except HTTPError as exc:
            return exc.code, json.loads(exc.read())

    def register(self):
        status, data = self.request("/api/gateways", "POST", {
            "name": "TestNode", "max_mbps": 5, "consent": True,
            "device_type": "windows", "connection_type": "ethernet"
        })
        self.assertEqual(status, 201)
        return data["gateway"]["id"]

    def test_explicit_consent_required(self):
        status, data = self.request("/api/gateways", "POST", {
            "name": "TestNode", "max_mbps": 5, "consent": False
        })
        self.assertEqual(status, 400)
        self.assertIn("consent", data["error"])

    def test_register_heartbeat_and_stop(self):
        gateway_id = self.register()
        status, data = self.request("/api/gateways/" + gateway_id + "/heartbeat", "POST", {})
        self.assertEqual(status, 200)
        self.assertTrue(data["ok"])
        status, _ = self.request("/api/gateways/" + gateway_id, "DELETE")
        self.assertEqual(status, 200)
        _, listing = self.request("/api/gateways")
        row = next(g for g in listing["gateways"] if g["id"] == gateway_id)
        self.assertFalse(row["active"])
        self.assertEqual(row["status"], "stopped")

    def test_unknown_heartbeat_is_rejected(self):
        status, _ = self.request("/api/gateways/not-a-real-node/heartbeat", "POST", {})
        self.assertEqual(status, 404)

    def test_health_does_not_claim_forwarding(self):
        status, data = self.request("/api/health")
        self.assertEqual(status, 200)
        self.assertFalse(data["traffic_forwarding"])
        self.assertEqual(data["version"], server.VERSION)

    def test_diagnostics_are_honest_about_missing_tunnel(self):
        status, data = self.request("/api/status")
        self.assertEqual(status, 200)
        self.assertTrue(data["gateway_registry"])
        self.assertFalse(data["secure_tunnel_configured"])
        self.assertFalse(data["traffic_forwarding"])
        self.assertFalse(data["internet_access_available"])

    def test_gateway_requires_valid_bandwidth(self):
        status, _ = self.request("/api/gateways", "POST", {
            "name": "BadNode", "max_mbps": 0, "consent": True
        })
        self.assertEqual(status, 400)


if __name__ == "__main__":
    unittest.main()
