# Builds the Cartlow (EN) and V Perfumes (AR + EN) programme pages from the
# Glasseslit template, adds them to sitemap.xml and llms.txt, then removes itself.
import json
import pathlib
import re

DATE = '10 ديسمبر 2026'
DATE_EN = '10 December 2026'

STORES = [
    dict(slug='vperfumes', name='V Perfumes', langs=['ar', 'en'],
         link='https://wbbsv.com/g/ax1gp3o9dz1988290c24be59cac899/',
         sells_ar='الموقع متجر عطور أونلاين يعرض عطور ماركات للرجال والنساء ومنتجات تجميل، وله نسخة لكل بلد في الخليج (الإمارات والسعودية وعمان وقطر)، بحسب صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         sells_en='The site is an online fragrance shop selling branded perfumes for men and women plus beauty products, with a separate storefront for each Gulf country (UAE, Saudi Arabia, Oman and Qatar), as its homepage showed when we reviewed it on 10 December 2026.',
         check_ar=['نسخة البلد: افتح نسخة الإمارات أو السعودية أو عمان أو قطر، فالعملة والسعر ورسوم التوصيل تختلف بينها.',
                   'مصدر القطعة: صفحة التوصيل تذكر أن القطع من بائعين خارجيين تصل في 2-5 أيام عمل، فتحقق من البائع في صفحة المنتج.',
                   'حالة العلبة عند الإرجاع: صفحة الاسترجاع تشترط أن تعود القطعة بختمها الأصلي، والمنتجات المشحونة دوليًا تُستبدل ولا تُرد.'],
         check_en=['Which country storefront you are on: UAE, Saudi Arabia, Oman or Qatar. Currency, price and delivery fees differ between them.',
                   'Where the item ships from: the delivery page says items from external sellers take 2 to 5 working days, so check the seller on the product page.',
                   'The condition rules for a return: the returns page requires the item back with its seal intact, and internationally shipped products are replaced, not refunded.'],
         faq_ar=('إلى أين يشحن V Perfumes وكم رسوم التوصيل؟',
                 'صفحة التوصيل في الموقع (10 ديسمبر 2026) تذكر الإمارات والسعودية وعمان والبحرين والكويت وقطر. وتذكر شحنًا مجانيًا داخل الإمارات للطلبات من 200 درهم وأكثر باستثناء بعض المناطق النائية، و9 دراهم لكل بائع للطلبات الأقل، و80 درهمًا للسعودية، و200 درهم للبحرين والكويت. لم تذكر الصفحة رسمًا لعمان وقطر، فتحقق عند الدفع.'),
         faq_en=('Where does V Perfumes deliver, and what does delivery cost?',
                 'Its delivery page (10 December 2026) lists the UAE, Saudi Arabia, Oman, Bahrain, Kuwait and Qatar. It states free UAE delivery on orders of AED 200 or more except some remote areas, AED 9 per seller below that, AED 80 for Saudi Arabia, and AED 200 for Bahrain and Kuwait. The page gives no fee for Oman or Qatar, so check at checkout.')),
    dict(slug='cartlow', name='Cartlow', langs=['en'],
         link='https://codeaven.com/g/fwpzfqk1lc1988290c24a18e383dce/',
         sells_ar='',
         sells_en='Cartlow sells electronics, phones, tablets and gadgets and also lists digital gift cards; its own homepage describes it as a place to buy electronics and gadgets at low prices. The store says its stock is graded, with clearance, open-box and refurbished items, as its FAQ page explained when we reviewed it on 10 December 2026.',
         check_ar=[],
         check_en=['The grade on the listing: clearance, open-box or refurbished. The FAQ page explains what each grade means, and the price follows the grade.',
                   'The warranty wording on the product page: the FAQ says every product carries 12 months provided by Cartlow, claimed through cartlow.com/warranty and hello@cartlow.com.',
                   'Which country you are shopping in: it ships to most addresses in the UAE and Saudi Arabia, and the price, currency and delivery window differ between the two.'],
         faq_ar=('', ''),
         related_en=('<p><a class="text-link" href="https://codewafra.com/en/vperfumes/">V Perfumes</a> &middot; '
                     '<a class="text-link" href="https://codewafra.com/en/jumbo-ae/">Jumbo UAE</a> &middot; '
                     '<a class="text-link" href="https://codewafra.com/en/the-luxury-closet/">The Luxury Closet</a> &middot; '
                     '<a class="text-link" href="https://codewafra.com/en/acer/">Acer</a></p>'),
         faq_en=('How long does Cartlow take to deliver, and can I return an item?',
                 'The shipping policy page says standard shipping is 3 to 5 business days, with two-day delivery on Cartlow store products, and its FAQ page also shows a 1 to 3 business day figure, so check the window shown for your item at checkout. The FAQ describes a 10-day return process started as a dispute from My Orders, with refunds to your wallet for cash-on-delivery orders and to card or wallet after inspection for card payments.')),
]

