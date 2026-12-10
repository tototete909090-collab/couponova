# Builds /systeme-io/ from the /elevenlabs/ page template, adds it to sitemap.xml
# and llms.txt, then removes itself.
import json, pathlib, re

DATE = '11 ديسمبر 2026'
LINK = 'https://systeme.io/?sa=sa02886262829ba695d05e35f2b96c3e864d5dfb4a'
URL = 'https://codewafra.com/systeme-io/'

TITLE = 'Systeme.io: إيه هي، وأسعارها، ولمين تنفع | كود وفرة'
DESC = 'مراجعة عربية مستقلة لـ Systeme.io: إيه اللي بتعمله، وأسعار الخطط وحدود جهات الاتصال، ولمين تنفع ومتى لا تنفع. لا كود خصم، ورابط إحالة معلن.'
OG = 'Systeme.io: إيه هي وأسعارها ولمين تنفع'
OGD = 'إيه اللي بتعمله المنصة فعلاً، أسعار الخطط وحدودها، ولمين تنفع ومتى لا تنفع.'

FAQS = [
    ('هل يوجد كود خصم Systeme.io؟',
     'لا يوجد كود خصم موثّق لدينا، ولا ننشر كودًا بلا إثبات. اللي نعرفه من صفحة الأسعار الرسمية هو الخطة المجانية الدائمة، والدفع السنوي بسعر عشرة أشهر أي شهرين مجانًا.'),
    ('كم سعر Systeme.io؟',
     'الأسعار الشهرية المعلنة في 11 ديسمبر 2026: المجانية صفر، وStartup 17 دولارًا، وWebinar 47 دولارًا، وUnlimited 97 دولارًا. الأسعار بالدولار، وصفحة الأسعار الرسمية هي المرجع لأنها تتغير.'),
    ('هل فيه خطة مجانية وإيه حدودها؟',
     'أيوه، والخطة المجانية دائمة ومش محتاجة بطاقة. فيها 2,000 جهة اتصال، و3 مسارات بيع، ودورة واحدة، ومدونة، وبرنامج أفليت واحد، ودومين مخصص واحد، وإرسال إيميلات غير محدود، لكن بقواعد أتمتة وحملات وطلاب أقل من الخطط المدفوعة.'),
    ('هل المنصة بتاخد نسبة من المبيعات؟',
     'صفحة الأسعار بتقول 0% رسوم معاملات على كل الخطط، والإيميلات غير محدودة على كل الخطط كذلك. أي رسوم دفع تبقى رسوم بوابة الدفع اللي بتستخدمها، ودي مش منشورة عندنا هنا.'),
    ('هل الواجهة بالعربي؟',
     'الموقع عنده نسخة عربية على systeme.io/ar. الواجهة داخل الحساب تقدر تجربها بنفسك في الخطة المجانية قبل ما تدفع أي حاجة، وده أضمن من أي وصف مننا.'),
    ('هل تحصلون على عمولة من هذه الصفحة؟',
     'نعم، قد نحصل على عمولة على الاشتراكات التي تتم من خلال رابط الإحالة في هذه الصفحة، دون أي زيادة في السعر عليك. ولا يوجد كود خصم في الصفحة.'),
]

