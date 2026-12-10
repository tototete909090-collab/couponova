import pathlib

JOBS = [
    ('cartlow/index.html', 'https://codeaven.com/g/fwpzfqk1lc1988290c24a18e383dce/',
     'https://codeaven.com/g/fwpzfqk1lc1988290c24a18e383dce/?subid=codewafra-cartlow'),
    ('victorias-secret/index.html', 'https://bywiola.com/g/qi3tcmqhk21988290c245b775d128d/',
     'https://bywiola.com/g/qi3tcmqhk21988290c245b775d128d/?subid=codewafra-victorias-secret'),
    ('en/victorias-secret/index.html', 'https://bywiola.com/g/qi3tcmqhk21988290c245b775d128d/',
     'https://bywiola.com/g/qi3tcmqhk21988290c245b775d128d/?subid=codewafra-en-victorias-secret'),
]

for path, old, new in JOBS:
    p = pathlib.Path(path)
    t = p.read_text(encoding='utf-8')
    assert t.count(old) == 1, '%s: %d hits' % (path, t.count(old))
    assert 'subid=' not in t, path + ': subid already present'
    p.write_text(t.replace(old, new), encoding='utf-8')
    print('tagged', path)
pathlib.Path('scripts/subid1.py').unlink()
