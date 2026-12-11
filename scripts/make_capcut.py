# Builds /capcut/ from the /systeme-io/ page template, adds it to sitemap.xml
# and llms.txt, then removes itself.
import json, pathlib, re

DATE = '11 ديسمبر 2026'
LINK = 'https://vxrlm.com/g/yql92s6edn1988290c24a2384364af/?ulp=https%3A%2F%2Fwww.capcut.com%2F'
URL = 'https://codewafra.com/capcut/'

TITLE = 'CapCut: إيه هي، وCapCut Pro، وأسعارها، ولمين تنفع | كود وفرة'
DESC = 'مراجعة عربية مستقلة لـ CapCut وCapCut Pro: إيه اللي بتعمله، وأسعار الخطط والكريدت، ولمين تنفع ومتى لا تنفع. لا كود خصم، ورابط إحالة معلن.'
OG = 'CapCut: إيه هي وCapCut Pro وأسعارها ولمين تنفع'
OGD = 'إيه اللي بتضيفه خطة Pro، وأسعار الخطط، وتكلفة الكريدت والتوليد، ولمين تنفع ومتى لا تنفع.'

FAQS = [
    ('هل يوجد كود خصم CapCut؟',
     'لا يوجد كود خصم موثّق لدينا، ولا ننشر كودًا بلا إثبات. اللي في الصفحة هو الأسعار المعلنة على صفحة الأسعار الرسمية بتاريخ 11 ديسمبر 2026، والتجربة المجانية اللي صفحتهم بتذكرها.'),
    ('كم سعر CapCut Pro؟',
     'صفحة الأسعار في 11 ديسمبر 2026 بتعرض Pro بـ19.99 دولارًا شهريًا أو 179.99 دولارًا سنويًا. والصفحة نفسها بتقول إن الأسعار للاسترشاد فقط، وإن السعر النهائي والضرائب والعروض بتظهر بعد تسجيل الدخول، فاعتمد على اللي تشوفه في صفحة الدفع.'),
    ('إيه الفرق بين Pro وUltra؟',
     'صفحة الأسعار بتلخص الفرق في الكريدت والمزايا: Pro فيها 1,200 كريدت شهريًا، وUltra فيها 8,645 كريدت شهريًا و«كل حاجة في Pro» بالإضافة لمزايا ذكاء اصطناعي حصرية، بسعر 79 دولارًا شهريًا أو 900 دولارًا سنويًا. الفرق ميزة بميزة مش منشور بالتفصيل في صفحتنا، فراجع صفحة المزايا عندهم.'),
    ('هل فيه خطة مجانية؟',
     'أيوه. الخطة المجانية بسعر صفر وبتشمل قوالب مجانية وأدوات تعديل أساسية، من غير كارت. الأدوات المتقدمة والكريدت الشهري للتوليد بالذكاء الاصطناعي في الخطط المدفوعة.'),
    ('هل فيه تجربة مجانية للـPro؟',
     'صفحة الأسعار بتقول إن المستخدمين الجدد يقدروا يبدأوا تجربة 7 أيام للـPro من غير كارت، ويلغوا في أي وقت قبل ما تنتهي. والصفحة نفسها بتنبه إن توفر التجربة بيختلف حسب المنطقة والمنصة وقناة الدفع والعرض الحالي، فاتأكد من التفاصيل اللي بتظهر لك عند الدفع.'),
    ('هل CapCut بالعربي؟',
     'الموقع عنده نسخة عربية على capcut.com/ar-eg، وفيه اختيار للغة العربية. لكن واجهة التطبيق نفسه جربها بنفسك قبل ما تدفع، لأننا ما جربناهاش بالكامل بالعربي.'),
    ('هل تحصلون على عمولة من هذه الصفحة؟',
     'نعم، قد نحصل على عمولة على الاشتراكات التي تتم من خلال رابط الإحالة في هذه الصفحة، دون أي زيادة في السعر عليك. ولا يوجد كود خصم في الصفحة.'),
]

