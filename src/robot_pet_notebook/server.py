"""Local HTTP server, 127.0.0.1:20900 only, standard library only."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import NotebookError, analyze, demo
from .web import PAGE

PORT = 20900


class Handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara2090", "porta": PORT})
        elif self.path == "/api/demo":
            self._json(200, demo())
        elif self.path in ("/", "/index.html"):
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self._json(404, {"ok": False, "error": "not found"})

    def do_POST(self):
        if self.path != "/api/notebook":
            self._json(404, {"ok": False, "error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            if length > 1_000_000:
                raise NotebookError("request body too large (max 1 MB)")
            data = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, analyze(data))
        except Exception as e:  # validation / JSON errors -> 400
            self._json(400, {"ok": False, "error": str(e)})

    def log_message(self, *args):
        pass


def serve():
    print(f"ARA 2090 Robot Pet Notebook at http://127.0.0.1:{PORT}/ (local only)")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
