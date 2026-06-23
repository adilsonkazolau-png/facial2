#!/usr/bin/env python3
"""
Servidor local para Captura Facial
Executa com: python3 INICIAR_SERVIDOR.py
Depois abre: http://localhost:8000/captura_facial_v4.html
"""
import http.server, webbrowser, threading, os, sys

PORT = 8000
DIR  = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)
    def log_message(self, fmt, *args):
        pass  # silencioso

def open_browser():
    import time; time.sleep(1.2)
    webbrowser.open(f'http://localhost:{PORT}/captura_facial_v4.html')

print(f"\n✅  Servidor iniciado em http://localhost:{PORT}")
print(f"📂  A servir ficheiros de: {DIR}")
print(f"🌐  A abrir o browser automaticamente...")
print(f"\n    Prima Ctrl+C para parar.\n")

threading.Thread(target=open_browser, daemon=True).start()
try:
    http.server.HTTPServer(('', PORT), Handler).serve_forever()
except KeyboardInterrupt:
    print("\n⏹  Servidor parado.")
