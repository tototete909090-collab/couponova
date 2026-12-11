import pathlib
p = pathlib.Path('capcut/index.html')
t = p.read_text(encoding='utf-8')
R = [
 ('<h1>CapCut: إيه هي، وCapCut Pro، وأسعارها، ولمين تنفع</h1>',
  '<h1>CapCut: إيه هي، وأسعارها، ولمين تنفع</h1>'),
 ('<h2>إيه اللي بتضيفه خطة Pro</h2>',
  '<h2>إيه CapCut Pro وإيه اللي بتضيفه</h2>'),
]
for old, new in R:
    n = t.count(old)
    assert n == 1, 'missing: ' + old[:60]
    t = t.replace(old, new)
    print('replaced:', old[:50])
p.write_text(t, encoding='utf-8')
print('h1 now:', t.split('<h1>')[1].split('</h1>')[0])
pathlib.Path('scripts/patch_capcut.py').unlink()
