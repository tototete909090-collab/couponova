import pathlib
p = pathlib.Path('llms.txt')
t = p.read_text(encoding='utf-8')
anchor = '- [كود خصم CapCut](https://codewafra.com/capcut/)'
assert t.count(anchor) == 1, 'anchor missing'
add = [
    '- [كود خصم Filmora](https://codewafra.com/filmora/) — أسعار خطط Filmora من المتجر الرسمي: Basic وAdvanced وPremium والترخيص الدائم، والفرق بينها، وتحذير إضافة الأصول التجريبية.',
    '- [كود خصم PDFelement](https://codewafra.com/pdfelement/) — أسعار PDFelement: السنوي وسنتين والترخيص الدائم، والفرق بين Cross-platform وSingle-platform.',
]
lines = t.split('\n')
out = []
for line in lines:
    out.append(line)
    if line.startswith(anchor):
        for a in add:
            if a.split('](')[1].split(')')[0] not in t:
                out.append(a)
t2 = '\n'.join(out)
p.write_text(t2, encoding='utf-8')
print('added; filmora:', 'codewafra.com/filmora/' in t2, 'pdf:', 'codewafra.com/pdfelement/' in t2)
pathlib.Path('scripts/patch_llms.py').unlink()
