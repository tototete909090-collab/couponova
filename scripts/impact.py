import os

TAG = '<meta name="Impact-site-verification" value="90f7fa60-aeed-4ff3-b438-c66e9fb3a3ba">'
n = 0
for r, ds, fs in os.walk('.'):
    if '.git' in r:
        continue
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(r, f)
        s = open(p, encoding='utf-8').read()
        if 'Impact-site-verification' in s or '</head>' not in s:
            continue
        i = s.find('</head>')
        open(p, 'w', encoding='utf-8').write(s[:i] + TAG + '\n' + s[i:])
        n += 1
print(n)
