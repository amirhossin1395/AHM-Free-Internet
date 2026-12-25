import json
import tempfile
import threading
import unittest
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from unittest.mock import patch

import server


class ApiTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db_patch = patch.object(server, "DB_PATH", Path(self.temp.name) / "test.sqlite3")
        self.db_patch.start()
        self.httpd = server.ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)
        self.thread.start()
        self.base = "http://127.0.0.1:%s" % self.httpd.server_address[1]

    def tearDown(self):
        self.httpd.shutdown()
        self.httpd.server_close()
        self.thread.join(timeout=2)
        self.db_patch.stop()
        self.temp.cleanup()

    def request(self, path, method="GET", body=None):
        data = None if body is None else json.dumps(body).encode("utf-8")
        req = Request(self.base + path, data=data, method=method,
                      headers={"Content-Type": "application/json"})
        try:
            with urlopen(req, timeout=3) as response:
                return response.status, json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            return exc.code, json.loads(exc.read().decode("utf-8"))

    def test_health_declares_registry_only(self):
        status, data = self.request("/api/health")
        self.assertEqual(status, 200)
        self.assertFalse(data["traffic_forwarding"])

    def test_consent_is_required(self):
        status, data = self.request("/api/gateways", "POST", {
            "name": "Community node", "max_mbps": 5, "consent": False})
        self.assertEqual(status, 400)
        self.assertIn("consent", data["error"].lower())

    def test_register_and_list_gateway(self):
        status, data = self.request("/api/gateways", "POST", {
            "name": "Community node", "max_mbps": 8, "consent": True,
            "device_type": "windows", "connection_type": "ethernet"})
        self.assertEqual(status, 201)
        gateway_id = data["gateway"]["id"]
        self.assertIn("No Internet traffic", data["notice"])
        self.assertEqual(data["gateway"]["device_type"], "windows")
        self.assertEqual(data["gateway"]["connection_type"], "ethernet")
        status, listing = self.request("/api/gateways")
        self.assertEqual(status, 200)
        self.assertEqual(listing["gateways"][0]["id"], gateway_id)

    def test_invalid_bandwidth_is_rejected(self):
        status, _ = self.request("/api/gateways", "POST", {
            "name": "Node", "max_mbps": 0, "consent": True})
        self.assertEqual(status, 400)


    def test_security_headers_are_present(self):
        status, _ = self.request("/api/health")
        self.assertEqual(status, 200)
        # Header assertions use a direct response below.
        from urllib.request import urlopen
        with urlopen(self.base + "/api/health", timeout=3) as response:
            self.assertEqual(response.headers.get("X-Frame-Options"), "DENY")
            self.assertEqual(response.headers.get("X-Content-Type-Options"), "nosniff")
            self.assertEqual(response.headers.get("Cache-Control"), "no-store")

    def test_non_object_json_is_rejected(self):
        req = Request(self.base + "/api/gateways", data=b"[]", method="POST",
                      headers={"Content-Type": "application/json"})
        try:
            urlopen(req, timeout=3)
            self.fail("Expected HTTP 400")
        except HTTPError as exc:
            self.assertEqual(exc.code, 400)

    def test_untrusted_origin_is_rejected(self):
        req = Request(self.base + "/api/gateways", data=json.dumps({
            "name": "Node", "max_mbps": 5, "consent": True
        }).encode("utf-8"), method="POST", headers={
            "Content-Type": "application/json", "Origin": "http://evil.example"
        })
        try:
            urlopen(req, timeout=3)
            self.fail("Expected HTTP 403")
        except HTTPError as exc:
            self.assertEqual(exc.code, 403)

    def test_gateway_can_be_stopped(self):
        _, data = self.request("/api/gateways", "POST", {
            "name": "Node", "max_mbps": 5, "consent": True})
        status, stopped = self.request("/api/gateways/" + data["gateway"]["id"], "DELETE")
        self.assertEqual(status, 200)
        self.assertTrue(stopped["ok"])


if __name__ == "__main__":
    unittest.main()

