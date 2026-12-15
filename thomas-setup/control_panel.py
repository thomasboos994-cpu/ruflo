"""Local-only Ruflo MCP process control. No model requests are sent."""
import html
import os
import shutil
import subprocess
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = "127.0.0.1"
PORT = 8765
ORIGIN = f"http://{HOST}:{PORT}"
lock = threading.Lock()
process = None

def status():
    return "MCP-Prozess läuft" if process is not None and process.poll() is None else "MCP-Prozess gestoppt"

def command(action):
    global process
    with lock:
        if action == "/start":
            if process is not None and process.poll() is None:
                return "MCP-Prozess läuft bereits."
            exe = shutil.which("ruflo")
            if not exe:
                return "Ruflo fehlt im Suchpfad. Bitte lokal installieren."
            try:
                process = subprocess.Popen([exe, "mcp", "start"], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except OSError:
                return "Start fehlgeschlagen."
            return "Start ausgelöst. Prozessstatus prüfen."
        if action == "/stop":
            if process is not None and process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()
            process = None
            return "Lokaler MCP-Prozess gestoppt."
        return "Unbekannte Aktion."

class Handler(BaseHTTPRequestHandler):
    def valid_host(self):
        return self.headers.get("Host") == f"{HOST}:{PORT}"
    def page(self, message=""):
        with lock:
            state = status()
        body = f"""<!doctype html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ruflo Steuerung</title><style>
body{{background:#111;color:#fff;font:1.35rem system-ui;max-width:42rem;margin:auto;padding:1rem}}
button{{display:block;width:100%;min-height:64px;font:inherit;font-weight:bold;margin:1rem 0;border:3px solid white;border-radius:12px;padding:12px}}
button:focus-visible{{outline:5px solid #ff0;outline-offset:3px}}
.start{{background:#7fff00;color:#000}}.stop{{background:#ff3030;color:#000}}
.refresh{{background:#fff;color:#000}}
</style></head><body><main><h1>Ruflo Steuerung</h1>
<p role="status" aria-live="polite">{html.escape(state)}. {html.escape(message)}</p>
<form method="post" action="/start"><button class="start">MCP-Server starten</button></form>
<form method="post" action="/stop"><button class="stop">MCP-Server stoppen</button></form>
<form method="get" action="/"><button class="refresh">Status aktualisieren</button></form>
<p>Lokaler Prototyp. Prozessstatus ist kein Nachweis für aktive KI-Agenten. Es werden keine KI-Anfragen gesendet.</p>
</main></body></html>""".encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type","text/html; charset=utf-8")
        self.send_header("Cache-Control","no-store")
        self.send_header("X-Content-Type-Options","nosniff")
        self.send_header("Content-Security-Policy","default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'")
        self.send_header("Content-Length",str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        if not self.valid_host() or self.path != "/":
            self.send_error(404); return
        self.page()
    def do_POST(self):
        if not self.valid_host() or self.headers.get("Origin") != ORIGIN or self.path not in ("/start","/stop"):
            self.send_error(403); return
        self.page(command(self.path))

if __name__ == "__main__":
    print(f"Lokale Ruflo-Steuerung: {ORIGIN}")
    try:
        ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        command("/stop")
