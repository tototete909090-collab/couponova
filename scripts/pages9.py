# Builds the nine remaining programme pages (AR + EN) from the Glasseslit template,
# adds them to sitemap.xml and llms.txt, then removes itself.
import json
import pathlib
import re

DATE = '10 ديسمبر 2026'
DATE_EN = '10 December 2026'

STORES = [
    dict(slug='clevguard', name='ClevGuard', link='https://rzekl.com/g/ssrh4l6w8i1988290c2476c0f0264c/?ulp=https%3A%2F%2Fwww.clevguard.com%2F',
         sells_ar='الموقع يعرض تطبيقات رقابة أبوية لمتابعة هاتف الابن أو الابنة، بحسب ما نشرته صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         sells_en="The site lists parental-control apps for keeping track of a child's phone, as its own homepage showed when we reviewed it on 10 December 2026.",
         check_ar=['نوع الترخيص: اشتراك سنوي أم دفعة واحدة، وعلى كم جهاز يعمل.', 'الفرق بين ميزات iOS وAndroid: كثير من الميزات تعمل على منصة واحدة فقط.', 'موافقة من تراقب هاتفه، وقوانين بلدك بشأن المراقبة.'],
         check_en=['The licence: a yearly subscription or a one-off, and how many devices it covers.', 'The gap between iOS and Android features: many work on one platform only.', "The consent of the person whose phone you monitor, and your country's rules on monitoring."],
         faq_ar=('هل يعمل على iPhone وAndroid؟', 'لم نتحقق من توافق كل ميزة على كل منصة. راجع صفحة المتطلبات في الموقع قبل الشراء، وقارنها بالهاتف الذي تستخدمه.'),
         faq_en=('Does it work on iPhone and Android?', 'We have not verified which features work on which platform. Check the requirements page on the site before buying, and compare it with the phone you use.')),
    dict(slug='sitpack', name='Sitpack', link='https://ujhjj.com/g/nljx8wkict1988290c24ef57333d53/?ulp=https%3A%2F%2Fsitpack.com%2F',
         sells_ar='الموقع يعرض كراسي مدمجة صغيرة تُحمل في الجيب وأدوات راحة للاستخدام خارج المنزل، بحسب صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         sells_en='The site sells compact fold-away chairs and outdoor comfort accessories, as its homepage showed when we reviewed it on 10 December 2026.',
         check_ar=['حد التحمل بالكيلوغرام كما تذكره صفحة المنتج، لا كما تخمّنه.', 'الوزن والحجم بعد الطي، خصوصًا إن كان للتنقل أو التخييم.', 'تكلفة الشحن إلى بلدك والمدة، والضمان إن وجد.'],
         check_en=['The weight limit in kilograms as the product page states it, not as you would guess.', 'The folded size and weight, especially if you carry it travelling or camping.', 'Shipping cost and time to your country, and whether a warranty is offered.'],
         faq_ar=('هل يتحمل وزني؟', 'لكل موديل حد تحمل مذكور في صفحة المنتج. لم نختبره، فراجع الرقم وقارنه بوزنك قبل الشراء.'),
         faq_en=('Will it hold my weight?', 'Each model lists a weight limit on its product page. We have not tested it, so check that number against your own weight before ordering.')),
    dict(slug='openhagen', name='Openhagen', link='https://plrvq.com/g/olc68kplo41988290c240ad4f263fe/?ulp=https%3A%2F%2Fopenhagen.com%2F',
         sells_ar='الموقع يعرض حوامل جيتار تُثبّت على الحائط وإكسسوارات متعلقة بها، بحسب صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         sells_en='The site sells wall mounts for guitars and related accessories, as its homepage showed when we reviewed it on 10 December 2026.',
         check_ar=['نوع الجيتار الذي يناسبه الحامل: الكهربائي والأكوستيك يختلفان في السماكة والوزن.', 'طريقة التثبيت ونوع الحائط: جبس أم طوب، وهل يحتاج مثبّتات خاصة.', 'هل يمسك الحامل الجيتار من الرقبة أم من الجسم، وأثر ذلك على التشطيب.'],
         check_en=['Which guitar the mount suits: electric and acoustic bodies differ in thickness and weight.', 'How it fixes to your wall and what the wall is made of, and whether special fixings are needed.', 'Whether it holds the guitar by the neck or the body, and what that does to the finish.'],
         faq_ar=('هل يناسب جيتاري؟', 'يعتمد على نوع الجيتار ووزنه وعلى الحائط الذي ستثبّت عليه. راجع مقاسات المنتج في الموقع وقارنها بجيتارك.'),
         faq_en=('Will it fit my guitar?', 'It depends on the guitar type and weight and on the wall you mount it to. Check the product dimensions on the site against your guitar.')),
    dict(slug='meshnology', name='Meshnology', link='https://tywhh.com/g/97h026mnpx1988290c24e95c5fd652/?ulp=https%3A%2F%2Fmeshnology.com%2F',
         sells_ar='الموقع يعرض أجهزة شبكات LoRa وMeshtastic ولوحات تطوير وملحقاتها، بحسب صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         sells_en='The site sells LoRa and Meshtastic radios, development boards and accessories, as its homepage showed when we reviewed it on 10 December 2026.',
         check_ar=['نطاق التردد المسموح في بلدك: بعض النطاقات تحتاج ترخيصًا أو ليست مفتوحة للاستخدام العام.', 'هل الجهاز مبرمج مسبقًا أم يحتاج برمجة وتحديثًا منك.', 'التوافق مع بقية أجهزتك: الإصدار واللوحة والملحقات.'],
         check_en=['The frequency band allowed in your country: some need a licence or are not open for general use.', 'Whether the board arrives flashed or needs you to program and update it.', 'Compatibility with your other devices: version, board and accessories.'],
         faq_ar=('هل أحتاج ترخيصًا لاستخدامه؟', 'تنظيم الترددات يختلف بين البلدان، وبعض النطاقات يحتاج ترخيصًا. تحقق من الجهة المنظِّمة في بلدك قبل التشغيل.'),
         faq_en=('Do I need a licence to use it?', 'Radio rules differ by country and some bands need a licence. Check your national regulator before you switch it on.')),
    dict(slug='refsee', name='Refsee', link='https://xcdus.com/g/p6918phq2s1988290c247792ea44f3/?ulp=https%3A%2F%2Frefsee.com',
         sells_ar='الموقع يعرض مكتبة مراجع فيديو لصنّاع المحتوى، بحسب صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         sells_en='The site offers a library of video references for content creators, as its homepage showed when we reviewed it on 10 December 2026.',
         check_ar=['ما يشمله الاشتراك: البحث فقط أم التنزيل والتنظيم في مجموعات.', 'حقوق كل مقطع: المرجع للإلهام، وإعادة النشر تحتاج إذن صاحبه.', 'هل هناك نسخة مجانية قبل الدفع.'],
         check_en=['What the subscription includes: search only, or downloads and saved collections.', "The rights on each clip: a reference is for inspiration, republishing needs the owner's permission.", 'Whether a free tier exists before you pay.'],
         faq_ar=('هل أستطيع استخدام المقاطع في فيديوهاتي؟', 'المكتبة مراجع للإلهام. حقوق كل مقطع لصاحبه، فلا تعِد نشر المقطع نفسه دون إذن.'),
         faq_en=('Can I use the clips in my own videos?', 'The library is for reference and inspiration. Each clip belongs to its owner, so do not republish the clip itself without permission.')),
    dict(slug='letisim', name='Letisim', link='https://dkfrh.com/g/u2p6m1imn51988290c242b07d770b1/?ulp=https%3A%2F%2Fletisim.com',
         sells_ar='الموقع يعرض شرائح eSIM للسفر ويقول إنها تغطي أكثر من 190 دولة، بحسب صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         sells_en='The site sells travel eSIMs and says they cover more than 190 countries, as its homepage showed when we reviewed it on 10 December 2026.',
         check_ar=['هل هاتفك يدعم eSIM وغير مقيّد من المشغّل.', 'الدولة والباقة التي تحتاجها فعلًا: بعض الباقات إقليمية لا عالمية.', 'طريقة التثبيت قبل السفر، وسياسة الاسترجاع إن لم تعمل الشريحة.'],
         check_en=['Whether your phone supports eSIM and is not locked to a carrier.', 'The country and plan you actually need: some plans are regional, not global.', 'Installing it before you travel, and the refund policy if the eSIM does not work.'],
         faq_ar=('هل تعمل على هاتفي؟', 'eSIM تحتاج هاتفًا يدعمها وغير مقيّد من المشغّل. راجع قائمة الأجهزة في الموقع وتأكد من إعدادات هاتفك.'),
         faq_en=('Will it work on my phone?', 'An eSIM needs a phone that supports it and is not carrier-locked. Check the device list on the site and your phone settings.')),
    dict(slug='woopdrive', name='WoopDrive', link='https://dkfrh.com/g/ffzns2ktmf1988290c24d80355ec70/?ulp=https%3A%2F%2Fwww.woopdrive.com%2F',
         sells_ar='الموقع يعرض حجز سيارات إيجار أونلاين ثم استلام المفاتيح، بحسب صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         sells_en='The site takes car-rental bookings online and hands over the keys at collection, as its homepage showed when we reviewed it on 10 December 2026.',
         check_ar=['نقطة الاستلام: المطار أم وسط المدينة، ومواعيد العمل.', 'شروط السن والرخصة وبلد الإقامة لكل فئة سيارة.', 'التأمين والوديعة: ما يغطيه التأمين وما يُحجز على البطاقة.'],
         check_en=['The collection point: airport or city office, and its opening hours.', 'Age, licence and residency conditions for each car class.', 'Insurance and deposit: what the cover includes and what is held on your card.'],
         faq_ar=('أين أستلم السيارة؟', 'الموقع يوضح نقطة الاستلام عند الحجز. تحقق من المدينة أو المطار المتاحين ومن شروط الرخصة قبل الدفع.'),
         faq_en=('Where do I collect the car?', 'The site shows the collection point during booking. Check the available city or airport and the licence conditions before you pay.')),
    dict(slug='egypte-voyages', name='Egypte Voyages', link='https://yjfca.com/g/e1zlwvmyo31988290c24a77c21fa3e/?ulp=https%3A%2F%2Fwww.egyptevoyages.com%2F',
         sells_ar='وكالة سفر تنظّم رحلات إلى مصر، وموقعها بالفرنسية ويستهدف السوق الفرنسي، بحسب صفحتها الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         sells_en='A travel agency organising trips to Egypt; its site is in French and aimed at the French market, as its homepage showed when we reviewed it on 10 December 2026.',
         check_ar=['لغة المرشد والبرنامج: الموقع بالفرنسية، فتحقق إن كنت تحتاج العربية.', 'ما يشمله السعر: الطيران الداخلي والإقامة والتذاكر والإكراميات.', 'شروط الإلغاء وتأشيرة الدخول ومن يتولى إجراءاتها.'],
         check_en=['The guide and programme language: the site is in French, so check whether you need Arabic.', 'What the price includes: internal flights, hotels, entry tickets and tips.', 'Cancellation terms, the entry visa, and who handles it.'],
         faq_ar=('هل الرحلات بالعربية؟', 'الموقع بالفرنسية ويستهدف السوق الفرنسي، ولم نتحقق من توفر مرشد عربي. اسأل الوكالة قبل الحجز.'),
         faq_en=('Are the tours in Arabic?', 'The site is in French and aimed at the French market, and we have not verified that an Arabic-speaking guide is available. Ask the agency before booking.')),
    dict(slug='cruceros-nilo', name='Cruceros Nilo', link='https://vxrlm.com/g/x1ffexa8iu1988290c2490302599cf/?ulp=https%3A%2F%2Fwww.crucerosnilo.com%2F',
         sells_ar='الموقع يعرض رحلات نيلية بين الأقصر وأسوان مع مرشد بالإسبانية، بحسب صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         sells_en='The site offers Nile cruises between Luxor and Aswan with a Spanish-speaking guide, as its homepage showed when we reviewed it on 10 December 2026.',
         check_ar=['فئة الباخرة ودرجة الكابينة، وما يشمله السعر من زيارات ورسوم دخول.', 'لغة المرشد: الإسبانية كما يعرض الموقع، فاسأل عن العربية إن احتجتها.', 'مواعيد الإبحار ومدته، وهل تشمل الانتقالات من المطار.'],
         check_en=['The boat class and cabin grade, and which visits and entry fees the price includes.', 'The guide language: Spanish as the site shows it, so ask about Arabic if you need it.', 'The sailing dates and length, and whether airport transfers are included.'],
         faq_ar=('هل المرشد يتحدث العربية؟', 'الموقع يعرض مرشدًا بالإسبانية، ولم نتحقق من توفر مرشد عربي. اسأل قبل الحجز.'),
         faq_en=('Is the guide Arabic-speaking?', 'The site advertises a Spanish-speaking guide, and we have not verified that an Arabic-speaking guide is available. Ask before booking.')),
]