RELATED_AR = ('<p><a class="text-link" href="https://codewafra.com/cartlow/">كود خصم كارتفلو</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/jumbo-ae/">كود خصم جومبو الإمارات</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/the-luxury-closet/">ذا لوكسري كلوزيت</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/bloomingdales-uae/">بلومينغديلز الإمارات</a></p>')
RELATED_EN = ('<p><a class="text-link" href="https://codewafra.com/en/cartlow/">Cartlow</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/en/jumbo-ae/">Jumbo UAE</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/en/the-luxury-closet/">The Luxury Closet</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/en/acer/">Acer</a></p>')


def ar_page(s):
    bullets = ''.join('<li>' + b + '</li>' for b in s['check_ar'])
    return f'''<main id="main">
<section class="hero">
<div class="container">
<p class="eyebrow">CODE WAFRA &middot; {s["name"].upper()}</p>
<h1>كود خصم {s["name"]}</h1>
<p class="hero-description">لا نملك كود خصم متحققاً لـ {s["name"]}. الرابط أدناه يفتح موقع {s["name"]} عبر برنامج الشراكة، والسعر النهائي والشحن تحددها صفحة الموقع.</p>
<div class="offer-card">
<p class="offer-label">الرابط يفتح موقع {s["name"]} عبر برنامج الشراكة</p>
<a class="offer-link" href="{s["link"]}" target="_blank" rel="nofollow sponsored noopener">افتح موقع {s["name"]}</a>
<p class="offer-hint">لا يوجد كود. تحقق من السعر والشحن إلى بلدك قبل الدفع.</p>
<p class="offer-note">إفصاح: قد نحصل على عمولة عند الشراء، دون أي زيادة في السعر عليك.</p>
</div>
</div>
</section>

<section class="section" id="store">
<div class="container">
<h2>ماذا يبيع {s["name"]}</h2>
<p>{s["sells_ar"]}</p>
<p>التفاصيل والأسعار تتغير، والمرجع هو صفحة المنتج داخل الموقع.</p>
</div>
</section>

<section class="section" id="check">
<div class="container">
<h2>ما نفحصه قبل الشراء</h2>
<ol class="steps">{bullets}</ol>
</div>
</section>

<section class="section" id="why">
<div class="container">
<h2>لماذا لا ننشر كودًا</h2>
<p>لا نملك كود خصم متحققًا لـ {s["name"]}، ولا ننشر رقمًا لم نتحقق منه. المواقع التي تطبع كودًا بلا مصدر تخمّن، والكود المرفوض عند الدفع يضيّع وقتك. ما نعرفه أن الرابط يفتح الموقع، وأن أي عرض أو سعر تراه هناك هو عرض الموقع نفسه.</p>
</div>
</section>

<section class="section" id="faq">
<div class="container">
<h2>أسئلة شائعة</h2>
<div class="faq-list"><details><summary>هل يوجد كود خصم لـ {s["name"]}؟</summary><p>لا نملك كودًا متحققًا. الرابط في هذه الصفحة يفتح الموقع، وما يعرضه من أسعار أو عروض هو المرجع.</p></details><details><summary>{s["faq_ar"][0]}</summary><p>{s["faq_ar"][1]}</p></details><details><summary>هل السعر مذكور في هذه الصفحة؟</summary><p>لا نضع سعرًا ثابتًا هنا لأن الأسعار تتغير. السعر الظاهر داخل الموقع عند فتح الرابط هو الصحيح.</p></details></div>
</div>
</section>

<section class="section" id="related">
<div class="container">
<h2>اقرأ أيضًا</h2>
{s.get("related_ar", RELATED_AR)}
<p class="small-text">إفصاح: قد نحصل على عمولة عند الشراء عبر رابط التتبع في هذه الصفحة، وفق شروط برنامج الشراكة، دون أي زيادة في السعر عليك. نحن لا نملك هذه المتاجر ولا نمثلها.</p>
<p class="small-text">آخر مراجعة: {DATE}.</p>
</div>
</section>
</main>'''


