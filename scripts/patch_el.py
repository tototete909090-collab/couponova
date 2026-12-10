import pathlib, re
p = pathlib.Path('elevenlabs/index.html')
t = p.read_text(encoding='utf-8')
R = [
 ("لا يوجد كود خصم موثّق لدينا لـ ElevenLabs، ولا رابط إحالة ننشره. هذه مراجعة مستقلة",
  "لا يوجد كود خصم موثّق لدينا لـ ElevenLabs. هذه مراجعة مستقلة"),
 ("الرابط يفتح موقع ElevenLabs الرسمي، بلا تتبع",
  "الرابط يفتح موقع ElevenLabs عبر رابط الإحالة الخاص بنا"),
 ('<a class="offer-link" href="https://elevenlabs.io/" target="_blank" rel="noopener">افتح موقع ElevenLabs</a>',
  '<a class="offer-link" href="https://try.elevenlabs.io/h48w19p7zstv" target="_blank" rel="nofollow sponsored noopener">افتح موقع ElevenLabs</a>'),
 ("إفصاح: لا نحصل على عمولة من هذه الصفحة، ولا يوجد كود أو رابط إحالة منّا إلى ElevenLabs.",
  "إفصاح: قد نحصل على عمولة على الاشتراكات التي تأتي من هذا الرابط، دون أي زيادة في السعر عليك."),
 ("لا. لا يوجد كود ولا رابط إحالة ولا عمولة لنا على هذه الصفحة. لو صار لنا رابط إحالة لاحقًا سنكتبه هنا بصراحة مع الإفصاح.",
  "نعم، قد نحصل على عمولة على الاشتراكات التي تتم من خلال رابط الإحالة في هذه الصفحة، دون أي زيادة في السعر عليك. ولا يوجد كود خصم في الصفحة."),
 ("إفصاح: هذه الصفحة لا تحمل كودًا ولا رابط تتبع لـ ElevenLabs، ولا نحصل منها على عمولة. كود وفرة موقع مستقل",
  "إفصاح: هذه الصفحة لا تحمل كود خصم، وتحمل رابط إحالة قد نحصل منه على عمولة على الاشتراكات، دون أي زيادة في السعر عليك. كود وفرة موقع مستقل"),
 ("لا كود خصم ولا رابط إحالة.",
  "لا كود خصم، ورابط إحالة معلن."),
]
for old, new in R:
    n = t.count(old)
    assert n >= 1, 'missing: ' + old[:40]
    t = t.replace(old, new)
    print(f'replaced x{n}: {old[:45]}')
p.write_text(t, encoding='utf-8')
print('done; leftover bad phrases:', t.count('لا رابط إحالة'), t.count('بلا تتبع'), t.count('لا نحصل على عمولة'), t.count('لا نحصل منها على عمولة'))
pathlib.Path('scripts/patch_el.py').unlink()
