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
        cls.temp_dir=tempfile.TemporaryDirectory()
        server.DB_PATH=Path(cls.temp_dir.name)/"test.sqlite3"
        cls.httpd=server.ThreadingHTTPServer(("127.0.0.1",0),server.Handler)
        cls.thread=threading.Thread(target=cls.httpd.serve_forever,daemon=True)
        cls.thread.start()
        cls.base=f"http://127.0.0.1:{cls.httpd.server_port}"
    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown();cls.httpd.server_close();cls.thread.join(timeout=3);cls.temp_dir.cleanup()
    def request(self,path,method="GET",body=None):
        data=None if body is None else json.dumps(body).encode()
        req=Request(self.base+path,data=data,method=method,headers={"Content-Type":"application/json"})
        try:
            with urlopen(req) as r:return r.status,json.loads(r.read())
        except HTTPError as e:return e.code,json.loads(e.read())
    def test_explicit_consent_required(self):
        status,data=self.request("/api/gateways","POST",{"name":"TestNode","max_mbps":5,"consent":False})
        self.assertEqual(status,400);self.assertIn("consent",data["error"])
    def test_register_and_stop(self):
        status,data=self.request("/api/gateways","POST",{"name":"TestNode","max_mbps":5,"consent":True})
        self.assertEqual(status,201);gid=data["gateway"]["id"]
        status,_=self.request("/api/gateways/"+gid,"DELETE");self.assertEqual(status,200)
        _,listing=self.request("/api/gateways")
        self.assertFalse(next(g for g in listing["gateways"] if g["id"]==gid)["active"])
    def test_health_does_not_claim_forwarding(self):
        status,data=self.request("/api/health")
        self.assertEqual(status,200);self.assertFalse(data["traffic_forwarding"])

if __name__=="__main__":unittest.main()
