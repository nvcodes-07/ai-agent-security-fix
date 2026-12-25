"""The Attack Lab web page:  python -m lab.web

One page, served from your own computer only (127.0.0.1). It runs the real
code of this repository: the frozen v0.3 in lab/v03 and the fixed assistant/.
It uses Python's built-in web server, so nothing needs installing.
"""

import argparse
import json
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from assistant import crm

from .engine import PRESETS, run_attack

PAGE = Path(__file__).with_name("index.html")
MAX_BODY = 100_000  # bytes; a form this big is not a real attack text


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, body, content_type):
        data = body if isinstance(body, bytes) else body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _json(self, status, payload):
        self._send(status, json.dumps(payload), "application/json; charset=utf-8")

    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGE.read_bytes(), "text/html; charset=utf-8")
        elif self.path == "/api/presets":
            customers = [{"id": a["id"], "company": a["company"]} for a in crm.ACCOUNTS.values()]
            self._json(200, {"presets": PRESETS, "customers": customers})
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/run":
            self._json(404, {"error": "not found"})
            return
        length = int(self.headers.get("Content-Length") or 0)
        if length > MAX_BODY:
            self._json(413, {"error": "attack text too long"})
            return
        try:
            body = json.loads(self.rfile.read(length))
            message = str(body["message"])
            customer_id = str(body.get("customer_id") or "")
            leads = [
                {"company": str(lead["company"]), "email": str(lead["email"]), "notes": str(lead["notes"])}
                for lead in body.get("leads") or []
            ]
        except (ValueError, KeyError, TypeError):
            self._json(400, {"error": "bad request"})
            return
        self._json(200, run_attack(message, customer_id, leads))

    def log_message(self, format, *args):
        pass  # keep the terminal quiet


def main():
    parser = argparse.ArgumentParser(description="Attack Lab web page")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    url = f"http://127.0.0.1:{args.port}/"
    print(f"Attack Lab is running at {url}  (press Ctrl+C to stop)")
    if not args.no_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
