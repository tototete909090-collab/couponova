# Builds the Acer store pages (AR + EN) from the Glasseslit page template,
# adds them to sitemap.xml and llms.txt, then removes itself.
import pathlib, re

LINK = 'https://bywiola.com/g/u0s9j5myap1988290c243fb6d05805/?ulp=https%3A%2F%2Fstore.acer.com%2F'

AR_MAIN = r'''<main id="main">
<section class="hero">
<div class="container">
<p class="eyebrow">CODE WAFRA &middot; ACER</p>
<h1>كود خصم Acer</h1>
<p class="hero-description">لا نملك كود خصم متحققاً لـ Acer. الرابط أدناه يفتح متجر Acer الرسمي عبر برنامج الشراكة، والسعر النهائي والشحن والضمان تحددها صفحة المتجر نفسها.</p>
<div class="offer-card">
<p class="offer-label">الرابط يفتح متجر Acer الرسمي عبر برنامج الشراكة</p>
<a class="offer-link" href="https://bywiola.com/g/u0s9j5myap1988290c243fb6d05805/?ulp=https%3A%2F%2Fstore.acer.com%2F" target="_blank" rel="nofollow sponsored noopener">افتح متجر Acer</a>
<p class="offer-hint">لا يوجد كود. تحقق من الشحن إلى بلدك ومن العملة قبل الدفع.</p>
<p class="offer-note">إفصاح: قد نحصل على عمولة عند الشراء، دون أي زيادة في السعر عليك.</p>
</div>
</div>
</section>

<section class="section" id="store">
<div class="container">
<h2>ماذا يبيع متجر Acer</h2>
<p>الصفحة الرئيسية للمتجر الرسمي على store.acer.com تعرض لابتوبات وأجهزة مكتبية وChromebooks وشاشات وملحقات، وهذا ما ظهر عند مراجعتنا بتاريخ 10 ديسمبر 2026. التفاصيل والأسعار تتغير، والمرجع هو صفحة المنتج داخل المتجر.</p>
<p>هذا متجر الشركة المصنّعة نفسها، لا وسيط: البيع والتوصيل والضمان كلها من Acer، وليس منّا.</p>
</div>
</section>

<section class="section" id="where">
<div class="container">
<h2>قبل أن تعتمد عليه للسعودية أو الخليج</h2>
<p>المتجر الرسمي الذي يفتحه الرابط موجّه للسوق الأمريكي، وعملته الدولار. الشحن إلى دول الخليج والضمان المحلي يعتمدان على ما يعرضه المتجر في صفحة الشحن والضمان لبلدك، ولم نتحقق منه بأنفسنا.</p>
<ul>
<li>اضبط بلد الشحن في صفحة الدفع قبل المقارنة، لأن السعر النهائي يختلف بحسب الوجهة.</li>
<li>قد تُضاف رسوم جمركية أو ضريبة عند الاستلام؛ هذه تُحتسب خارج المتجر وغالبًا لا تظهر في صفحة المنتج.</li>
<li>الضمان الدولي ليس مضمونًا لكل موديل: بعض الأجهزة تُخدم داخل بلد الشراء فقط.</li>
</ul>
</div>
</section>

<section class="section" id="check">
<div class="container">
<h2>ما نفحصه قبل الشراء</h2>
<ol class="steps">
<li>رقم الموديل الكامل، وليس اسم السلسلة فقط، حتى تقارن المواصفات بدقة.</li>
<li>هل الضمان يغطي بلدك، ومن يقدّمه: Acer محليًا أم البائع.</li>
<li>تكلفة الشحن والمدة كما تظهر في السلة، لا كما تُذكر في صفحة المنتج.</li>
<li>طريقة الدفع المقبولة للبطاقات الدولية، وهل تحتاج حسابًا أمريكيًا.</li>
</ol>
</div>
</section>

<section class="section" id="why">
<div class="container">
<h2>لماذا لا ننشر كودًا</h2>
<p>لا نملك كود خصم متحققًا لـ Acer، ولا ننشر رقمًا لم نتحقق منه. المواقع التي تطبع كودًا بلا مصدر تخمّن، والكود المرفوض في السلة يضيّع وقتك. ما نعرفه أن الرابط يفتح المتجر الرسمي، وأن أي عرض أو سعر تراه هناك هو عرض المتجر نفسه.</p>
</div>
</section>

<section class="section" id="faq">
<div class="container">
<h2>أسئلة شائعة</h2>
<div class="faq-list"><details><summary>هل يوجد كود خصم لـ Acer؟</summary><p>لا نملك كودًا متحققًا. الرابط في هذه الصفحة يفتح المتجر الرسمي، وما يعرضه المتجر من أسعار أو عروض هو المرجع.</p></details><details><summary>هل يشحن المتجر إلى السعودية أو الإمارات؟</summary><p>لم نتحقق من ذلك. المتجر الرسمي الذي يفتحه الرابط موجّه للسوق الأمريكي، فتحقق من صفحة الشحن والوجهات المتاحة قبل الطلب.</p></details><details><summary>هل الضمان يشمل بلدي؟</summary><p>يعتمد على الموديل وعلى سياسة Acer في بلدك. راجع صفحة الضمان في المتجر أو دعم Acer المحلي قبل الشراء.</p></details><details><summary>هل السعر في هذه الصفحة؟</summary><p>لا نضع سعرًا ثابتًا هنا لأن الأسعار تتغير. السعر الظاهر داخل المتجر عند فتح الرابط هو الصحيح.</p></details></div>
</div>
</section>

<section class="section" id="related">
<div class="container">
<h2>اقرأ أيضًا</h2>
<p><a class="text-link" href="https://codewafra.com/huawei-uae/">كود خصم هواوي الإمارات</a> &middot; <a class="text-link" href="https://codewafra.com/honor-uae/">كود خصم هونر الإمارات</a> &middot; <a class="text-link" href="https://codewafra.com/jumbo-ae/">كود خصم جومبو الإمارات</a> &middot; <a class="text-link" href="https://codewafra.com/canon-uae/">كود خصم كانون الإمارات</a> &middot; <a class="text-link" href="https://codewafra.com/electronics-discount-stores/">متاجر إلكترونيات عليها خصم</a></p>
<p class="small-text">إفصاح: قد نحصل على عمولة عند الشراء عبر رابط التتبع في هذه الصفحة، وفق شروط برنامج الشراكة، دون أي زيادة في السعر عليك. نحن لا نملك هذه المتاجر ولا نمثلها.</p>
<p class="small-text">آخر مراجعة: 10 ديسمبر 2026.</p>
</div>
</section>
</main>'''
AR_LD = r'''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "هل يوجد كود خصم لـ Acer؟",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "لا نملك كوداً متحققاً. الرابط في هذه الصفحة يفتح المتجر الرسمي، وما يعرضه المتجر من أسعار أو عروض هو المرجع."
      }
    },
    {
      "@type": "Question",
      "name": "هل يشحن المتجر إلى السعودية أو الإمارات؟",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "لم نتحقق من ذلك. المتجر الرسمي الذي يفتحه الرابط موجّه للسوق الأمريكي، فتحقق من صفحة الشحن والوجهات المتاحة قبل الطلب."
      }
    },
    {
      "@type": "Question",
      "name": "هل الضمان يشمل بلدي؟",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "يعتمد على الموديل وعلى سياسة Acer في بلدك. راجع صفحة الضمان في المتجر أو دعم Acer المحلي قبل الشراء."
      }
    },
    {
      "@type": "Question",
      "name": "هل السعر في هذه الصفحة؟",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "لا نضع سعراً ثابتاً هنا لأن الأسعار تتغير. السعر الظاهر داخل المتجر عند فتح الرابط هو الصحيح."
      }
    }
  ]
}
  </script>'''
