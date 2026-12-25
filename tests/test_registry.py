import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import server

class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.directory = Path(self.temp.name)
        self.patches = [patch.object(server, "DATA_DIR", self.directory), patch.object(server, "DATA_FILE", self.directory / "gateways.json")]
        for item in self.patches: item.start()
    def tearDown(self):
        for item in reversed(self.patches): item.stop()
        self.temp.cleanup()
    def test_consent_required(self):
        with self.assertRaises(ValueError):
            server.register_gateway({"name":"Node", "owner_consent":False})
    def test_register(self):
        item = server.register_gateway({"name":"Community", "owner_consent":True, "upload_limit_mbps":2, "download_limit_mbps":10})
        self.assertEqual(item["status"], "registered")
        self.assertEqual(len(server.list_gateways()), 1)
    def test_invalid_limit(self):
        with self.assertRaises(ValueError):
            server.register_gateway({"name":"Node", "owner_consent":True, "upload_limit_mbps":0})
    def test_disable(self):
        item = server.register_gateway({"name":"Node", "owner_consent":True})
        changed = server.set_gateway_enabled(item["id"], False)
        self.assertFalse(changed["enabled"])
        self.assertEqual(changed["status"], "disabled")
    def test_missing_id(self):
        self.assertIsNone(server.set_gateway_enabled("unknown", False))

if __name__ == "__main__":
    unittest.main()
