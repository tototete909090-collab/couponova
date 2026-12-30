#!/usr/bin/env python3
"""Offline, read-only checks for generated public HTML and coupon data."""
from pathlib import Path
from urllib.parse import urlparse, unquote
from html.parser import HTMLParser
import json
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://codewafra.com/'
PREFIX = '/'
GENERATED = ['index.html', 'en/index.html', 'en/shein/index.html', 'shein/index.html', 'shein/how-to-use/index.html', 'en/shein/how-to-use/index.html', 'shein/new-user-code/index.html', 'en/shein/new-user-code/index.html', 'shein/ramadan-2027/index.html', 'en/shein/ramadan-2027/index.html', 'shein/eid-al-fitr-2027/index.html', 'en/shein/eid-al-fitr-2027/index.html', 'editorial-policy/index.html']

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_head = False
        self.in_script = False
        self.script = ''
        self.schemas = []
        self.links = []
        self.canonical = []
        self.alternates = {}
        self.description = None
        self.lang = None
        self.h1s = 0
        self.copies = []
        self.text = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'head': self.in_head = True
        if tag == 'html': self.lang = a.get('lang')
        if tag == 'h1': self.h1s += 1
        if tag == 'script' and a.get('type') == 'application/ld+json':
            assert self.in_head, 'JSON-LD outside head'
            self.in_script = True
            self.script = ''
        if tag == 'meta' and a.get('name') == 'description':
            assert self.in_head, 'Description outside head'
            self.description = a.get('content')
        if tag == 'link' and a.get('rel') == 'canonical':
            assert self.in_head, 'Canonical outside head'
            self.canonical.append(a['href'])
        if tag == 'link' and a.get('hreflang'):
            assert self.in_head
            self.alternates[a['hreflang']] = a['href']
        if a.get('data-copy'): self.copies.append(a['data-copy'])
        if tag in ['a', 'link'] and a.get('href'): self.links.append(a['href'])
        if tag in ['script', 'img'] and a.get('src'): self.links.append(a['src'])
    def handle_endtag(self, tag):
        if tag == 'head': self.in_head = False
        if tag == 'script' and self.in_script:
            self.schemas.append(json.loads(self.script))
            self.in_script = False
    def handle_data(self, value):
        if self.in_script: self.script += value
        elif not self.in_head: self.text.append(value)


def file_for_url(url):
    path = urlparse(url).path
    assert path.startswith(PREFIX), f'Wrong project path: {url}'
    relative = unquote(path[len(PREFIX):])
    target = ROOT / relative
    if not relative or path.endswith('/'): target = target / 'index.html'
    return target

pages = {}
for name in GENERATED:
    source = (ROOT / name).read_text(encoding='utf-8')
    assert source.lstrip().lower().startswith('<!doctype html>'), name
    assert '```' not in source, name
    assert 'H3RAW' not in source, name
    assert 'couponova.cfd' not in source, name
    assert '/couponova/' not in source and 'tototete909090-collab.github.io' not in source, name
    assert 'مجرّبة عالميًا' not in source, name
    assert 'verified_working' not in source, name
    p = Page(); p.feed(source)
    assert p.h1s == 1, name
    assert p.description and len(p.canonical) == 1, name
    expected = BASE + (name[:-10] if name.endswith('index.html') else name)
    assert p.canonical[0] == expected, (name, p.canonical, expected)
    # Pages now list many store codes; the SHEIN code must be present and
    # every copy target non-empty. The editorial policy page lists no codes.
    assert all(p.copies), (name, p.copies)
    assert p.copies == [] if name == 'editorial-policy/index.html' else 'S4T32' in p.copies, (name, p.copies)
    for url in p.links:
        u = urlparse(url)
        if u.scheme in ['data', 'mailto', 'tel']: continue
        if u.netloc and u.netloc != urlparse(BASE).netloc: continue
        if url.startswith('#'): continue
        assert file_for_url(url).exists(), (name, url)
    visible = ' '.join(' '.join(p.text).split())
    for schema in p.schemas:
        for value in schema.get('@graph', [schema]):
            assert value.get('@type') not in ['Product', 'Offer', 'AggregateRating']
            if value.get('@type') == 'FAQPage':
                for q in value['mainEntity']:
                    assert q['name'] in visible, (name, q['name'])
                    assert q['acceptedAnswer']['text'] in visible, (name, q['name'])
    pages[p.canonical[0]] = p
    print('PASS', name)

