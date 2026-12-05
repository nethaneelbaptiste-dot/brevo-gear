#!/usr/bin/env python3
"""Local proxy for Brevo Gear tools that Brevo refuses from a website (Loyalty API: 403 "invalid origin").

Serves the Gear folder and forwards /v3/* to https://api.brevo.com/v3/* WITHOUT the browser's Origin/Referer headers.
Listens on 127.0.0.1 only. Nothing is stored or logged except method, path and status. The api-key header is passed
through and never printed. Python 3 standard library only.

Usage (from the brevo-gear folder):   python3 local-proxy.py
Then open http://127.0.0.1:8787/modules/loyalty/loyalty-member-cleanup.html
"""
import http.server, socketserver, urllib.request, urllib.error, os, sys, functools

PORT = int(os.environ.get("PORT", "8787"))
UPSTREAM = os.environ.get("UPSTREAM", "https://api.brevo.com").rstrip("/")
ROOT = os.path.dirname(os.path.abspath(__file__))
PASS_REQ = ("api-key", "accept", "content-type")
PASS_RES = ("content-type", "retry-after", "x-sib-ratelimit-limit", "x-sib-ratelimit-remaining", "x-sib-ratelimit-reset")

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def log_message(self, fmt, *args):
        sys.stderr.write("%s %s\n" % (self.command, self.path.split("?")[0]))

    def _proxy(self):
        if not self.path.startswith("/v3/"):
            self.send_error(404, "Only /v3/* is proxied")
            return
        n = int(self.headers.get("content-length") or 0)
        body = self.rfile.read(n) if n else None
        req = urllib.request.Request(UPSTREAM + self.path, data=body, method=self.command)
        for h in PASS_REQ:
            if self.headers.get(h):
                req.add_header(h, self.headers[h])
        try:
            r = urllib.request.urlopen(req, timeout=60)
        except urllib.error.HTTPError as e:
            r = e
        except Exception as e:
            self.send_response(502); self.send_header("content-type", "application/json"); self.end_headers()
            self.wfile.write(('{"message":"Proxy could not reach Brevo: %s"}' % type(e).__name__).encode()); return
        data = r.read()
        self.send_response(r.status if hasattr(r, "status") else r.code)
        for h in PASS_RES:
            v = r.headers.get(h)
            if v:
                self.send_header(h, v)
        self.send_header("content-length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
        sys.stderr.write("  -> %s\n" % (r.status if hasattr(r, "status") else r.code))

    do_POST = do_DELETE = do_PUT = do_PATCH = lambda self: self._proxy()
    def do_GET(self):
        if self.path.startswith("/v3/"):
            self._proxy()
        else:
            super().do_GET()

class T(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True

if __name__ == "__main__":
    with T(("127.0.0.1", PORT), H) as s:
        print("Brevo Gear local proxy on http://127.0.0.1:%d  (upstream %s)" % (PORT, UPSTREAM))
        print("Open http://127.0.0.1:%d/modules/loyalty/loyalty-member-cleanup.html" % PORT)
        try:
            s.serve_forever()
        except KeyboardInterrupt:
            pass