MAIN = f'''<main id="main">
<section class="hero">
  <div class="container">
    <p class="eyebrow">CODE WAFRA · CAPCUT</p>
    <h1>CapCut: إيه هي، وCapCut Pro، وأسعارها، ولمين تنفع</h1>
    <p class="hero-description">لا يوجد كود خصم موثّق لدينا لـ CapCut. هذه مراجعة مستقلة: إيه اللي بتعمله CapCut فعلاً، وإيه اللي بتضيفه خطة Pro، وأسعار الخطط، ولمين تنفع ومتى لا تنفع.</p>
    <div class="offer-card">
      <p class="offer-label">الرابط يفتح موقع CapCut عبر رابط الإحالة الخاص بنا</p>
      <a class="offer-link" href="{LINK}" target="_blank" rel="nofollow sponsored noopener">افتح موقع CapCut</a>
      <p class="offer-hint">لا يوجد كود. فيه خطة مجانية، وPro بيبدأ من 19.99 دولارًا شهريًا، وصفحتهم بتذكر تجربة 7 أيام للـPro.</p>
      <p class="offer-note">إفصاح: قد نحصل على عمولة على الاشتراكات التي تأتي من هذا الرابط، دون أي زيادة في السعر عليك.</p>
    </div>
  </div>
</section>

<section class="section" id="what">
  <div class="container">
    <h2>ما هي CapCut فعلاً</h2>
    <p>أداة تعديل فيديو وصور، بتشتغل من المتصفح على الويب ومن تطبيق على الكمبيوتر والموبايل. فيها قص وتركيب، وقوالب جاهزة، وتسميات توضيحية تلقائية، وتوليد صوت من النص، وإزالة خلفية، وأدوات توليد صور وفيديو بالذكاء الاصطناعي. الهدف إنك تطلع محتوى لليوتيوب والإنستجرام والريلز والشورتس من مكان واحد.</p>
    <p>النسخة المجانية فيها قوالب مجانية وأدوات تعديل أساسية. الخطط المدفوعة بتفتح القوالب المميزة وأدوات Pro ومزايا الذكاء الاصطناعي، وكل خطة مدفوعة معاها كريدت شهري للتوليد ومساحة تخزين 1 تيرا بايت. ده كلام صفحة الأسعار بتاعتهم في {DATE}.</p>
    <p>الموقع عنده نسخة عربية على capcut.com/ar-eg، وفيه اختيار للغة العربية، وده بيسهّل على اللي بيشتغل بالعربي.</p>
  </div>
</section>

<section class="section" id="pro">
  <div class="container">
    <h2>إيه اللي بتضيفه خطة Pro</h2>
    <ul>
      <li><strong>كريدت شهري:</strong> 1,200 كريدت كل شهر للتوليد بالذكاء الاصطناعي، ومعاك خيار شراء كريدت إضافي.</li>
      <li><strong>القوالب المميزة:</strong> كل القوالب المميزة مفتوحة، مش القوالب المجانية بس.</li>
      <li><strong>أدوات Pro ومزايا الذكاء الاصطناعي:</strong> صفحة الأسعار بتسميها «كل مزايا Pro المميزة» و«الوصول لمزايا الذكاء الاصطناعي».</li>
      <li><strong>مساحة تخزين:</strong> 1 تيرا بايت.</li>
      <li><strong>Ultra:</strong> فيها كل حاجة في Pro، بالإضافة لمزايا ذكاء اصطناعي حصرية، والكريدت بيطلع لـ8,645 في الشهر.</li>
      <li><strong>Team:</strong> مزايا Pro لكل المقاعد، بالإضافة لـBrand Kit، والكريدت بيتحسب لكل مقعد.</li>
    </ul>
    <p class="small-text muted">الوصف فوق ملخص من صفحة الأسعار الرسمية. قائمة المزايا الكاملة ميزة بميزة موجودة عندهم في صفحة المزايا، ومش بننقلها هنا لأننا ما راجعناهاش سطر بسطر.</p>
  </div>
</section>

<section class="section" id="pricing">
  <div class="container">
    <h2>الأسعار والخطط</h2>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>الأسعار بالدولار كما تظهر على صفحة الأسعار الرسمية في {DATE}. الصفحة نفسها بتقول إن الأسعار للاسترشاد فقط، وإن السعر النهائي والضرائب والعروض بتظهر بعد تسجيل الدخول.</caption>
        <thead>
          <tr><th>الخطة</th><th>شهري</th><th>سنوي</th><th>أهم حاجة</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Free</strong></td><td dir="ltr">$0</td><td dir="ltr">$0</td><td>قوالب مجانية وأدوات تعديل أساسية</td></tr>
<tr><td><strong>Pro</strong></td><td dir="ltr">$19.99</td><td dir="ltr">$179.99</td><td>1,200 كريدت شهريًا، كل القوالب المميزة، 1 تيرا تخزين</td></tr>
<tr><td><strong>Ultra</strong></td><td dir="ltr">$79</td><td dir="ltr">$900</td><td>كل حاجة في Pro + مزايا ذكاء اصطناعي حصرية، 8,645 كريدت</td></tr>
<tr><td><strong>Team</strong></td><td>من <span dir="ltr">$12.49</span> للمقعد</td><td>من <span dir="ltr">$107.5</span> للمقعد</td><td>مزايا Pro لكل المقاعد + Brand Kit، والكريدت لكل مقعد</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">سعر Team للمقعد بيتغير حسب عدد المقاعد، وصفحة الأسعار بتعرض أكتر من سعر حسب الفريق (مقعدين، 5، 7، 10، 30)، وبتقول إن فيه خصم يظهر بعد تسجيل الدخول. الأرقام فوق لأقل عدد مقاعد معروض.</p>
  </div>
</section>

<section class="section" id="credits">
  <div class="container">
    <h2>نقطة مهمة: الاشتراك مش كل التكلفة</h2>
    <p>الكريدت الشهري مش بلا حد. صفحة الأسعار بتعرض أمثلة زي «توليد لحد 240 ثانية بجودة 720p» في خطة Pro، وبتعرض كمان سعر بالثانية لموديلات توليد معينة يبدأ من 0.12 دولار للثانية في الشهر الأول. يعني لو شغلك قايم على توليد فيديو بالذكاء الاصطناعي، احسب تكلفة التوليد جنب سعر الاشتراك، مش الاشتراك لوحده.</p>
    <p>التعديل العادي (قص، تركيب، قوالب، نصوص، صوت من النص) مش محتاج كريدت. التوليد هو اللي بيتحاسب بالكريدت أو بالثانية.</p>
  </div>
</section>

<section class="section" id="who">
  <div class="container">
    <h2>لمين تنفع</h2>
    <ul>
      <li><strong>لو بتعمل محتوى سوشيال ميديا بانتظام:</strong> القوالب والتسميات التلقائية بتوفر وقت في كل فيديو.</li>
      <li><strong>لو بتبدأ وميزانيتك محدودة:</strong> الخطة المجانية بتديك قوالب وأدوات أساسية من غير كارت.</li>
      <li><strong>لو بتشتغل من الموبايل أكتر من الكمبيوتر:</strong> فيه تطبيق، ومش لازم تقعد على جهاز.</li>
      <li><strong>لو بتعمل إعلانات قصيرة لمشروع صغير:</strong> القوالب والترجمة التلقائية بتخلي إنتاج الفيديو أسرع.</li>
      <li><strong>لو فريقك بيشتغل بالعربي:</strong> الموقع عنده نسخة عربية، والواجهة تجربها قبل الدفع.</li>
    </ul>
  </div>
</section>

<section class="section" id="not">
  <div class="container">
    <h2>لمين ما تنفعش</h2>
    <ul>
      <li><strong>لو شغلك مونتاج طويل ومعقد:</strong> أفلام أو إعلانات تلفزيونية بتحتاج تحكم دقيق في اللون والصوت والـVFX، وده مجال برامج المونتاج المتخصصة.</li>
      <li><strong>لو الميزانية لازم تكون ثابتة:</strong> الكريدت الإضافي وسعر التوليد بالثانية تكلفة متغيرة مع الاستخدام.</li>
      <li><strong>لو محتاج دعم مؤسسي باتفاقية مستوى خدمة:</strong> مش عندنا تأكيد لقنوات الدعم أو لوجود اتفاقية مستوى خدمة، فاسألهم قبل الاشتراك.</li>
      <li><strong>لو محتاج قص بسيط مرة كل شهر:</strong> المجاني أو أداة أبسط ممكن تكفيك، ومش لازم تدفع لخطة مش هتستخدم أدواتها.</li>
    </ul>
  </div>
</section>

<section class="section" id="check">
  <div class="container">
    <h2>قبل أن تدفع: خمسة أشياء تحسبها</h2>
    <ol class="steps">
      <li>ابدأ بتجربة الـ7 أيام للـPro لو متاحة في منطقتك، وجرب الأدوات اللي محتاجها فعلاً قبل الدفع.</li>
      <li>احسب الكريدت الشهري على شغل عادي، مش على أحسن شهر عندك.</li>
      <li>لو بتستخدم توليد الفيديو بالذكاء الاصطناعي، احسب تكلفة الثانية جنب الاشتراك.</li>
      <li>شهري ولا سنوي: السنوي بيوفر لكنه بيتدفع مرة واحدة، وراجع شروط الإلغاء والاسترداد عندهم.</li>
      <li>السعر اللي تشوفه بعد تسجيل الدخول هو المرجع، لأنه بيختلف بالضرائب والعروض والمنطقة.</li>
    </ol>
  </div>
</section>

<section class="section" id="unknown">
  <div class="container">
    <h2>ما لا نؤكده</h2>
    <p>لا نؤكد إن CapCut أسرع أو أفضل من غيرها، ولا جودة النتيجة النهائية، ولا إنها بديل كامل لبرامج المونتاج الاحترافية. لا نؤكد هل الفيديو المصدّر من الخطة المجانية عليه علامة مائية، ولا تفاصيل الفرق بين Pro وUltra ميزة بميزة.</p>
    <p>لا نؤكد سعرًا بعد تاريخ هذه الصفحة، ولا إن التجربة المجانية متاحة في كل بلد وعلى كل منصة، لأن صفحتهم نفسها بتقول إن ده بيختلف حسب المنطقة والمنصة وقناة الدفع والعرض الحالي. ولا ننشر كود خصم لأننا لا نملك كودًا موثّقًا.</p>
    <p>ما يمكنك الاعتماد عليه: صفحة الأسعار الرسمية، والملخص اللي نقلناه منها بتاريخ {DATE}، وتجربتك أنت قبل الدفع.</p>
  </div>
</section>

<section class="section" id="faq">
  <div class="container">
    <h2>أسئلة شائعة</h2>
    <div class="faq-list">{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQS)}</div>
  </div>
</section>

<section class="section" id="related">
  <div class="container">
    <h2>اقرأ أيضًا</h2>
    <p class="related-links"><a class="text-link" href="https://codewafra.com/elevenlabs/">ElevenLabs: الأسعار والكريدت</a> · <a class="text-link" href="https://codewafra.com/systeme-io/">Systeme.io: إيه هي وأسعارها</a> · <a class="text-link" href="https://codewafra.com/shein/">دليل رمز شي ان S4T32</a></p>
    <p class="small-text">إفصاح: هذه الصفحة لا تحمل كود خصم، وتحمل رابط إحالة قد نحصل منه على عمولة على الاشتراكات، دون أي زيادة في السعر عليك. كود وفرة موقع مستقل لا يتبع CapCut ولا يمثلها، والعلامات التجارية تعود إلى أصحابها.</p>
    <p class="small-text">آخر مراجعة لهذه الصفحة: {DATE}.</p>
  </div>
</section>
</main>'''


