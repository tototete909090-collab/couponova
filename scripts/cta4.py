import pathlib
p = pathlib.Path('cartlow/index.html')
t = p.read_text(encoding='utf-8')
old = '<a class="offer-link" href="https://cartlow.com/"'
new = '<a class="offer-link" href="https://codeaven.com/g/fwpzfqk1lc1988290c24a18e383dce/"'
assert t.count(old) == 1, 'offer-link anchor count: %d' % t.count(old)
assert new not in t
t = t.replace(old, new)
assert t.count('codeaven.com/g/fwpzfqk1lc1988290c24a18e383dce') == 1
assert t.rstrip().endswith('</html>')
p.write_text(t, encoding='utf-8')
print('cartlow AR offer link switched to the partner deeplink')
pathlib.Path('scripts/cta4.py').unlink()