RELATED_AR = ('<p><a class="text-link" href="https://codewafra.com/acer/">كود خصم Acer</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/honor-uae/">كود خصم هونر الإمارات</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/jumbo-ae/">كود خصم جومبو الإمارات</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/electronics-discount-stores/">متاجر إلكترونيات عليها خصم</a></p>')
RELATED_EN = ('<p><a class="text-link" href="https://codewafra.com/en/acer/">Acer</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/en/honor-uae/">HONOR UAE</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/en/jumbo-ae/">Jumbo UAE</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/en/lg-saudi/">LG Saudi</a></p>')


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
{RELATED_AR}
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
{RELATED_EN}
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
        desc = 'لا نملك كوداً متحققاً لـ %s. ما يبيعه الموقع، وما نفحصه قبل الشراء، ولماذا لا ننشر كوداً بلا مصدر.' % s['name']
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
    written.append(build(s, 'ar'))
    written.append(build(s, 'en'))

sm = pathlib.Path('sitemap.xml').read_text(encoding='utf-8')
add = ''
for s in STORES:
    for p in ('%s/' % s['slug'], 'en/%s/' % s['slug']):
        loc = 'https://codewafra.com/' + p
        if loc not in sm:
            add += '  <url><loc>%s</loc><lastmod>2026-12-10</lastmod></url>\n' % loc
if add:
    sm = sm.replace('</urlset>', add + '</urlset>')
    pathlib.Path('sitemap.xml').write_text(sm, encoding='utf-8')

ll = pathlib.Path('llms.txt').read_text(encoding='utf-8')
ar_block = ''.join('- [كود خصم %s](https://codewafra.com/%s/) — %s\n' % (s['name'], s['slug'], s['sells_ar']) for s in STORES)
en_block = ''.join('- [%s promo code](https://codewafra.com/en/%s/) — %s\n' % (s['name'], s['slug'], s['sells_en']) for s in STORES)
if 'codewafra.com/clevguard/' not in ll:
    out = []
    for line in ll.split('\n'):
        out.append(line)
        if 'codewafra.com/en/glasseslit/)' in line:
            out.append(en_block.rstrip('\n'))
        if 'codewafra.com/sunsky/)' in line:
            out.append(ar_block.rstrip('\n'))
    pathlib.Path('llms.txt').write_text('\n'.join(out), encoding='utf-8')

print('wrote', len(written), 'pages')
pathlib.Path('scripts/pages9.py').unlink()
