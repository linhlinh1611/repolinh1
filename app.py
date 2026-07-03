from http.server import BaseHTTPRequestHandler, HTTPServer
import threading
import time

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"app OK")
        else:
            self.send_response(404)
            self.end_headers()

def write_logs():
    i = 0
    while True:
        print("APP_LOG_LINE", i, "X" * 5000, flush=True)
        i += 1
        time.sleep(0.05)

threading.Thread(target=write_logs, daemon=True).start()

HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
