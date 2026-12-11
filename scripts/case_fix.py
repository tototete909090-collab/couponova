# Case-fix: a catch-all 404 that redirects a wrong-case path to its lowercase twin,
# plus explicit stubs for the two paths the outside review found (/EN/ and /Shein/).
import pathlib

STUB = '''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,follow">
<title>جارٍ التحويل… | Redirecting</title>
<link rel="canonical" href="{target}">
<meta http-equiv="refresh" content="0; url={target}">
<style>
  body {{ margin:0; background:#0b0b0b; color:#f2f2f2; font-family:system-ui,-apple-system,"Segoe UI",Arial,sans-serif;
    display:flex; min-height:100vh; align-items:center; justify-content:center; text-align:center; padding:24px; }}
  a {{ color:#f2c94c; }}
  p {{ line-height:1.9; font-size:16px; }}
</style>
</head>
<body>
<main>
  <p>الصفحة الصحيحة هي <a href="{target}">{target}</a></p>
  <p>This page has moved: <a href="{target}">{target}</a></p>
</main>
<script>location.replace({js_target});</script>
</body>
</html>
'''

NOT_FOUND = '''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>الصفحة غير موجودة | Page not found | كود وفرة</title>
<style>
  body { margin:0; background:#0b0b0b; color:#f2f2f2; font-family:system-ui,-apple-system,"Segoe UI",Arial,sans-serif;
    display:flex; min-height:100vh; align-items:center; justify-content:center; text-align:center; padding:24px; }
  h1 { font-size:clamp(1.4rem,4vw,2rem); margin:0 0 12px; }
  p { line-height:1.9; font-size:16px; opacity:.9; margin:0 0 10px; }
  a { color:#f2c94c; }
  .links { margin-top:18px; display:flex; gap:14px; justify-content:center; flex-wrap:wrap; }
</style>
</head>
<body>
<main>
  <h1>الصفحة غير موجودة</h1>
  <p>الرابط اللي فتحته مش موجود على الموقع. جرّب من الرئيسية.</p>
  <p>This page does not exist. Start from the home page.</p>
  <div class="links">
    <a href="https://codewafra.com/">الرئيسية</a>
    <a href="https://codewafra.com/en/">English home</a>
  </div>
</main>
<script>
(function () {
  var path = location.pathname;
  var lower = path.toLowerCase();
  if (lower === path) { return; }
  var target = lower + location.search + location.hash;
  try {
    fetch(lower, { method: 'HEAD' }).then(function (r) {
      if (r && r.ok) { location.replace(target); }
    }).catch(function () {});
  } catch (e) {}
})();
</script>
</body>
</html>
'''

pathlib.Path('404.html').write_text(NOT_FOUND, encoding='utf-8')

for dirname, target in (('EN', 'https://codewafra.com/en/'), ('Shein', 'https://codewafra.com/shein/')):
    d = pathlib.Path(dirname)
    d.mkdir(exist_ok=True)
    js = "'" + target.replace("'", "\\'") + "'"
    (d / 'index.html').write_text(STUB.format(target=target, js_target=js), encoding='utf-8')
    print('wrote', dirname + '/index.html ->', target)

pathlib.Path('scripts/case_fix.py').unlink(missing_ok=True)
print('done')
