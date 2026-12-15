import http.client
import threading
import unittest
from unittest.mock import patch
import control_panel as panel

class PanelTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = panel.ThreadingHTTPServer(("127.0.0.1", 0), panel.Handler)
        cls.port = cls.server.server_port
        cls.old_port, cls.old_origin = panel.PORT, panel.ORIGIN
        panel.PORT = cls.port
        panel.ORIGIN = f"http://127.0.0.1:{cls.port}"
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        panel.PORT, panel.ORIGIN = cls.old_port, cls.old_origin

    def request(self, method, path, headers=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            conn.request(method, path, headers=headers or {})
            response = conn.getresponse()
            return response.status, response.read().decode()
        finally:
            conn.close()

    def test_labels_and_live_status(self):
        code, page = self.request("GET", "/")
        self.assertEqual(code, 200)
        for label in ('lang="de"', 'role="status"', 'aria-live="polite"', 'MCP-Server starten', 'MCP-Server stoppen', 'Status aktualisieren'):
            self.assertIn(label, page)

    def test_reject_cross_origin(self):
        code, _ = self.request("POST", "/start", {"Origin": "https://example.invalid"})
        self.assertEqual(code, 403)

    def test_start_requires_installed_executable(self):
        with patch.object(panel.shutil, "which", return_value=None):
            code, page = self.request("POST", "/start", {"Origin": panel.ORIGIN})
        self.assertEqual(code, 200)
        self.assertIn("Ruflo fehlt", page)

    def test_stop_without_process(self):
        code, page = self.request("POST", "/stop", {"Origin": panel.ORIGIN})
        self.assertEqual(code, 200)
        self.assertIn("MCP-Prozess gestoppt", page)

if __name__ == "__main__":
    unittest.main()
