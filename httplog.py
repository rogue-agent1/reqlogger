#!/usr/bin/env python3
"""HTTP request logger server."""
import json, datetime, argparse
from http.server import HTTPServer, BaseHTTPRequestHandler
class H(BaseHTTPRequestHandler):
    def _log(self):
        n = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(n).decode() if n else ""
        print(json.dumps({"time": datetime.datetime.now().isoformat(), "method": self.command, "path": self.path, "body": body[:500]}, indent=2))
        self.send_response(200); self.end_headers(); self.wfile.write(b"OK\n")
    do_GET = do_POST = do_PUT = do_DELETE = _log
    def log_message(self, *a): pass
def main():
    p = argparse.ArgumentParser(); p.add_argument("-p", "--port", type=int, default=9999)
    a = p.parse_args(); s = HTTPServer(("127.0.0.1", a.port), H)
    print(f"Logging on :{a.port}"); s.serve_forever()
if __name__ == "__main__": main()
