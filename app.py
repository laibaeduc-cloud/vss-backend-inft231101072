import os
from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        msg = "Backend running. Owner: " + os.getenv("OWNER", "unknown")
        self.send_response(200)
        self.end_headers()
        self.wfile.write(msg.encode())

HTTPServer(("0.0.0.0", 5000), Handler).serve_forever()