EN_MAIN = r'''<main id="main">
<section class="hero">
<div class="container">
<p class="eyebrow">CODE WAFRA &middot; ACER</p>
<h1>Acer promo code</h1>
<p class="hero-description">We hold no verified Acer discount code. The link below opens Acer's official store through our partner programme; the final price, shipping and warranty are set by the store itself.</p>
<div class="offer-card">
<p class="offer-label">The link opens Acer's official store through our partner programme</p>
<a class="offer-link" href="https://bywiola.com/g/u0s9j5myap1988290c243fb6d05805/?ulp=https%3A%2F%2Fstore.acer.com%2F" target="_blank" rel="nofollow sponsored noopener">Open the Acer store</a>
<p class="offer-hint">No code. Check shipping to your country and the currency before you pay.</p>
<p class="offer-note">Disclosure: we may earn a commission on a purchase, at no extra cost to you.</p>
</div>
</div>
</section>

<section class="section" id="store">
<div class="container">
<h2>What the Acer store sells</h2>
<p>The store's own homepage at store.acer.com lists laptops, desktops, Chromebooks, monitors and accessories, as seen when we reviewed it on 10 December 2026. Details and prices change; the product page inside the store is the reference.</p>
<p>This is the manufacturer's own store, not a reseller: the sale, delivery and warranty all come from Acer, not from us.</p>
</div>
</section>

<section class="section" id="where">
<div class="container">
<h2>Before you rely on it from the Gulf</h2>
<p>The official store this link opens is aimed at the US market and prices in US dollars. Shipping to Gulf countries and local warranty depend on what the store shows for your destination, and we have not verified that ourselves.</p>
<ul>
<li>Set the shipping country at checkout before comparing prices; the final total changes with the destination.</li>
<li>Customs or import tax may be charged on delivery; that sits outside the store and often is not shown on the product page.</li>
<li>International warranty is not guaranteed for every model: some devices are serviced only in the country of purchase.</li>
</ul>
</div>
</section>

<section class="section" id="check">
<div class="container">
<h2>What we check before buying</h2>
<ol class="steps">
<li>The full model number, not just the series name, so the specs compare properly.</li>
<li>Whether the warranty covers your country, and who provides it: Acer locally or the seller.</li>
<li>Shipping cost and delivery time as they appear in the cart, not as described on the product page.</li>
<li>Which payment methods accept international cards, and whether a US account is required.</li>
</ol>
</div>
</section>

<section class="section" id="why">
<div class="container">
<h2>Why we publish no code</h2>
<p>We hold no verified Acer discount code and we do not publish a number we have not checked. Sites that print a code without a source are guessing, and a rejected code at checkout wastes your time. What we can say is that the link opens the official store, and that any offer or price you see there is the store's own.</p>
</div>
</section>

<section class="section" id="faq">
<div class="container">
<h2>Questions</h2>
<div class="faq-list"><details><summary>Is there an Acer discount code?</summary><p>We hold none that we have verified. The link on this page opens the official store, and whatever price or offer the store shows is the reference.</p></details><details><summary>Does the store ship to Saudi Arabia or the UAE?</summary><p>We have not verified that. The official store this link opens is aimed at the US market, so check the shipping page and available destinations before ordering.</p></details><details><summary>Does the warranty cover my country?</summary><p>That depends on the model and on Acer's policy in your country. Check the warranty page in the store or your local Acer support before buying.</p></details><details><summary>Why is there no price here?</summary><p>We do not put a fixed price on this page because prices change. The price shown inside the store when you open the link is the correct one.</p></details></div>
</div>
</section>

<section class="section" id="related">
<div class="container">
<h2>Related pages</h2>
<p><a class="text-link" href="https://codewafra.com/en/huawei-uae/">Huawei UAE</a> &middot; <a class="text-link" href="https://codewafra.com/en/honor-uae/">HONOR UAE</a> &middot; <a class="text-link" href="https://codewafra.com/en/canon-uae/">Canon UAE</a> &middot; <a class="text-link" href="https://codewafra.com/en/lg-saudi/">LG Saudi</a> &middot; <a class="text-link" href="https://codewafra.com/acer/">العربية</a></p>
<p class="small-text">Disclosure: we may earn a commission on a purchase made through the tracking link on this page, under the partner programme's terms, at no extra cost to you. We do not own or represent these stores.</p>
<p class="small-text">Last reviewed: 10 December 2026.</p>
</div>
</section>
</main>'''
EN_LD = r'''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is there an Acer promo code?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "We hold none that we have verified. The link on this page opens the official store, and whatever price or offer the store shows is the reference."
      }
    },
    {
      "@type": "Question",
      "name": "Does the store ship to Saudi Arabia or the UAE?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "We have not verified that. The official store this link opens is aimed at the US market, so check the shipping page and available destinations before ordering."
      }
    },
    {
      "@type": "Question",
      "name": "Does the warranty cover my country?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "That depends on the model and on Acer's policy in your country. Check the warranty page in the store or your local Acer support before buying."
      }
    },
    {
      "@type": "Question",
      "name": "Why is there no price here?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "We do not put a fixed price on this page because prices change. The price shown inside the store when you open the link is the correct one."
      }
    }
  ]
}
  </script>'''
