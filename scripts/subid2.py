import pathlib
import re

pat = re.compile(r'href="(https://[^"/]+/g/[A-Za-z0-9]+1988290c24[A-Za-z0-9]+/)(\?[^"]*)?(")')
total_pages, total_links = 0, 0
for p in sorted(pathlib.Path('.').rglob('index.html')):
    parts = list(p.parts)[:-1]
    if not parts or parts[0] in ('assets', 'scripts', 'locales', 'data'):
        continue
    slug = '-'.join(parts)
    sub = 'codewafra-' + slug
    t = p.read_text(encoding='utf-8')
    n = [0]

    def repl(m):
        base, query, quote = m.group(1), m.group(2) or '', m.group(3)
        if 'subid=' in query:
            return m.group(0)
        sep = '&' if query else '?'
        n[0] += 1
        return 'href="%s%s%ssubid=%s%s' % (base, query, sep, sub, quote)

    new = pat.sub(repl, t)
    if n[0]:
        p.write_text(new, encoding='utf-8')
        total_pages += 1
        total_links += n[0]
        print('%s: %d link(s) -> %s' % (p.as_posix(), n[0], sub))
print('pages:', total_pages, 'links:', total_links)
pathlib.Path('scripts/subid2.py').unlink()
