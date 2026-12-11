#!/usr/bin/env python3
"""Regenerate sitemap lastmod values from the real last commit date of each page.

Safe by design: it only rewrites <lastmod> values of URLs already in sitemap.xml.
It never adds or removes a URL, so a mistake here cannot drop a page from the map.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITEMAP = ROOT / 'sitemap.xml'
BASE = 'https://codewafra.com/'


def page_path(url: str) -> str:
    rel = url[len(BASE):] if url.startswith(BASE) else ''
    if rel in ('', '/'):
        return 'index.html'
    if not rel.endswith('/'):
        rel += '/'
    return rel + 'index.html'


def last_commit_date(path: str) -> str:
    try:
        out = subprocess.run(
            ['git', 'log', '-1', '--format=%cs', '--', path],
            cwd=ROOT, capture_output=True, text=True, timeout=30,
        ).stdout.strip()
    except Exception:
        return ''
    return out if re.fullmatch(r'\d{4}-\d{2}-\d{2}', out or '') else ''


def main() -> int:
    if not SITEMAP.exists():
        print('sitemap.xml not found, nothing to do')
        return 0
    text = SITEMAP.read_text(encoding='utf-8')
    updated = kept = 0

    def fix(block: str) -> str:
        nonlocal updated, kept
        loc = re.search(r'<loc>([^<]+)</loc>', block)
        if not loc:
            return block
        url = loc.group(1).strip()
        date = last_commit_date(page_path(url))
        if not date:
            kept += 1
            return block
        new_block = re.sub(r'<lastmod>[^<]*</lastmod>', f'<lastmod>{date}</lastmod>', block)
        if new_block != block:
            updated += 1
        else:
            kept += 1
        return new_block

    new_text = re.sub(r'<url>.*?</url>', lambda m: fix(m.group(0)), text, flags=re.S)
    if new_text != text:
        SITEMAP.write_text(new_text, encoding='utf-8')
    print(f'lastmod updated: {updated}, unchanged: {kept}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