AR_LLMS = r'''- [كود خصم Acer](https://codewafra.com/acer/) — كود خصم Acer: لا نملك كوداً متحققاً. ما يبيعه متجر Acer الرسمي، والشحن والضمان إلى الخليج، وما نفحصه قبل شراء لابتوب أو شاشة.'''
EN_LLMS = r'''- [Acer promo code](https://codewafra.com/en/acer/) — Acer promo code: we hold no verified code. What the official Acer store sells, and what to check before ordering a laptop or monitor from the Gulf.'''

SUBS = {
    'ar': [
        ('كود خصم Glasseslit: نظارات طبية وشمسية', 'كود خصم Acer: لابتوبات وشاشات وأجهزة مكتبية'),
        ('لا نملك كوداً متحققاً لـ Glasseslit. ما يبيعه المتجر، وأسعار الشحن المعلنة، وما تراجعه قبل طلب النظارات.',
         'لا نملك كوداً متحققاً لـ Acer. ما يبيعه متجر Acer الرسمي، وما تراجعه قبل شراء لابتوب أو شاشة، والشحن والضمان.'),
    ],
    'en': [
        ('Glasseslit promo code: what we know', 'Acer promo code: what we know'),
        ('Glasseslit promo code: we hold no verified code. What the store sells, its published shipping rates, and what to check before ordering glasses.',
         'Acer promo code: we hold no verified code. What the official Acer store sells, and what to check before ordering a laptop or monitor from the Gulf.'),
    ],
}
PATHS = {
    'ar': ('glasseslit/index.html', 'acer/index.html', AR_MAIN, AR_LD, AR_LLMS, 'codewafra.com/sunsky/)'),
    'en': ('en/glasseslit/index.html', 'en/acer/index.html', EN_MAIN, EN_LD, EN_LLMS, 'codewafra.com/en/glasseslit/)'),
}

