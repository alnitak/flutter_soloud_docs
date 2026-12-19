#!/usr/bin/env python3
"""Checks what `npx @docs.page/cli check` does not: the #anchors of the
internal links, and the redirects of docs.json.

usage: python3 tools/check_links.py     (from the repository root)

An anchor is the heading in lower case, without punctuation and underscores,
with a hyphen for each run of spaces: "Audio Codec & Streaming Support on
Web" is #audio-codec-streaming-support-on-web. The rule was checked against
the anchors of the rendered site.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / 'docs'


def slug(heading):
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', heading)   # links: keep the text
    text = re.sub(r'<[^>]*>', '', text.replace('`', '')).lower()   # <platform> is dropped
    text = re.sub(r'[^a-z0-9\s-]', '', text)                       # so are _ and punctuation
    return re.sub(r'[\s-]+', '-', text.strip())


def route(page):
    r = '/' + page.relative_to(DOCS).as_posix()[:-len('.mdx')]
    return re.sub(r'/index$', '', r) or '/'


def headings(page):
    ids, fenced = [], False
    for line in page.read_text().split('\n'):
        if line.lstrip().startswith('```'):
            fenced = not fenced
        m = re.match(r'^#{2,6}\s+(.+?)\s*$', line)
        if m and not fenced:
            ids.append(slug(m.group(1)))
    return ids


def main():
    pages = sorted(DOCS.rglob('*.mdx'))
    anchors = {route(p): set(headings(p)) for p in pages}
    errors = []
    for p in pages:
        here, fenced = route(p), False
        for n, line in enumerate(p.read_text().split('\n'), 1):
            if line.lstrip().startswith('```'):
                fenced = not fenced
            if fenced:
                continue
            for m in re.finditer(r'(?<!!)\[[^\]]*\]\(([^)\s]+)\)|href="([^"]+)"', line):
                target = m.group(1) or m.group(2)
                if re.match(r'[a-z]+:', target) or not target.startswith(('/', '#')):
                    continue
                path, _, anchor = target.partition('#')
                path = (path.rstrip('/') or '/') if path else here
                if path not in anchors:
                    errors.append(f'{p.relative_to(ROOT)}:{n} no page {target}')
                elif anchor and anchor not in anchors[path]:
                    errors.append(f'{p.relative_to(ROOT)}:{n} no heading for {target}')

    config = json.loads((ROOT / 'docs.json').read_text())
    for old, new in config.get('redirects', {}).items():
        if (old.rstrip('/') or '/') in anchors:
            errors.append(f'docs.json: redirect from {old}, but a page exists there (the redirect is ignored)')
        if new.startswith('/') and (new.partition('#')[0].rstrip('/') or '/') not in anchors:
            errors.append(f'docs.json: redirect {old} -> {new}, which is not a page')

    def hrefs(items):
        for item in items:
            if 'href' in item:
                yield item['href']
            yield from hrefs(item.get('pages', []))

    for href in hrefs(config.get('sidebar', [])):
        if href.startswith('/') and (href.rstrip('/') or '/') not in anchors:
            errors.append(f'docs.json: sidebar entry {href} is not a page')
    listed = {h.rstrip('/') or '/' for h in hrefs(config.get('sidebar', []))}
    for r in sorted(set(anchors) - listed):
        errors.append(f'docs.json: page {r} is not in the sidebar')

    print('\n'.join(errors) if errors else 'No broken anchors, redirects or sidebar entries.')
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