MAIN = f'''<main id="main">
<section class="hero">
  <div class="container">
    <p class="eyebrow">CODE WAFRA · SYSTEME.IO</p>
    <h1>Systeme.io: إيه هي، وأسعارها، ولمين تنفع</h1>
    <p class="hero-description">لا يوجد كود خصم موثّق لدينا لـ Systeme.io. هذه مراجعة مستقلة: إيه اللي بتعمله المنصة فعلاً، وحدود كل خطة، ولمين تنفع ومتى لا تنفع.</p>
    <div class="offer-card">
      <p class="offer-label">الرابط يفتح موقع Systeme.io عبر رابط الإحالة الخاص بنا</p>
      <a class="offer-link" href="{LINK}" target="_blank" rel="nofollow sponsored noopener">افتح موقع Systeme.io</a>
      <p class="offer-hint">لا يوجد كود. الخطة المجانية دائمة وبلا بطاقة، والمدفوع يبدأ من 17 دولارًا شهريًا حسب صفحة الأسعار.</p>
      <p class="offer-note">إفصاح: قد نحصل على عمولة على الاشتراكات التي تأتي من هذا الرابط، دون أي زيادة في السعر عليك.</p>
    </div>
  </div>
</section>

<section class="section" id="what">
  <div class="container">
    <h2>ما هي Systeme.io فعلاً</h2>
    <p>منصة واحدة بتجمع أدوات بتتشرى عادة منفصلة: صفحات هبوط ومسارات بيع، وتسويق بالإيميل، ودورات أونلاين، ومدونة، وإدارة برنامج أفليت خاص بك، وأتمتة تسويق، ومجتمع، وتقويم حجوزات، وويبينار. الفكرة إنك تدير البيع والتسليم والمتابعة من مكان واحد بدل ما توصل أدوات ببعضها.</p>
    <p>كل الخطط بتشترك في نفس الأدوات الأساسية، والفرق بينها في الحدود — عدد جهات الاتصال وعدد المسارات والدورات — مش في الأدوات نفسها. ده كلام صفحة الأسعار بتاعتهم في {DATE}.</p>
    <p>الموقع عنده نسخة عربية على systeme.io/ar، وده بيسهّل على الفريق اللي بيشتغل بالعربي. لكن الواجهة داخل الحساب نفسه تجربها بنفسك في الخطة المجانية قبل أي دفع.</p>
  </div>
</section>

<section class="section" id="pricing">
  <div class="container">
    <h2>الأسعار والخطط</h2>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>الأسعار الشهرية بالدولار، من صفحة الأسعار الرسمية في {DATE}. تتغير، فراجع الصفحة قبل الشراء.</caption>
        <thead>
          <tr><th>الخطة</th><th>السعر الشهري</th><th>جهات الاتصال</th><th>ملاحظة</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Free</strong></td><td dir="ltr">$0</td><td dir="ltr">2,000</td><td>3 مسارات بيع، دورة واحدة، مدونة، برنامج أفليت واحد، دومين واحد</td></tr>
<tr><td><strong>Startup</strong></td><td dir="ltr">$17</td><td dir="ltr">5,000</td><td>10 مسارات بيع، 5 دورات</td></tr>
<tr><td><strong>Webinar</strong></td><td dir="ltr">$47</td><td dir="ltr">10,000</td><td>50 مسارًا، 20 دورة، وويبينار دائم</td></tr>
<tr><td><strong>Unlimited</strong></td><td dir="ltr">$97</td><td>بلا حد</td><td>مسارات ودورات وقواعد أتمتة بلا حد</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">كل الخطط فيها إرسال إيميلات غير محدود، و0% رسوم معاملات على المبيعات، وحسابات فرعية غير محدودة. والدفع السنوي بيساوي عشرة أضعاف السعر الشهري، أي شهران مجانًا، حسب الصفحة نفسها.</p>
  </div>
</section>

<section class="section" id="who">
  <div class="container">
    <h2>لمين تنفع</h2>
    <ul>
      <li><strong>لو بتبيع دورة أو منتج رقمي:</strong> مسار البيع والإيميل وتسليم المحتوى في مكان واحد، من غير ما توصل ثلاث أدوات ببعض.</li>
      <li><strong>لو عندك نشاط صغير وميزانيتك محدودة:</strong> الخطة المجانية دائمة وبلا بطاقة، والمدفوع يبدأ من 17 دولارًا شهريًا.</li>
      <li><strong>لو بتدير برنامج أفليت:</strong> إدارة المسوّقين بالعمولة جزء من المنصة، مش أداة خارجية.</li>
      <li><strong>لو بتدير أكتر من نشاط أو عميل:</strong> الحسابات الفرعية غير محدودة على كل الخطط.</li>
      <li><strong>لو فريقك بيشتغل بالعربي:</strong> الموقع عنده نسخة عربية، والواجهة تجربها قبل الدفع.</li>
    </ul>
  </div>
</section>

<section class="section" id="not">
  <div class="container">
    <h2>لمين ما تنفعش</h2>
    <ul>
      <li><strong>لو محتاج CRM بصلاحيات دقيقة لفرق كبيرة:</strong> المنصة بتبدأ من التسويق والبيع الرقمي، وده مش نفس عمق أدوات المبيعات المؤسسية. لو فريقك كبير ومحتاج صلاحيات معقدة، راجع ده الأول.</li>
      <li><strong>لو كل اللي محتاجه نشرة إيميل بسيطة:</strong> أداة إيميل متخصصة ممكن تكون أبسط لحالتك، ومش لازم تدفع مقابل أدوات مش هتستخدمها.</li>
      <li><strong>لو شغلك قايم على تكاملات عميقة مع أنظمة داخلية:</strong> راجع قائمة التكاملات اللي محتاجها قبل ما تنقل شغلك.</li>
      <li><strong>لو محتاج دعم فوري بالعربي على مدار الساعة:</strong> مش عندنا تأكيد لقنوات الدعم أو لغاتها، فاسألهم قبل الاشتراك.</li>
    </ul>
  </div>
</section>

<section class="section" id="check">
  <div class="container">
    <h2>قبل أن تدفع: خمسة أشياء تحسبها</h2>
    <ol class="steps">
      <li>عدد جهات الاتصال عندك أو المتوقع في سنة، لأن الخطط بتتقاس بيه أول حاجة.</li>
      <li>عدد المسارات والدورات اللي محتاجها فعلاً، مش اللي ممكن تحتاجها يومًا ما.</li>
      <li>هل محتاج الويبينار الدائم؟ لو أيوه، الفرق بين 17 و47 دولارًا هو اللي يحسم القرار.</li>
      <li>الدفع الشهري ولا السنوي: السنوي بيوفر شهرين لكنه بيتدفع مقدمًا بالكامل.</li>
      <li>بوابة الدفع اللي هتستخدمها ورسومها، لأن رسوم المنصة نفسها 0% لكن رسوم البوابة مش منشورة هنا.</li>
    </ol>
  </div>
</section>

<section class="section" id="unknown">
  <div class="container">
    <h2>ما لا نؤكده</h2>
    <p>لا نؤكد إن Systeme.io أسرع أو أفضل من غيرها، ولا إن الخطة المجانية هتكفي شغلك، ولا جودة الدعم أو سرعة الرد. لا نؤكد سعرًا بعد تاريخ هذه الصفحة، ولا ننشر كود خصم لأننا لا نملك كودًا موثّقًا.</p>
    <p>ما يمكنك الاعتماد عليه: صفحة الأسعار الرسمية، وحدود الخطط المنشورة فيها، وتجربتك أنت في الخطة المجانية قبل الدفع.</p>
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
    <p class="related-links"><a class="text-link" href="https://codewafra.com/elevenlabs/">ElevenLabs: الأسعار والكريدت</a> · <a class="text-link" href="https://codewafra.com/best-fashion-coupons/">مقارنة متاجر الأزياء</a> · <a class="text-link" href="https://codewafra.com/shein/">دليل رمز شي ان S4T32</a></p>
    <p class="small-text">إفصاح: هذه الصفحة لا تحمل كود خصم، وتحمل رابط إحالة قد نحصل منه على عمولة على الاشتراكات، دون أي زيادة في السعر عليك. كود وفرة موقع مستقل لا يتبع Systeme.io ولا يمثلها، والعلامات التجارية تعود إلى أصحابها.</p>
    <p class="small-text">آخر مراجعة لهذه الصفحة: {DATE}.</p>
  </div>
</section>
</main>'''


