import os

OLD = '<meta name="Impact-site-verification" value="90f7fa60-aeed-4ff3-b438-c66e9fb3a3ba">'
NEW = '<meta name="Impact-site-verification" value="74759ef7-0924-4c3f-9d0d-20336f454527">'
n = 0
for r, ds, fs in os.walk('.'):
    if '.git' in r:
        continue
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(r, f)
        s = open(p, encoding='utf-8').read()
        if OLD not in s or '74759ef7' in s:
            continue
        i = s.find(OLD) + len(OLD)
        open(p, 'w', encoding='utf-8').write(s[:i] + '\n' + NEW + s[i:])
        n += 1
print(n)
