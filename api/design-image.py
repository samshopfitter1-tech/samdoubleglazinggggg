"""Stores a configurator design PNG in Vercel Blob and returns its public URL.

POST /api/design-image  (body = raw PNG, Content-Type: image/png)
-> 200 {"url": "https://...blob.vercel-storage.com/designs/<random>.png"}

Needs the BLOB_READ_WRITE_TOKEN env var (added automatically when a Blob store is
connected to the project). Without it the endpoint answers 503 and the site falls
back to text-only WhatsApp + a PNG download.
"""
import json
import os
import re
import urllib.parse
import urllib.request
import urllib.error
import uuid
from http.server import BaseHTTPRequestHandler

MAX_BYTES = 2 * 1024 * 1024
PNG_SIG = b"\x89PNG\r\n\x1a\n"
ALLOWED_HOSTS = {"samdoubleglazingltd.co.uk", "www.samdoubleglazingltd.co.uk"}
# Only this project's generated preview hostnames, not all team deployments.
PREVIEW_HOST = re.compile(r"samdoubleglazinggggg-[a-z0-9](?:[a-z0-9-]*[a-z0-9])?-sam-double-glazing\.vercel\.app", re.ASCII)


def origin_ok(origin):
    if not origin:
        return False
    try:
        parsed = urllib.parse.urlsplit(origin)
        host = parsed.hostname or ""
        if (parsed.scheme != "https" or parsed.netloc.lower() != host
                or parsed.path or parsed.query or parsed.fragment):
            return False
    except ValueError:
        return False
    return host in ALLOWED_HOSTS or PREVIEW_HOST.fullmatch(host) is not None


class handler(BaseHTTPRequestHandler):
    def _send(self, code, obj=None, origin=""):
        body = json.dumps(obj or {}).encode()
        self.send_response(code)
        if origin_ok(origin):
            self.send_header("Access-Control-Allow-Origin", origin)
            self.send_header("Vary", "Origin")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self._send(204, None, self.headers.get("Origin", ""))

    def do_POST(self):
        origin = self.headers.get("Origin", "")
        if not origin_ok(origin):
            return self._send(403, {"error": "forbidden"}, origin)
        try:
            n = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            n = 0
        if n <= 0 or n > MAX_BYTES:
            return self._send(413, {"error": "bad size"}, origin)
        data = self.rfile.read(n)
        if not data.startswith(PNG_SIG):
            return self._send(415, {"error": "PNG only"}, origin)
        token = os.environ.get("BLOB_READ_WRITE_TOKEN")
        if not token:
            return self._send(503, {"error": "storage not connected"}, origin)
        name = "designs/" + uuid.uuid4().hex + ".png"
        req = urllib.request.Request(
            "https://blob.vercel-storage.com/" + name,
            data=data,
            method="PUT",
            headers={
                "authorization": "Bearer " + token,
                "x-api-version": "7",
                "x-access": "public",
                "x-content-type": "image/png",
                "x-add-random-suffix": "0",
                "content-type": "image/png",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                res = json.loads(r.read().decode())
            return self._send(200, {"url": res["url"]}, origin)
        except urllib.error.HTTPError as exc:
            print(f"Blob upstream HTTP status: {exc.code}", flush=True)
            return self._send(502, {"error": "upload failed"}, origin)
        except Exception as exc:
            print(f"Blob upload exception type: {type(exc).__name__}", flush=True)
            return self._send(502, {"error": "upload failed"}, origin)