def en_page(s):
    bullets = ''.join('<li>' + b + '</li>' for b in s['check_en'])
    return f'''<main id="main">
<section class="hero">
<div class="container">
<p class="eyebrow">CODE WAFRA &middot; {s["name"].upper()}</p>
<h1>{s["name"]} promo code</h1>
<p class="hero-description">We hold no verified {s["name"]} discount code. The link below opens the {s["name"]} site through our partner programme; the final price and shipping are set by the site itself.</p>
<div class="offer-card">
<p class="offer-label">The link opens the {s["name"]} site through our partner programme</p>
<a class="offer-link" href="{s["link"]}" target="_blank" rel="nofollow sponsored noopener">Open the {s["name"]} site</a>
<p class="offer-hint">No code. Check the price and shipping to your country before you pay.</p>
<p class="offer-note">Disclosure: we may earn a commission on a purchase, at no extra cost to you.</p>
</div>
</div>
</section>

<section class="section" id="store">
<div class="container">
<h2>What {s["name"]} sells</h2>
<p>{s["sells_en"]}</p>
<p>Details and prices change; the product page inside the site is the reference.</p>
</div>
</section>

<section class="section" id="check">
<div class="container">
<h2>What we check before buying</h2>
<ol class="steps">{bullets}</ol>
</div>
</section>

<section class="section" id="why">
<div class="container">
<h2>Why we publish no code</h2>
<p>We hold no verified {s["name"]} discount code and we do not publish a number we have not checked. Sites that print a code without a source are guessing, and a rejected code at checkout wastes your time. What we can say is that the link opens the site, and that any offer or price you see there is the site's own.</p>
</div>
</section>

<section class="section" id="faq">
<div class="container">
<h2>Questions</h2>
<div class="faq-list"><details><summary>Is there a {s["name"]} promo code?</summary><p>We hold none that we have verified. The link on this page opens the site, and whatever price or offer it shows is the reference.</p></details><details><summary>{s["faq_en"][0]}</summary><p>{s["faq_en"][1]}</p></details><details><summary>Why is there no price here?</summary><p>We do not put a fixed price on this page because prices change. The price shown inside the site when you open the link is the correct one.</p></details></div>
</div>
</section>

<section class="section" id="related">
<div class="container">
<h2>Related pages</h2>
{s.get("related_en", RELATED_EN)}
<p class="small-text">Disclosure: we may earn a commission on a purchase made through the tracking link on this page, under the partner programme's terms, at no extra cost to you. We do not own or represent these stores.</p>
<p class="small-text">Last reviewed: {DATE_EN}.</p>
</div>
</section>
</main>'''


def ld(faqs):
    obj = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q,
                           "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + '\n  </script>'


AR_TITLE = 'كود خصم Glasseslit: نظارات طبية وشمسية'
AR_DESC = 'لا نملك كوداً متحققاً لـ Glasseslit. ما يبيعه المتجر، وأسعار الشحن المعلنة، وما تراجعه قبل طلب النظارات.'
EN_TITLE = 'Glasseslit promo code: what we know'
EN_DESC = 'Glasseslit promo code: we hold no verified code. What the store sells, its published shipping rates, and what to check before ordering glasses.'


