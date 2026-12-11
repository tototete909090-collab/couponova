# Main's follow-up: swap the last Portals AliExpress links on both homepages for the
# Admitad route (same subid), and check the homestyler subid. Touches nothing else.
import pathlib, re

OLD = 'https://s.click.aliexpress.com/e/_c3xzgmmZ'
NEW = 'https://rzekl.com/g/1e8d1144941988290c2416525dc3e8/?ulp=https%3A%2F%2Fwww.aliexpress.com%2F&subid=codewafra-home-aliexpress'
DISPLAY = 'rzekl.com/g/1e8d1144941988290c2416525dc3e8/'
STYLE = ' style="max-width:min(100%,340px);overflow:hidden;text-overflow:ellipsis;white-space:nowrap"'

for f in ('index.html', 'en/index.html'):
    p = pathlib.Path(f)
    t = p.read_text(encoding='utf-8')
    n = t.count(OLD)
    assert n == 3, (f, 'expected 3 occurrences (anchor, copy button, store button), found %d' % n)
    t = t.replace(
        f'<a class="code-pill code-pill-url" href="{OLD}" target="_blank" rel="nofollow sponsored noopener">'
        f's.click.aliexpress.com/e/_c3xzgmmZ</a>',
        f'<a class="code-pill code-pill-url" href="{NEW}" target="_blank" rel="nofollow sponsored noopener"'
        f'{STYLE}>{DISPLAY}</a>')
    t = t.replace(f'data-copy-url="{OLD}"', f'data-copy-url="{NEW}"')
    t = t.replace(f'href="{OLD}"', f'href="{NEW}"')
    assert OLD not in t, f
    p.write_text(t, encoding='utf-8')
    print(f, 'portals occurrences swapped:', n, '| admitad home-aliexpress occurrences:', t.count(NEW))

# homestyler check: confirm its subid is already per-store
h = pathlib.Path('homestyler/index.html').read_text(encoding='utf-8')
bad = re.findall(r'subid=codewafra-home(?![-\w])', h)
print('homestyler generic home subids:', len(bad), '| codewafra-homestyler links:', h.count('subid=codewafra-homestyler'))

pathlib.Path('scripts/patch_links2.py').unlink(missing_ok=True)
print('done')
