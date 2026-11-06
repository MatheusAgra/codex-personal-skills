#!/usr/bin/env python3
"""Mostra docs/ localmente sob /larperCord/, incluindo a pagina 404 original."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit


class Handler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        parts = urlsplit(path)
        clean = parts.path
        if clean.startswith('/larperCord/'):
            clean = clean[len('/larperCord'):]
        return super().translate_path(clean)

    def do_GET(self):
        if urlsplit(self.path).path in ('/', '/larperCord'):
            self.send_response(302)
            self.send_header('Location', '/larperCord/')
            self.end_headers()
            return
        super().do_GET()

    def send_error(self, code, message=None, explain=None):
        page = Path(self.directory) / '404.html'
        if code != 404 or not page.is_file():
            return super().send_error(code, message, explain)
        body = page.read_bytes()
        self.send_response(404)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(body)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--project', required=True, type=Path)
    ap.add_argument('--port', type=int, default=8000)
    args = ap.parse_args()
    docs = args.project.expanduser().resolve() / 'docs'
    if not (docs / 'index.html').is_file():
        ap.error('Nao foi encontrado docs/index.html no projeto.')
    server = ThreadingHTTPServer(('127.0.0.1', args.port), partial(Handler, directory=str(docs)))
    print('Site: http://127.0.0.1:%s/larperCord/' % server.server_port, flush=True)
    print('Encerrar: Ctrl+C', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == '__main__':
    main()
