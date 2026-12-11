# Main: unify the English homepage AliExpress subid with the rest of the English homepage.
import pathlib
OLD = 'subid=codewafra-home-aliexpress'
NEW = 'subid=codewafra-en-aliexpress'
p = pathlib.Path('en/index.html')
t = p.read_text(encoding='utf-8')
n = t.count(OLD)
assert n == 3, 'expected 3 occurrences in en/index.html, found %d' % n
t = t.replace(OLD, NEW)
assert OLD not in t
p.write_text(t, encoding='utf-8')
print('en/index.html aliExpress subids switched to en:', n, '| remaining home-aliexpress:', t.count(OLD))
pathlib.Path('scripts/patch_links3.py').unlink(missing_ok=True)
print('done')
