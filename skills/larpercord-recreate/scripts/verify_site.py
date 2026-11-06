#!/usr/bin/env python3
"""Confere integridade da copia e arquivos locais referenciados por HTML/CSS."""
import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if value and (key in ('src', 'poster') or key == 'href'):
                self.refs.append(value)


def inspect(project, links_only=False):
    skill = Path(__file__).resolve().parents[1]
    manifest = json.loads((skill / 'references' / 'manifest.json').read_text(encoding='utf-8'))
    errors = []
    if not links_only:
        for rel, expected in manifest['sha256'].items():
            p = project / rel
            if not p.is_file():
                errors.append('Ausente: ' + rel)
            elif hashlib.sha256(p.read_bytes()).hexdigest() != expected:
                errors.append('Alterado: ' + rel)
    docs = (project / 'docs').resolve()
    if not (docs / 'index.html').is_file():
        errors.append('Ausente: docs/index.html')
    count = 0
    for p in sorted(docs.rglob('*')):
        if p.suffix not in ('.html', '.css'):
            continue
        text = p.read_text(encoding='utf-8')
        if p.suffix == '.html':
            parser = References()
            parser.feed(text)
            refs = parser.refs
        else:
            refs = [x.strip(' \t\r\n\'"') for x in re.findall(r'url\(([^)]+)\)', text)]
        for ref in refs:
            url = urlsplit(ref)
            if url.scheme or url.netloc or not url.path:
                continue
            path = unquote(url.path)
            if path.startswith('/larperCord/'):
                q = docs / path[len('/larperCord/'):]
            elif path.startswith('/'):
                q = docs / path.lstrip('/')
            else:
                q = p.parent / path
            q = q.resolve()
            count += 1
            if not q.is_relative_to(docs) or not q.exists():
                errors.append('%s -> %s' % (p.relative_to(docs), ref))
    return manifest, count, errors


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--project', required=True, type=Path)
    ap.add_argument('--links-only', action='store_true', help='Nao comparar arquivos com a versao preservada.')
    args = ap.parse_args()
    project = args.project.expanduser().resolve()
    manifest, count, errors = inspect(project, args.links_only)
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        print('%d problema(s).' % len(errors), file=sys.stderr)
        raise SystemExit(1)
    print('OK: %d referencias locais; %s.' % (count, 'integridade nao comparada' if args.links_only else '%d arquivos identicos' % len(manifest['sha256'])))
    print('Links externos, ancoras e comportamento no navegador exigem verificacao separada.')


if __name__ == '__main__':
    main()