def ld(faqs):
    obj = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q,
                           "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + '\n  </script>'


t = pathlib.Path('systeme-io/index.html').read_text(encoding='utf-8')
subs = [
    (r'<title>.*?</title>', f'<title>{TITLE}</title>'),
    (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">'),
    (r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL}">'),
    (r'<link rel="alternate" hreflang="ar" href="[^"]*">', f'<link rel="alternate" hreflang="ar" href="{URL}">'),
    (r'<link rel="alternate" hreflang="x-default" href="[^"]*">', f'<link rel="alternate" hreflang="x-default" href="{URL}">'),
    (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{OG}">'),
    (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{OGD}">'),
    (r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{URL}">'),
    (r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{OG}">'),
    (r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{OGD}">'),
]
for pat, new in subs:
    t, n = re.subn(pat, lambda m: new, t, count=1)
    assert n == 1, 'head field not replaced: ' + pat

t, n = re.subn(r'<script type="application/ld\+json">.*?</script>', lambda m: ld(FAQS), t, count=1, flags=re.S)
assert n == 1, 'json-ld not replaced'
t, n = re.subn(r'<main id="main">.*?</main>', lambda m: MAIN, t, count=1, flags=re.S)
assert n == 1, 'main not replaced'
assert 'Systeme.io' in t and t.count('Systeme.io') == 1, 'unexpected Systeme.io mentions'
assert t.count('CapCut') > 20, 'capcut copy missing'
assert LINK in t, 'referral link missing'
assert '39%' not in t and '٣٩' not in t and 'عمولة 39' not in t, 'commission figure leaked'
assert t.rstrip().endswith('</html>')

dst = pathlib.Path('capcut/index.html')
dst.parent.mkdir(parents=True, exist_ok=True)
dst.write_text(t, encoding='utf-8')

sm = pathlib.Path('sitemap.xml').read_text(encoding='utf-8')
if URL not in sm:
    sm = sm.replace('</urlset>', '  <url><loc>%s</loc><lastmod>2026-12-11</lastmod></url>\n</urlset>' % URL)
    pathlib.Path('sitemap.xml').write_text(sm, encoding='utf-8')

ll = pathlib.Path('llms.txt').read_text(encoding='utf-8')
entry = '- [كود خصم CapCut](https://codewafra.com/capcut/) — أداة تعديل فيديو وصور بالذكاء الاصطناعي، مع أسعار CapCut Pro وUltra وTeam وتكلفة الكريدت الشهري.'
if 'codewafra.com/capcut/' not in ll:
    out = []
    for line in ll.split('\n'):
        out.append(line)
        if line.startswith('- [كود خصم Systeme.io]'):
            out.append(entry)
    pathlib.Path('llms.txt').write_text('\n'.join(out), encoding='utf-8')

print('wrote capcut/index.html')
pathlib.Path('scripts/make_capcut.py').unlink()
