import os

PORTALS = 'https://s.click.aliexpress.com/e/_c3xzgmmZ'
ADMITAD = 'https://rzekl.com/g/1e8d1144941988290c2416525dc3e8/?ulp=https%3A%2F%2Fwww.aliexpress.com%2F'
ULP = {
    'honor-uae': ('https://zallj.com/g/d4cxpno5dd1988290c245d13f15f75/',
                  'https://zallj.com/g/d4cxpno5dd1988290c245d13f15f75/?ulp=https%3A%2F%2Fwww.honor.com%2F'),
    'jumbo-ae': ('https://grfpr.com/g/gpx4rqbpkb1988290c24dda4f3f08f/',
                 'https://grfpr.com/g/gpx4rqbpkb1988290c24dda4f3f08f/?ulp=https%3A%2F%2Fwww.jumbo.ae%2F'),
    'nazih': ('https://wpmsx.com/g/ymc795qmu01988290c246cde95af8d/',
              'https://wpmsx.com/g/ymc795qmu01988290c246cde95af8d/?ulp=https%3A%2F%2Fnazih.sa%2F'),
    'the-deal-outlet': ('https://bywiola.com/g/wjw0v6sq2u1988290c24b6c5579bcf/',
                        'https://bywiola.com/g/wjw0v6sq2u1988290c24b6c5579bcf/?ulp=https%3A%2F%2Fwww.thedealoutlet.com%2F'),
    'the-luxury-closet': ('https://ad.admitad.com/g/quh26xvvn81988290c244413e8fc1b/',
                          'https://ad.admitad.com/g/quh26xvvn81988290c244413e8fc1b/?ulp=https%3A%2F%2Ftheluxurycloset.com%2F'),
}
SUN_OLD = 'https://www.sunsky-online.com/'
SUN_NEW = 'https://dorinebeaumont.com/g/7npkd4cs1i1988290c24869a299fda/?ulp=https%3A%2F%2Fwww.sunsky-online.com%2F'

# 1. AliExpress primary buttons back to the Portals link
for p in ('aliexpress/index.html', 'en/aliexpress/index.html'):
    s = open(p, encoding='utf-8').read()
    old = '<a class="button" href="%s"' % ADMITAD
    new = '<a class="button" href="%s"' % PORTALS
    print(p, 'buttons->portals', s.count(old))
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

# 2. Tier 1 deeplinks
for slug, (old, new) in ULP.items():
    for p in (slug + '/index.html', 'en/' + slug + '/index.html'):
        if not os.path.exists(p):
            print('MISSING', p)
            continue
        s = open(p, encoding='utf-8').read()
        print(p, 'ulp', s.count(old))
        open(p, 'w', encoding='utf-8').write(s.replace(old, new))

# 3. Sunsky tracking link
p = 'sunsky/index.html'
s = open(p, encoding='utf-8').read()
print(p, 'sunsky', s.count('href="%s"' % SUN_OLD))
open(p, 'w', encoding='utf-8').write(s.replace('href="%s"' % SUN_OLD, 'href="%s"' % SUN_NEW))
