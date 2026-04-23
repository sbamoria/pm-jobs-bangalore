#!/usr/bin/env python3
"""
PM Jobs Bangalore – Local Dashboard Server
Run: python3 server.py
Then open: http://localhost:8765
"""

import http.server
import socketserver
import os
import webbrowser
import threading

PORT = 8765
DIR  = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)

    def log_message(self, format, *args):
        print(f"  [{self.address_string()}] {format % args}")

def open_browser():
    import time
    time.sleep(0.8)
    webbrowser.open(f"http://localhost:{PORT}")

print(f"\n🚀  PM Jobs Dashboard running at http://localhost:{PORT}")
print(f"📁  Serving files from: {DIR}")
print(f"    Press Ctrl+C to stop\n")

threading.Thread(target=open_browser, daemon=True).start()

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n✋  Server stopped.")