for url, p in pages.items():
    if p.lang in ['ar', 'en'] and ('en' if p.lang == 'ar' else 'ar') in p.alternates:
        other = p.alternates['en' if p.lang == 'ar' else 'ar']
        assert other in pages, (url, other)
        assert pages[other].alternates[p.lang] == url, (url, other)
        assert pages[other].alternates['x-default'] == p.alternates['x-default']

urls = [loc.text for loc in ET.parse(ROOT / 'sitemap.xml').getroot().findall('{http://www.sitemaps.org/schemas/sitemap/0.9}url/{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
# The site has grown well past the original nine pages (190 at last count);
# require uniqueness and no accidental mass deletion instead of a fixed total.
assert len(urls) == len(set(urls)) and len(urls) >= 190, len(urls)
assert all(url.startswith(BASE) and '/couponova/' not in url and file_for_url(url).exists() for url in urls)
for url in urls:
    p = Page(); p.feed(file_for_url(url).read_text())
    assert p.canonical == [url], (url, p.canonical)
    for target in p.links:
        u = urlparse(target)
        if u.scheme in ['data', 'mailto', 'tel'] or target.startswith('#') or (u.netloc and u.netloc != urlparse(BASE).netloc):
            continue
        assert '/couponova/' not in target and file_for_url(target).exists(), (url, target)
assert 'Sitemap: ' + BASE + 'sitemap.xml' in (ROOT / 'robots.txt').read_text()
assert (ROOT / 'CNAME').read_text().strip() == 'codewafra.com'
assert set(pages).issubset(urls)
assert 'https://codewafra.com/shein/new-user-code/' in urls

data = json.loads((ROOT / 'data/coupons.json').read_text())
assert data['primaryCode'] == 'S4T32'
assert [c['code'] for c in data['coupons'] if c['published']] == ['S4T32']
c = data['coupons'][0]
assert c['type'] == 'app_search_campaign' and c['displayedDiscount'] is None
assert c['testedAt'] is None and not c['recordingDateVerified']
assert c['country'] == 'SA' and c['countrySource'] == 'site_owner_statement'
assert not c['countrySelectionShownInVideo'] and data['primaryMarket'] == 'SA'
assert not c['checkoutDiscountVerified'] and not c['worldwideAvailabilityVerified']
assert [(v['discountPercent'], v['minimumSpend'], v['maximumDiscount']) for v in c['observedCoupons']] == [(50,79,40),(40,179,80)]
assert all(v['minimumSpendOperator'] == '>' and v['expiresAt'] is None and not v['currentlyAvailableVerified'] for v in c['observedCoupons'])
d = c['dateEvidence']
assert d['reportedTestDate'] == '2026-11-15' and d['displayedTime'] == '4:51'
assert d['ownerStatesScreenshotBelongsToVideo']
assert not d['independentlyLinkedToCouponVideo'] and not d['hasTrustedCaptureMetadata']
assert not d['amPmShown'] and not d['timeZoneShown'] and not d['gregorianYearExplicitlyShown']
image = ROOT / d['imagePath']
assert image.exists() and image.stat().st_size < 100000
import hashlib
assert hashlib.sha256(image.read_bytes()).hexdigest() == d['imageSha256']
for filename in ['google2c23bd2d5c0b31da.html', 'googlebfdc6b4f70c32d24.html', 'googled7bbaa4017a2a308.html']:
    assert (ROOT / filename).exists(), filename
for filename in ['google2c23bd2d5c0b31da (8).html', 'google2c23bd2d5c0b31da .html']:
    assert not (ROOT / filename).exists(), filename
print(f'PASS data, reciprocal hreflang, {len(urls)} sitemap URLs and verification file retained')