def ld(faqs):
    obj = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q,
                           "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + '\n  </script>'


t = pathlib.Path('elevenlabs/index.html').read_text(encoding='utf-8')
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
t = t.replace('8 ديسمبر 2026', DATE)
assert 'href="https://codewafra.com/elevenlabs/"' in t, 'elevenlabs related link missing'
assert t.count('ElevenLabs') == 1, 'unexpected ElevenLabs mentions'
assert LINK in t, 'referral link missing'
assert t.rstrip().endswith('</html>')

dst = pathlib.Path('systeme-io/index.html')
dst.parent.mkdir(parents=True, exist_ok=True)
dst.write_text(t, encoding='utf-8')

sm = pathlib.Path('sitemap.xml').read_text(encoding='utf-8')
loc = URL
if loc not in sm:
    sm = sm.replace('</urlset>', '  <url><loc>%s</loc><lastmod>2026-12-11</lastmod></url>\n</urlset>' % loc)
    pathlib.Path('sitemap.xml').write_text(sm, encoding='utf-8')

ll = pathlib.Path('llms.txt').read_text(encoding='utf-8')
entry = '- [كود خصم Systeme.io](https://codewafra.com/systeme-io/) — منصة واحدة بتجمع مسارات البيع والتسويق بالإيميل والدورات وبرنامج الأفليت، مع الخطة المجانية الدائمة وأسعار كل خطة.'
if 'codewafra.com/systeme-io/' not in ll:
    out = []
    for line in ll.split('\n'):
        out.append(line)
        if line.startswith('- [كود خصم Acer]'):
            out.append(entry)
    pathlib.Path('llms.txt').write_text('\n'.join(out), encoding='utf-8')

print('wrote systeme-io/index.html')
pathlib.Path('scripts/make_systeme.py').unlink()