for lang, (src, dst, main, ld, llms_line, anchor) in PATHS.items():
    s = pathlib.Path(src).read_text(encoding='utf-8')
    for a, b in SUBS[lang]:
        assert a in s, ('missing source string', lang, a[:40])
        s = s.replace(a, b)
    s = s.replace('https://codewafra.com/en/glasseslit/', 'https://codewafra.com/en/acer/')
    s = s.replace('https://codewafra.com/glasseslit/', 'https://codewafra.com/acer/')
    s = re.sub(r'<main id="main">.*?</main>', lambda m: main.strip(), s, flags=re.S)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: ld.strip(), s, count=1, flags=re.S)
    assert LINK in s and '<h1>' in s and s.endswith('</html>\n') or s.endswith('</html>'), 'page assembly failed: ' + dst
    assert s.count('<main') == 1, 'main count: ' + dst
    assert 'glasseslit' not in s.lower(), 'glasseslit left in ' + dst
    out = pathlib.Path(dst)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(s, encoding='utf-8')
    print('wrote', dst, len(s))

sm = pathlib.Path('sitemap.xml').read_text(encoding='utf-8')
if 'codewafra.com/acer/' not in sm:
    add = ('  <url><loc>https://codewafra.com/acer/</loc><lastmod>2026-12-10</lastmod></url>\n'
           '  <url><loc>https://codewafra.com/en/acer/</loc><lastmod>2026-12-10</lastmod></url>\n')
    sm = sm.replace('</urlset>', add + '</urlset>')
    pathlib.Path('sitemap.xml').write_text(sm, encoding='utf-8')
    print('sitemap updated')

ll = pathlib.Path('llms.txt').read_text(encoding='utf-8')
if 'codewafra.com/acer/' not in ll:
    lines = ll.split('\n')
    for lang in ('en', 'ar'):
        anchor = PATHS[lang][5]
        line = PATHS[lang][4]
        for i, l in enumerate(lines):
            if anchor in l:
                lines.insert(i + 1, line)
                break
        else:
            raise SystemExit('llms anchor not found: ' + anchor)
    pathlib.Path('llms.txt').write_text('\n'.join(lines), encoding='utf-8')
    print('llms.txt updated')

pathlib.Path('scripts/acer.py').unlink()
