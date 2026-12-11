# Link fixes ordered by Main: one affiliate route per store on the AliExpress pages,
# and per-store subids on the homepage. Touches nothing else.
import pathlib, re

PORTALS = 'https://s.click.aliexpress.com/e/_c3xzgmmZ'
AR_LINK = 'https://rzekl.com/g/1e8d1144941988290c2416525dc3e8/?ulp=https%3A%2F%2Fwww.aliexpress.com%2F&subid=codewafra-aliexpress'
EN_LINK = 'https://rzekl.com/g/1e8d1144941988290c2416525dc3e8/?ulp=https%3A%2F%2Fwww.aliexpress.com%2F&subid=codewafra-en-aliexpress'

for path, new in (('aliexpress/index.html', AR_LINK), ('en/aliexpress/index.html', EN_LINK)):
    p = pathlib.Path(path)
    t = p.read_text(encoding='utf-8')
    n = t.count(PORTALS)
    assert n == 2, (path, 'expected 2 portals links, found %d' % n)
    assert new in t, (path, 'admitad link missing')
    t = t.replace(PORTALS, new)
    assert PORTALS not in t
    p.write_text(t, encoding='utf-8')
    print(path, 'portals links swapped:', n, '| admitad anchors now:', t.count(new))

# ---- homepage subids ----
BY_ID = {
    'gf807z8tar1988290c24312b8f391a': 'chicme',
    '5brfq9vg0i1988290c24b7da7466f8': 'eyewa',
    'o8vhdobxgs1988290c24414deb9469': 'dkny',
    'hphyrzofyp1988290c247801e98dae': 'globalyo',
    'pm1aev55cl1988290c24219aa26f6f': 'alibaba',
    'quh26xvvn81988290c244413e8fc1b': 'the-luxury-closet',
    '2k0ixkhyho1988290c24fc61652cc0': 'huawei-uae',
    'efmcw9mw1i1988290c24c31d685009': 'lg-saudi',
    'gpx4rqbpkb1988290c24dda4f3f08f': 'jumbo-ae',
    'd4cxpno5dd1988290c245d13f15f75': 'honor-uae',
    'yzzx0gmxy01988290c243791d3d079': 'govee',
}
p = pathlib.Path('index.html')
t = p.read_text(encoding='utf-8')
before = t.count('subid=codewafra-home')

# H&M has two deeplinks that share one id; the Saudi one carries ?ulp=
t = t.replace('hzlo6dpe2b1988290c241b24ab9504/?ulp=https%3A%2F%2Fsa.hm.com%2F&subid=codewafra-home',
              'hzlo6dpe2b1988290c241b24ab9504/?ulp=https%3A%2F%2Fsa.hm.com%2F&subid=codewafra-home-hm-saudi')
t = t.replace('hzlo6dpe2b1988290c241b24ab9504/?subid=codewafra-home',
              'hzlo6dpe2b1988290c241b24ab9504/?subid=codewafra-home-hm-uae')
for dep_id, slug in BY_ID.items():
    t = t.replace(f'{dep_id}/?subid=codewafra-home', f'{dep_id}/?subid=codewafra-home-{slug}')

left = len(re.findall(r'subid=codewafra-home(?![\\w-])', t))
assert left == 0, 'leftover generic home subids: %d' % left
p.write_text(t, encoding='utf-8')
print('homepage subid occurrences before:', before)
for slug in ['chicme', 'eyewa', 'hm-uae', 'hm-saudi', 'dkny', 'globalyo', 'alibaba', 'the-luxury-closet',
             'huawei-uae', 'lg-saudi', 'jumbo-ae', 'honor-uae', 'govee']:
    print('  codewafra-home-%s: %d' % (slug, t.count('codewafra-home-%s"' % slug)))

pathlib.Path('scripts/patch_links.py').unlink(missing_ok=True)
print('done')