def build(s, lang):
    src = 'glasseslit/index.html' if lang == 'ar' else 'en/glasseslit/index.html'
    dst = ('%s/index.html' % s['slug']) if lang == 'ar' else ('en/%s/index.html' % s['slug'])
    t = pathlib.Path(src).read_text(encoding='utf-8')
    if lang == 'ar':
        title = 'كود خصم %s: ما نعرفه' % s['name']
        desc = 'لا نملك كوداً متحققاً لـ %s. ما يبيعه الموقع، ورسوم التوصيل المعلنة، وما نفحصه قبل الشراء.' % s['name']
        t = t.replace(AR_TITLE, title).replace(AR_DESC, desc)
        main = ar_page(s)
        faqs = [('هل يوجد كود خصم لـ %s؟' % s['name'],
                 'لا نملك كودًا متحققًا. الرابط في هذه الصفحة يفتح الموقع، وما يعرضه من أسعار أو عروض هو المرجع.'),
                s['faq_ar'],
                ('هل السعر مذكور في هذه الصفحة؟',
                 'لا نضع سعرًا ثابتًا هنا لأن الأسعار تتغير. السعر الظاهر داخل الموقع عند فتح الرابط هو الصحيح.')]
    else:
        title = '%s promo code: what we know' % s['name']
        desc = 'We hold no verified %s discount code. What the site sells, what to check before buying, and why we publish no code without a source.' % s['name']
        t = t.replace(EN_TITLE, title).replace(EN_DESC, desc)
        main = en_page(s)
        faqs = [('Is there a %s promo code?' % s['name'],
                 'We hold none that we have verified. The link on this page opens the site, and whatever price or offer it shows is the reference.'),
                s['faq_en'],
                ('Why is there no price here?',
                 'We do not put a fixed price on this page because prices change. The price shown inside the site when you open the link is the correct one.')]
    t = t.replace('https://codewafra.com/en/glasseslit/', 'https://codewafra.com/en/%s/' % s['slug'])
    t = t.replace('https://codewafra.com/glasseslit/', 'https://codewafra.com/%s/' % s['slug'])
    t = re.sub(r'<main id="main">.*?</main>', lambda m: main, t, flags=re.S)
    t = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: ld(faqs), t, count=1, flags=re.S)
    assert s['link'] in t, 'link missing: ' + dst
    assert t.count('<main') == 1, 'main count: ' + dst
    assert 'glasseslit' not in t.lower(), 'template text left: ' + dst
    assert t.rstrip().endswith('</html>'), 'page not closed: ' + dst
    p = pathlib.Path(dst)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(t, encoding='utf-8')
    return dst


written = []
for s in STORES:
    for lang in s['langs']:
        written.append(build(s, lang))

sm = pathlib.Path('sitemap.xml').read_text(encoding='utf-8')
add = ''
for s in STORES:
    for lang in s['langs']:
        loc = 'https://codewafra.com/' + (('%s/' % s['slug']) if lang == 'ar' else ('en/%s/' % s['slug']))
        if loc not in sm:
            add += '  <url><loc>%s</loc><lastmod>2026-12-10</lastmod></url>\n' % loc
if add:
    sm = sm.replace('</urlset>', add + '</urlset>')
    pathlib.Path('sitemap.xml').write_text(sm, encoding='utf-8')

ll = pathlib.Path('llms.txt').read_text(encoding='utf-8')
ar_new = ['- [كود خصم %s](https://codewafra.com/%s/) — %s' % (s['name'], s['slug'], s['sells_ar'])
          for s in STORES if 'ar' in s['langs']]
en_new = ['- [%s promo code](https://codewafra.com/en/%s/) — %s' % (s['name'], s['slug'], s['sells_en'])
          for s in STORES if 'en' in s['langs']]
if 'codewafra.com/vperfumes/' not in ll:
    out = []
    for line in ll.split('\n'):
        out.append(line)
        if line.startswith('- [كود خصم Acer]'):
            out.extend(ar_new)
        if line.startswith('- [Acer promo code]'):
            out.extend(en_new)
    if not any('vperfumes' in l for l in out):
        out.extend(ar_new)
        out.extend(en_new)
    pathlib.Path('llms.txt').write_text('\n'.join(out), encoding='utf-8')

print('wrote', len(written), 'pages')
pathlib.Path('scripts/pages2.py').unlink()
