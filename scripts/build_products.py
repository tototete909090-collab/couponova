# Builds /filmora/ and /pdfelement/ from the /systeme-io/ template, adds links on
# /wondershare/, adds a dated price table to /invideo/, updates sitemap.xml and
# llms.txt, then removes itself.
import json, pathlib, re

DATE = '11 ديسمبر 2026'
LINK_FILMORA = 'https://kjuzv.com/g/8u3trxihmw1988290c24ef655e4ac9/?subid=codewafra-filmora'
LINK_PDF = 'https://kjuzv.com/g/8u3trxihmw1988290c24ef655e4ac9/?subid=codewafra-pdfelement'
URL_F = 'https://codewafra.com/filmora/'
URL_P = 'https://codewafra.com/pdfelement/'


def ld(faqs):
    obj = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q,
                           "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + '\n  </script>'


def build(url, title, desc, og, ogd, eyebrow, h1, hero, label, link, cta, hint, main_html, faqs, base):
    t = pathlib.Path('systeme-io/index.html').read_text(encoding='utf-8')
    subs = [
        (r'<title>.*?</title>', f'<title>{title}</title>'),
        (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">'),
        (r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">'),
        (r'<link rel="alternate" hreflang="ar" href="[^"]*">', f'<link rel="alternate" hreflang="ar" href="{url}">'),
        (r'<link rel="alternate" hreflang="x-default" href="[^"]*">', f'<link rel="alternate" hreflang="x-default" href="{url}">'),
        (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{og}">'),
        (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{ogd}">'),
        (r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">'),
        (r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{og}">'),
        (r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{ogd}">'),
    ]
    for pat, new in subs:
        t, n = re.subn(pat, lambda m: new, t, count=1)
        assert n == 1, 'head field not replaced: ' + pat
    t, n = re.subn(r'<script type="application/ld\+json">.*?</script>', lambda m: ld(faqs), t, count=1, flags=re.S)
    assert n == 1, 'json-ld'
    body = f'''<main id="main">
<section class="hero">
  <div class="container">
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="hero-description">{hero}</p>
    <div class="offer-card">
      <p class="offer-label">{label}</p>
      <a class="offer-link" href="{link}" target="_blank" rel="nofollow sponsored noopener">{cta}</a>
      <p class="offer-hint">{hint}</p>
      <p class="offer-note">إفصاح: قد نحصل على عمولة على الاشتراكات التي تأتي من هذا الرابط، دون أي زيادة في السعر عليك.</p>
    </div>
  </div>
</section>
{main_html}
</main>'''
    t, n = re.subn(r'<main id="main">.*?</main>', lambda m: body, t, count=1, flags=re.S)
    assert n == 1, 'main'
    assert link in t, 'link missing'
    assert 'Systeme.io' not in t, 'template leftovers'
    assert t.rstrip().endswith('</html>')
    dst = pathlib.Path(base + '/index.html')
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(t, encoding='utf-8')
    print('wrote', dst, len(t))


# ---------------- Filmora ----------------
F_MAIN = f'''<section class="section" id="what">
  <div class="container">
    <h2>ما هي Filmora فعلاً</h2>
    <p>برنامج مونتاج فيديو لويندوز وماك، وله تطبيق موبايل. بيعمل قص وتركيب على تايم لاين، وتسجيل شاشة، وتصحيح ألوان، وتسميات توضيحية تلقائية، وترجمة فيديو، وإزالة ضوضاء وتنقية صوت، وأدوات ذكاء اصطناعي زي توليد فيديو من نص أو صورة، وإزالة عنصر من الفيديو، وتحسين جودة الفيديو. الموقع بيقول إن فيه أكتر من 2.9 مليون أصل إبداعي جوه البرنامج، ومكتبة مؤثرات وقوالب وموسيقى.</p>
    <p>الموقع نفسه عنده نسخة عربية على filmora.wondershare.com/ar/، وده بيسهّل على اللي بيشتغل بالعربي. وواجهة البرنامج نفسها جرّبها في النسخة المجانية قبل الدفع.</p>
  </div>
</section>

<section class="section" id="pricing">
  <div class="container">
    <h2>الأسعار والخطط</h2>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>الأسعار كما ظهرت في المتجر الرسمي في {DATE}. الصفحة فيها عروض خصم متغيرة، والسعر النهائي بيظهر عند الدفع حسب البلد والعملة.</caption>
        <thead>
          <tr><th>الخطة</th><th>السعر</th><th>أهم حاجة</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Free</strong></td><td dir="ltr">$0</td><td>تايم لاين أساسي، والتصدير بعلامة مائية</td></tr>
<tr><td><strong>Basic</strong></td><td>4.17 دولارًا شهريًا، تُدفع <span dir="ltr">$49.99</span> سنويًا</td><td>تصدير بدون علامة مائية، تصدير 4K، 100+ ميزة متقدمة، 500 محادثة AI Mate، 1 جيجا تخزين</td></tr>
<tr><td><strong>Advanced</strong></td><td>5.00 دولارات شهريًا، تُدفع <span dir="ltr">$59.99</span> سنويًا</td><td>كل حاجة في Basic + 1,000 كريدت ذكاء اصطناعي شهريًا + تحديثات ميزات AI</td></tr>
<tr><td><strong>Premium</strong></td><td>تركيبة: Advanced <span dir="ltr">$59.99</span> سنويًا + AI Credits <span dir="ltr">$9.99</span> شهريًا + Creative Assets <span dir="ltr">$99.99</span> سنويًا</td><td>Advanced مع كريدت إضافي ومكتبة الأصول الإبداعية</td></tr>
<tr><td><strong>Perpetual</strong></td><td><span dir="ltr">$79.99</span> مرة واحدة (ويندوز)</td><td>ترخيص دائم، 1,000 كريدت مرة واحدة، والتحديثات داخل Filmora 16</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">الأرقام فوق من المتجر الرسمي بتاريخ {DATE}. فيه عروض خصم بتتغير على الصفحة نفسها، فالسعر اللي هيظهر لك ممكن يختلف. والترخيص الدائم تحديثاته «داخل Filmora 16»، يعني الترقية لإصدار كبير جديد مش مضمونة في السعر ده.</p>
  </div>
</section>

<section class="section" id="who">
  <div class="container">
    <h2>لمين تنفع</h2>
    <ul>
      <li><strong>لو بتعمل محتوى سوشيال ميديا:</strong> قوالب وتسميات تلقائية وترجمة فيديو بتوفر وقت في كل فيديو.</li>
      <li><strong>لو بتنقل بين ويندوز وماك:</strong> نفس البرنامج على النظامين، والتطبيق على الموبايل.</li>
      <li><strong>لو بتبدأ وميزانيتك محدودة:</strong> Basic بيدي تصدير بدون علامة مائية و4K.</li>
      <li><strong>لو بتستخدم أدوات الذكاء الاصطناعي كتير:</strong> Advanced بيضيف 1,000 كريدت شهريًا.</li>
      <li><strong>لو مش بتحب الاشتراكات:</strong> فيه ترخيص دائم يُدفع مرة واحدة.</li>
    </ul>
  </div>
</section>

<section class="section" id="not">
  <div class="container">
    <h2>لمين ما تنفعش</h2>
    <ul>
      <li><strong>لو شغلك مونتاج سينمائي طويل:</strong> تحكم دقيق في اللون والصوت والـVFX بيحتاج برامج مونتاج متخصصة.</li>
      <li><strong>لو بتشتغل على لينكس:</strong> البرنامج لويندوز وماك وموبايل، ومش للينكس.</li>
      <li><strong>لو محتاج تعاون لحظي لفريق كبير على مشروع واحد:</strong> ده مش نقطة قوته المعلنة.</li>
      <li><strong>لو الميزانية لازم تكون ثابتة:</strong> الكريدت الإضافي ومكتبة الأصول تكلفة متغيرة مع الاستخدام.</li>
    </ul>
  </div>
</section>

<section class="section" id="check">
  <div class="container">
    <h2>قبل ما تدفع: خمسة أشياء</h2>
    <ol class="steps">
      <li><strong>إضافة الأصول التجريبية:</strong> فيه تجربة 14 يومًا لمكتبة الأصول الإبداعية، وبتتجدد تلقائيًا بـ19.99 دولارًا شهريًا لو ما اتلغتش، والبرنامج نفسه مش داخل فيها. شيل علامة الصح لو مش عايزها.</li>
      <li>نزّل النسخة المجانية وجرّب التصدير، لأن حدود التصدير والعلامة المائية هي الفرق الحقيقي.</li>
      <li>الخطة السنوية بتتجدد تلقائيًا، فاعرف خطوات الإلغاء قبل الدفع.</li>
      <li>شوف عدد الأجهزة المسموح بيها في الترخيص لو بتشتغل على جهازين.</li>
      <li>راجع سعر بلدك وعملتك عند الدفع، لأن الأرقام فوق من المتجر بالدولار.</li>
    </ol>
  </div>
</section>

<section class="section" id="unknown">
  <div class="container">
    <h2>ما لا نؤكده</h2>
    <p>لا نؤكد إن Filmora أسرع أو أفضل من غيرها، ولا جودة الإخراج النهائي، ولا إن كل الأدوات متاحة في كل بلد. ولا نؤكد سعرًا بعد {DATE}، ولا تفاصيل التحديثات في الترخيص الدائم بعد الإصدار الحالي. المرجع صفحة الشراء عندهم.</p>
  </div>
</section>

<section class="section" id="faq">
  <div class="container">
    <h2>أسئلة شائعة</h2>
    <div class="faq-list">{{FAQ}}</div>
  </div>
</section>

<section class="section" id="related">
  <div class="container">
    <h2>اقرأ أيضًا</h2>
    <p class="related-links"><a class="text-link" href="https://codewafra.com/pdfelement/">PDFelement: الأسعار والخطط</a> · <a class="text-link" href="https://codewafra.com/wondershare/">Wondershare: صفحة الشركة</a> · <a class="text-link" href="https://codewafra.com/capcut/">CapCut: الأسعار والخطط</a></p>
    <p class="small-text">إفصاح: هذه الصفحة لا تحمل كود خصم، وتحمل رابط إحالة قد نحصل منه على عمولة على الاشتراكات، دون أي زيادة في السعر عليك. كود وفرة موقع مستقل لا يتبع Wondershare ولا Filmora ولا يمثلها، والعلامات التجارية تعود إلى أصحابها.</p>
    <p class="small-text">آخر مراجعة لهذه الصفحة: {DATE}.</p>
  </div>
</section>'''

F_FAQS = [
    ('هل يوجد كود خصم Filmora؟',
     'لا يوجد كود خصم موثّق لدينا، ولا ننشر كودًا بلا إثبات. اللي في الصفحة هو الأسعار المعلنة في المتجر الرسمي بتاريخ 11 ديسمبر 2026، والعروض اللي بتظهر عند الدفع هي المرجع.'),
    ('كم سعر Filmora؟',
     'الخطة السنوية Basic بتظهر بـ4.17 دولارًا شهريًا تُدفع 49.99 دولارًا في السنة، وAdvanced بـ5 دولارات شهريًا تُدفع 59.99 دولارًا في السنة، والترخيص الدائم 79.99 دولارًا مرة واحدة. الأسعار من المتجر الرسمي في 11 ديسمبر 2026، وفيه عروض متغيرة.'),
    ('إيه الفرق بين Basic وAdvanced؟',
     'Basic فيها تصدير بدون علامة مائية وتصدير 4K و100+ ميزة متقدمة و1 جيجا تخزين. Advanced بتضيف 1,000 كريدت ذكاء اصطناعي شهريًا وتحديثات ميزات AI.'),
    ('إيه الحكاية في الترخيص الدائم؟',
     'الترخيص الدائم 79.99 دولارًا مرة واحدة لويندوز، والتحديثات اللي بيذكرها المتجر «داخل Filmora 16». يعني مش ترخيص لكل الإصدارات الجاية، فراجع ده قبل الشراء لو التحديثات مهمة لك.'),
    ('هل فيه نسخة مجانية؟',
     'أيوه، نسخة مجانية بتايم لاين أساسي، والتصدير فيها بعلامة مائية. الفرق الحقيقي اللي بتدفع عشانه هو التصدير والحدود.'),
    ('هل Filmora بالعربي؟',
     'الموقع عنده نسخة عربية على filmora.wondershare.com/ar/. وواجهة البرنامج نفسه جرّبها في النسخة المجانية قبل الدفع، لأننا ما جربناهاش بالكامل بالعربي.'),
    ('هل تحصلون على عمولة من هذه الصفحة؟',
     'نعم، قد نحصل على عمولة على الاشتراكات التي تتم من خلال رابط الإحالة في هذه الصفحة، دون أي زيادة في السعر عليك. ولا يوجد كود خصم في الصفحة.'),
]

# ---------------- PDFelement ----------------
P_MAIN = f'''<section class="section" id="what">
  <div class="container">
    <h2>ما هي PDFelement فعلاً</h2>
    <p>برنامج PDF لتحرير الملفات وتحويلها وتوقيعها إلكترونيًا، من نفس الشركة اللي بتعمل Filmora. بيعمل تحرير نص وصور جوه ملف الـPDF، وتحويل من وإلى صيغ تانية، ودمج وتقسيم، وتعبئة نماذج، وتوقيع إلكتروني، وقراءة نص من الصور (OCR)، وفيه نسخة سحابية وأدوات أونلاين.</p>
    <p>الموقع العربي للبرنامج على pdf.wondershare.ae، وده بيسهّل على اللي بيشتغل بالعربي. وواجهة البرنامج نفسه جرّبها في النسخة التجريبية قبل الدفع.</p>
  </div>
</section>

<section class="section" id="pricing">
  <div class="container">
    <h2>الأسعار والخطط</h2>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>أسعار ويندوز، للأفراد، على إعداد Cross-platform، من صفحة البيع الرسمية في {DATE}. الصفحة فيها خصومات متغيرة ومفتاح بين Cross-platform وSingle-platform.</caption>
        <thead>
          <tr><th>الخطة</th><th>السعر</th><th>ملاحظة</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Yearly</strong></td><td><span dir="ltr">$79.99</span> في السنة</td><td>بيتجدد تلقائيًا، وتقدر تلغي في أي وقت</td></tr>
<tr><td><strong>2-Year</strong></td><td><span dir="ltr">$109.99</span> لسنتين</td><td>بيتجدد يدويًا</td></tr>
<tr><td><strong>Perpetual</strong></td><td><span dir="ltr">$129.99</span> مرة واحدة</td><td>رسم لمرة واحدة، بدون تجديد</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">الصفحة بتعرض أسعار قائمة مشطوبة (129 و149 و159 دولارًا) والخصم عليها عرض متغير، والصفحة فيها بادج «وفّر لحد 79%». الأرقام اللي فوق هي اللي ظهرت في تبويب Cross-platform بتاريخ {DATE}. والترخيص الدائم بيدي إصدار معين، والتحديثات الكبيرة بعد كده مش مضمونة في السعر ده.</p>
  </div>
</section>

<section class="section" id="who">
  <div class="container">
    <h2>لمين تنفع</h2>
    <ul>
      <li><strong>لو بتشتغل على PDF أكتر من مرة في الأسبوع:</strong> تحرير مش قراءة بس، وده اللي بيفرق عن الأدوات المجانية.</li>
      <li><strong>لو محتاج توقيع إلكتروني وتعبئة نماذج:</strong> الاتنين جوه البرنامج.</li>
      <li><strong>لو بتشتغل على أكتر من جهاز:</strong> خطة Cross-platform.</li>
      <li><strong>لو مش بتحب الاشتراك:</strong> فيه ترخيص دائم يُدفع مرة واحدة.</li>
      <li><strong>لو بتتعامل مع مستندات فيها نص عربي مصوّر:</strong> جرّب OCR على ملف حقيقي قبل ما تدفع سنة.</li>
    </ul>
  </div>
</section>

<section class="section" id="not">
  <div class="container">
    <h2>لمين ما تنفعش</h2>
    <ul>
      <li><strong>لو كل اللي محتاجه تقرأ أو تطبع PDF:</strong> المتصفح أو أداة مجانية تكفي.</li>
      <li><strong>لو عندك فريق كبير بصلاحيات وسجلات تدقيق:</strong> خطط الفرق والتجارية هي اللي تناسب، مش خطة الفرد.</li>
      <li><strong>لو شغلك قايم على OCR عربي دقيق:</strong> جرّبه على ملف من شغلك قبل أي دفع.</li>
      <li><strong>لو محتاج تحويل دفعات كبيرة آليًا:</strong> راجع حدود الأتمتة في خطتك قبل الشراء.</li>
    </ul>
  </div>
</section>

<section class="section" id="check">
  <div class="container">
    <h2>قبل ما تدفع: خمسة أشياء</h2>
    <ol class="steps">
      <li>جرّب النسخة التجريبية على ملفاتك الحقيقية، خصوصًا OCR بالعربي.</li>
      <li>اتأكد إنك محتاج Cross-platform فعلًا ولا نظام واحد يكفي.</li>
      <li>الخطة السنوية بتتجدد تلقائيًا؛ اقرأ خطوات الإلغاء قبل الدفع.</li>
      <li>الترخيص الدائم مالوش تحديثات مستقبلية مضمونة، فاسألهم قبل الشراء.</li>
      <li>راجع السعر عند الدفع، لأن بادج الخصم والأسعار المشطوبة بتتغير.</li>
    </ol>
  </div>
</section>

<section class="section" id="unknown">
  <div class="container">
    <h2>ما لا نؤكده</h2>
    <p>لا نؤكد جودة OCR بالعربي، ولا سرعة التحويل، ولا إن البرنامج بيفتح كل ملفات PDF بدون مشاكل. ولا نؤكد سعرًا بعد {DATE}. المرجع صفحة الشراء عندهم.</p>
  </div>
</section>

<section class="section" id="faq">
  <div class="container">
    <h2>أسئلة شائعة</h2>
    <div class="faq-list">{{FAQ}}</div>
  </div>
</section>

<section class="section" id="related">
  <div class="container">
    <h2>اقرأ أيضًا</h2>
    <p class="related-links"><a class="text-link" href="https://codewafra.com/filmora/">Filmora: الأسعار والخطط</a> · <a class="text-link" href="https://codewafra.com/wondershare/">Wondershare: صفحة الشركة</a> · <a class="text-link" href="https://codewafra.com/capcut/">CapCut: الأسعار والخطط</a></p>
    <p class="small-text">إفصاح: هذه الصفحة لا تحمل كود خصم، وتحمل رابط إحالة قد نحصل منه على عمولة على الاشتراكات، دون أي زيادة في السعر عليك. كود وفرة موقع مستقل لا يتبع Wondershare ولا PDFelement ولا يمثلها، والعلامات التجارية تعود إلى أصحابها.</p>
    <p class="small-text">آخر مراجعة لهذه الصفحة: {DATE}.</p>
  </div>
</section>'''

P_FAQS = [
    ('هل يوجد كود خصم PDFelement؟',
     'لا يوجد كود خصم موثّق لدينا، ولا ننشر كودًا بلا إثبات. اللي في الصفحة هو الأسعار المعلنة في صفحة البيع الرسمية بتاريخ 11 ديسمبر 2026، والعروض اللي بتظهر عند الدفع هي المرجع.'),
    ('كم سعر PDFelement؟',
     'في تبويب Cross-platform للأفراد على ويندوز: السنوي 79.99 دولارًا، وسنتين 109.99 دولارًا، والترخيص الدائم 129.99 دولارًا مرة واحدة. الصفحة بتعرض أسعار قائمة أعلى وخصم متغير عليها، والسعر النهائي عند الدفع.'),
    ('إيه الفرق بين Cross-platform وSingle-platform؟',
     'Cross-platform بيدي الترخيص على أكتر من نظام، وSingle-platform لنظام واحد. الصفحة فيها مفتاح بينهم، والسعر ممكن يختلف، فاختار اللي يناسبك قبل الدفع.'),
    ('إيه الفرق بين الاشتراك والترخيص الدائم؟',
     'الاشتراك بيتجدد (السنوي تلقائيًا، وسنتين يدويًا). الترخيص الدائم رسم لمرة واحدة لإصدار معين، والتحديثات الكبيرة بعد كده مش مضمونة في السعر ده.'),
    ('هل فيه نسخة تجريبية؟',
     'أيوه، الصفحة بتعرض Free Trial. جرّبه على ملفاتك الحقيقية، وخصوصًا OCR بالعربي، قبل أي دفع.'),
    ('هل تحصلون على عمولة من هذه الصفحة؟',
     'نعم، قد نحصل على عمولة على الاشتراكات التي تتم من خلال رابط الإحالة في هذه الصفحة، دون أي زيادة في السعر عليك. ولا يوجد كود خصم في الصفحة.'),
]


def fill(main, faqs):
    return main.replace('{FAQ}', ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs))


build(URL_F,
      'Filmora: الأسعار والخطط ولمين تنفع | كود وفرة',
      'أسعار Filmora الرسمية في 11 ديسمبر 2026: المجانية، وBasic، وAdvanced، وPremium، والترخيص الدائم. وإيه اللي بتضيفه كل خطة، ولمين تنفع ومتى لا تنفع. لا كود خصم، ورابط إحالة معلن.',
      'Filmora: الأسعار والخطط ولمين تنفع',
      'أسعار الخطط والترخيص الدائم، والفرق بين Basic وAdvanced، وتحذير إضافة الأصول التجريبية، ولمين تنفع ومتى لا تنفع.',
      'CODE WAFRA · FILMORA',
      'Filmora: إيه هي، وأسعارها، ولمين تنفع',
      'لا يوجد كود خصم موثّق لدينا لـ Filmora. هذه مراجعة مستقلة: أسعار الخطط من المتجر الرسمي، والفرق بينها، ولمين تنفع ومتى لا تنفع.',
      'الرابط يفتح موقع Wondershare (صاحب Filmora) عبر رابط الإحالة الخاص بنا',
      LINK_FILMORA,
      'افتح موقع Filmora',
      'لا يوجد كود. فيه نسخة مجانية، والمدفوع يبدأ من 4.17 دولارًا شهريًا بنداء سنوي، وفيه ترخيص دائم بـ79.99 دولارًا.',
      fill(F_MAIN, F_FAQS), F_FAQS, 'filmora')

build(URL_P,
      'PDFelement: الأسعار والخطط ولمين تنفع | كود وفرة',
      'أسعار PDFelement الرسمية في 11 ديسمبر 2026: السنوي، وسنتين، والترخيص الدائم. وإيه الفرق بين Cross-platform وSingle-platform، ولمين تنفع ومتى لا تنفع. لا كود خصم، ورابط إحالة معلن.',
      'PDFelement: الأسعار والخطط ولمين تنفع',
      'أسعار الخطط والترخيص الدائم، والفرق بين Cross-platform وSingle-platform، ولمين تنفع ومتى لا تنفع.',
      'CODE WAFRA · PDFELEMENT',
      'PDFelement: إيه هي، وأسعارها، ولمين تنفع',
      'لا يوجد كود خصم موثّق لدينا لـ PDFelement. هذه مراجعة مستقلة: أسعار الخطط من صفحة البيع الرسمية، والفرق بينها، ولمين تنفع ومتى لا تنفع.',
      'الرابط يفتح موقع Wondershare (صاحب PDFelement) عبر رابط الإحالة الخاص بنا',
      LINK_PDF,
      'افتح موقع PDFelement',
      'لا يوجد كود. فيه نسخة تجريبية، والسنوي 79.99 دولارًا، والترخيص الدائم 129.99 دولارًا مرة واحدة.',
      fill(P_MAIN, P_FAQS), P_FAQS, 'pdfelement')

# ---------------- /wondershare/ : add links to the two new pages ----------------
w = pathlib.Path('wondershare/index.html')
wt = w.read_text(encoding='utf-8')
old_rel = '<p class="related-links"><a class="text-link" href="https://codewafra.com/glasseslit/">كود خصم Glasseslit</a>'
new_rel = ('<p class="related-links"><a class="text-link" href="https://codewafra.com/filmora/">Filmora: الأسعار والخطط</a> · '
           '<a class="text-link" href="https://codewafra.com/pdfelement/">PDFelement: الأسعار والخطط</a> · '
           '<a class="text-link" href="https://codewafra.com/glasseslit/">كود خصم Glasseslit</a>')
assert wt.count(old_rel) == 1, 'wondershare related links anchor missing'
wt = wt.replace(old_rel, new_rel)

anchor = '  </div>\n</section>\n<section class="section" id="plans">'
assert wt.count(anchor) == 1, 'wondershare section anchor missing'
newsec = ('  </div>\n</section>\n<section class="section" id="products">\n  <div class="container">\n'
          '    <h2>صفحات البرنامجين</h2>\n'
          '    <p>عندنا صفحتين مستقلتين بتفاصيل الأسعار والخطط: '
          '<a class="text-link" href="https://codewafra.com/filmora/">Filmora</a> و'
          '<a class="text-link" href="https://codewafra.com/pdfelement/">PDFelement</a>.</p>\n'
          '  </div>\n</section>\n<section class="section" id="plans">')
wt = wt.replace(anchor, newsec, 1)
w.write_text(wt, encoding='utf-8')
print('patched wondershare')

# ---------------- /invideo/ : add dated price table, fix the limits sentence ----------------
iv = pathlib.Path('invideo/index.html')
it = iv.read_text(encoding='utf-8')

price_section = f'''<section class="section" id="pricing">
  <div class="container">
    <h2>الأسعار والخطط</h2>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>الأسعار لكل مقعد، من صفحة الأسعار الرسمية في {DATE} مع اختيار الدفع السنوي. الصفحة وقتها كانت بتعرض بادجات خصم 50% و60%.</caption>
        <thead>
          <tr><th>الخطة</th><th>شهري</th><th>سنوي (لكل مقعد)</th><th>الكريدت</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Starter</strong></td><td dir="ltr">$20</td><td dir="ltr">$10/شهر = $120/سنة</td><td>400 كريدت شهريًا</td></tr>
<tr><td><strong>Plus</strong></td><td dir="ltr">$60</td><td dir="ltr">$24/شهر = $288/سنة</td><td>2,000 كريدت شهريًا</td></tr>
<tr><td><strong>Max</strong></td><td dir="ltr">$150</td><td dir="ltr">$60/شهر = $720/سنة</td><td>5,000 كريدت شهريًا</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">السعر لكل مقعد مش للحساب كله، والكريدت لكل مقعد كذلك. والصفحة نفسها بتعرض تقديرات: 400 كريدت تعادل 125 صورة تقريبًا من Nano Banana Pro أو 15 فيديو تقريبًا من Seedance 2 السريع، يعني الفيديو بيستهلك كريدت كبير. وخطة Starter مش فيها وصول لموديلات Seedance 2.5 و2.0، والوصول بيبدأ من Plus.</p>
  </div>
</section>

'''
anchor_iv = '<section class="section" id="before">'
assert it.count(anchor_iv) == 1, 'invideo before anchor missing'
it = it.replace(anchor_iv, price_section + anchor_iv, 1)

old_lim = ('لا نؤكد الأسعار الحالية ولا حصص الأرصدة ولا جودة الإخراج ولا أن الفيديو المولّد يناسب قناتك. '
           'صفحة الأسعار في الموقع هي المرجع.')
new_lim = (f'الأسعار اللي فوق منقولة من صفحة الأسعار الرسمية بتاريخ {DATE}، والأسعار بتتغير، '
           'والمرجع هو صفحة الدفع وقت الشراء. ولا نؤكد حصص الأرصدة ولا جودة الإخراج ولا أن الفيديو المولّد يناسب قناتك.')
assert it.count(old_lim) == 1, 'invideo limits sentence missing'
it = it.replace(old_lim, new_lim)

old_li = '<li><strong>الأرصدة.</strong>'
assert it.count(old_li) == 1, 'invideo bullets anchor missing'
it = it.replace(old_li, '<li><strong>السعر لكل مقعد.</strong> لو فريقك أكتر من مقعد، اضرب السعر في عدد المقاعد قبل ما تقارن الخطط.</li><li><strong>الأرصدة.</strong>', 1)
iv.write_text(it, encoding='utf-8')
print('patched invideo')

# ---------------- sitemap + llms ----------------
sm = pathlib.Path('sitemap.xml').read_text(encoding='utf-8')
for u in (URL_F, URL_P):
    if u not in sm:
        sm = sm.replace('</urlset>', '  <url><loc>%s</loc><lastmod>2026-12-11</lastmod></url>\n</urlset>' % u)
pathlib.Path('sitemap.xml').write_text(sm, encoding='utf-8')

ll = pathlib.Path('llms.txt').read_text(encoding='utf-8')
entries = [
    ('codewafra.com/filmora/', '- [كود خصم Filmora](https://codewafra.com/filmora/) — أسعار خطط Filmora من المتجر الرسمي: Basic وAdvanced وPremium والترخيص الدائم، والفرق بينها.'),
    ('codewafra.com/pdfelement/', '- [كود خصم PDFelement](https://codewafra.com/pdfelement/) — أسعار PDFelement: السنوي وسنتين والترخيص الدائم، والفرق بين Cross-platform وSingle-platform.'),
]
for key, entry in entries:
    if key not in ll:
        out = []
        for line in ll.split('\n'):
            out.append(line)
            if line.startswith('- [كود خصم Wondershare]'):
                out.append(entry)
        ll = '\n'.join(out)
pathlib.Path('llms.txt').write_text(ll, encoding='utf-8')

pathlib.Path('scripts/build_products.py').unlink()
print('done')
