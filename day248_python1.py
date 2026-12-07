from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        data = {"message": "Python server connected"}

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

        self.wfile.write(json.dumps(data).encode())

server = HTTPServer(("localhost", 8000), Handler)
print("Server running on port 8000")
server.serve_forever()
