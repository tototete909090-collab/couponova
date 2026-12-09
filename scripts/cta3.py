# Restores the Admitad deeplink on the English AliExpress page as a secondary
# link, mirroring the placement used on the Arabic page. Removes itself after running.
import pathlib

P = pathlib.Path('en/aliexpress/index.html')
LINK = 'https://rzekl.com/g/1e8d1144941988290c2416525dc3e8/?ulp=https%3A%2F%2Fwww.aliexpress.com%2F'
ANCHOR = '  <section class="section" id="code">'
BLOCK = ('<a class="discount-cta" href="' + LINK + '" target="_blank" rel="nofollow sponsored noopener">'
         'Open AliExpress through our partner link</a>\n\n')

s = P.read_text(encoding='utf-8')
assert s.count(ANCHOR) == 1, 'anchor count ' + str(s.count(ANCHOR))
assert 'rzekl.com/g/1e8d1144' not in s, 'partner link already present'
s = s.replace(ANCHOR, BLOCK + ANCHOR)
assert s.count('rzekl.com/g/1e8d1144') == 1
P.write_text(s, encoding='utf-8')
print('inserted partner link into', P)
pathlib.Path('scripts/cta3.py').unlink()
