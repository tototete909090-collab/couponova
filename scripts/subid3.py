import pathlib
import re

p = pathlib.Path('index.html')
t = p.read_text(encoding='utf-8')
pat = re.compile(r'href="(https://[^"/]+/g/[A-Za-z0-9]+1988290c24[A-Za-z0-9]+/)(\?[^"]*)?(")')
n = [0]

def repl(m):
    base, query, quote = m.group(1), m.group(2) or '', m.group(3)
    if 'subid=' in query:
        return m.group(0)
    n[0] += 1
    sep = '&' if query else '?'
    return 'href="%s%s%ssubid=codewafra-home%s' % (base, query, sep, quote)

p.write_text(pat.sub(repl, t), encoding='utf-8')
print('homepage links tagged:', n[0])
pathlib.Path('scripts/subid3.py').unlink()
